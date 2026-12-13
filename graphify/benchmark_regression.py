"""
Benchmark regression detection for Graphify.

Provides SQLite-based benchmark history storage, regression detection
with configurable thresholds, and trend analysis over time.
"""

from __future__ import annotations

import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Optional


@dataclass(frozen=True)
class BenchmarkResult:
    """A single benchmark measurement."""
    category: str                    # e.g., "recall@10", "qa_accuracy", "extraction_latency"
    value: float                     # The measured value
    unit: str                        # e.g., "percent", "ms", "mb", "count"
    timestamp: str                   # ISO 8601 timestamp
    commit: str                      # Git commit hash
    branch: str                      # Git branch name
    metadata: dict[str, Any] = None  # Additional context

    def __post_init__(self):
        if self.metadata is None:
            object.__setattr__(self, "metadata", {})


@dataclass(frozen=True)
class RegressionAlert:
    """A detected regression."""
    category: str
    current_value: float
    baseline_value: float
    change_percent: float
    threshold_percent: float
    is_regression: bool
    trend: str  # "improving", "stable", "degrading"
    commit: str


# ──────────────────────────────────────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────────────────────────────────────

DEFAULT_CATEGORIES = (
    "recall@10",
    "qa_accuracy",
    "longmemeval_accuracy",
    "erpnext_cross_tool_accuracy",
    "extraction_latency_ms",
    "graph_size_nodes",
    "graph_size_edges",
    "memory_usage_mb",
    "index_build_time_ms",
    "query_latency_ms",
)

DEFAULT_THRESHOLD_PERCENT = 5.0  # 5% regression threshold
DEFAULT_HISTORY_DAYS = 90         # Keep 90 days of history
DEFAULT_MIN_SAMPLES = 3           # Minimum samples before regression detection


# ──────────────────────────────────────────────────────────────────────────────
# Database
# ──────────────────────────────────────────────────────────────────────────────

class BenchmarkDatabase:
    """SQLite database for benchmark history."""

    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._lock = threading.Lock()
        self._init_db()

    def _init_db(self) -> None:
        """Initialize the database schema."""
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS benchmarks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    value REAL NOT NULL,
                    unit TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    commit_hash TEXT NOT NULL,
                    branch TEXT NOT NULL,
                    metadata TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_benchmarks_category_timestamp
                ON benchmarks(category, timestamp DESC)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_benchmarks_commit
                ON benchmarks(commit_hash)
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS regression_alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    current_value REAL NOT NULL,
                    baseline_value REAL NOT NULL,
                    change_percent REAL NOT NULL,
                    threshold_percent REAL NOT NULL,
                    is_regression INTEGER NOT NULL,
                    trend TEXT NOT NULL,
                    commit_hash TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    acknowledged INTEGER DEFAULT 0
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_regression_alerts_category_timestamp
                ON regression_alerts(category, timestamp DESC)
            """)
            conn.commit()

    @contextmanager
    def _connect(self):
        """Thread-safe database connection."""
        with self._lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            try:
                yield conn
            finally:
                conn.close()

    def insert(self, result: BenchmarkResult) -> int:
        """Insert a benchmark result."""
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO benchmarks (category, value, unit, timestamp, commit_hash, branch, metadata)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    result.category,
                    result.value,
                    result.unit,
                    result.timestamp,
                    result.commit,
                    result.branch,
                    json.dumps(result.metadata or {}),
                ),
            )
            conn.commit()
            return cursor.lastrowid or 0

    def get_history(
        self,
        category: str,
        *,
        days: int = DEFAULT_HISTORY_DAYS,
        limit: int = 1000,
    ) -> list[BenchmarkResult]:
        """Get benchmark history for a category."""
        cutoff = datetime.now().timestamp() - (days * 86400)
        cutoff_iso = datetime.fromtimestamp(cutoff).isoformat()

        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT category, value, unit, timestamp, commit_hash, branch, metadata
                FROM benchmarks
                WHERE category = ? AND timestamp >= ?
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (category, cutoff_iso, limit),
            ).fetchall()

        return [
            BenchmarkResult(
                category=row["category"],
                value=row["value"],
                unit=row["unit"],
                timestamp=row["timestamp"],
                commit=row["commit_hash"],
                branch=row["branch"],
                metadata=json.loads(row["metadata"]) if row["metadata"] else None,
            )
            for row in rows
        ]

    def get_latest(self, category: str) -> Optional[BenchmarkResult]:
        """Get the most recent benchmark for a category."""
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT category, value, unit, timestamp, commit_hash, branch, metadata
                FROM benchmarks
                WHERE category = ?
                ORDER BY timestamp DESC
                LIMIT 1
                """,
                (category,),
            ).fetchone()

        if not row:
            return None

        return BenchmarkResult(
            category=row["category"],
            value=row["value"],
            unit=row["unit"],
            timestamp=row["timestamp"],
            commit=row["commit_hash"],
            branch=row["branch"],
            metadata=json.loads(row["metadata"]) if row["metadata"] else None,
        )

    def get_baseline(
        self,
        category: str,
        *,
        exclude_commit: Optional[str] = None,
        min_samples: int = DEFAULT_MIN_SAMPLES,
    ) -> Optional[float]:
        """
        Get baseline value for a category (median of recent history).

        Excludes the current commit to avoid self-comparison.
        """
        with self._connect() as conn:
            if exclude_commit:
                rows = conn.execute(
                    """
                    SELECT value FROM benchmarks
                    WHERE category = ? AND commit_hash != ?
                    ORDER BY timestamp DESC
                    LIMIT 50
                    """,
                    (category, exclude_commit),
                ).fetchall()
            else:
                rows = conn.execute(
                    """
                    SELECT value FROM benchmarks
                    WHERE category = ?
                    ORDER BY timestamp DESC
                    LIMIT 50
                    """,
                    (category,),
                ).fetchall()

        if len(rows) < min_samples:
            return None

        values = sorted(row["value"] for row in rows)
        n = len(values)
        if n % 2 == 0:
            return (values[n // 2 - 1] + values[n // 2]) / 2
        return values[n // 2]

    def insert_alert(self, alert: RegressionAlert) -> int:
        """Record a regression alert."""
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO regression_alerts
                (category, current_value, baseline_value, change_percent, threshold_percent,
                 is_regression, trend, commit_hash, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    alert.category,
                    alert.current_value,
                    alert.baseline_value,
                    alert.change_percent,
                    alert.threshold_percent,
                    1 if alert.is_regression else 0,
                    alert.trend,
                    alert.commit,
                    datetime.now().isoformat(),
                ),
            )
            conn.commit()
            return cursor.lastrowid or 0

    def get_alerts(
        self,
        category: Optional[str] = None,
        *,
        unacknowledged_only: bool = False,
        limit: int = 100,
    ) -> list[RegressionAlert]:
        """Get regression alerts."""
        with self._connect() as conn:
            query = "SELECT * FROM regression_alerts WHERE 1=1"
            params = []

            if category:
                query += " AND category = ?"
                params.append(category)

            if unacknowledged_only:
                query += " AND acknowledged = 0"

            query += " ORDER BY timestamp DESC LIMIT ?"
            params.append(limit)

            rows = conn.execute(query, params).fetchall()

        return [
            RegressionAlert(
                category=row["category"],
                current_value=row["current_value"],
                baseline_value=row["baseline_value"],
                change_percent=row["change_percent"],
                threshold_percent=row["threshold_percent"],
                is_regression=bool(row["is_regression"]),
                trend=row["trend"],
                commit=row["commit_hash"],
            )
            for row in rows
        ]


# ──────────────────────────────────────────────────────────────────────────────
# Regression Detection
# ──────────────────────────────────────────────────────────────────────────────

class RegressionDetector:
    """Detect benchmark regressions with configurable thresholds."""

    def __init__(
        self,
        db: BenchmarkDatabase,
        *,
        threshold_percent: float = DEFAULT_THRESHOLD_PERCENT,
        min_samples: int = DEFAULT_MIN_SAMPLES,
    ):
        self.db = db
        self.threshold_percent = threshold_percent
        self.min_samples = min_samples

    def check(self, result: BenchmarkResult) -> Optional[RegressionAlert]:
        """
        Check a benchmark result for regression.

        Returns a RegressionAlert if regression detected, None otherwise.
        """
        baseline = self.db.get_baseline(
            result.category,
            exclude_commit=result.commit,
            min_samples=self.min_samples,
        )

        if baseline is None:
            return None  # Not enough history

        # Calculate change percentage
        if baseline == 0:
            change_percent = 0.0 if result.value == 0 else float("inf")
        else:
            change_percent = ((result.value - baseline) / baseline) * 100

        # Determine if regression (depends on whether higher is better)
        # For most metrics, lower is better (latency, memory), but for
        # accuracy/recall metrics, higher is better
        higher_is_better = result.category in (
            "recall@10",
            "qa_accuracy",
            "longmemeval_accuracy",
            "erpnext_cross_tool_accuracy",
        )

        if higher_is_better:
            # Regression = significant decrease
            is_regression = change_percent < -self.threshold_percent
        else:
            # Regression = significant increase
            is_regression = change_percent > self.threshold_percent

        # Determine trend
        if abs(change_percent) < self.threshold_percent / 2:
            trend = "stable"
        elif change_percent > 0:
            trend = "improving" if higher_is_better else "degrading"
        else:
            trend = "degrading" if higher_is_better else "improving"

        alert = RegressionAlert(
            category=result.category,
            current_value=result.value,
            baseline_value=baseline,
            change_percent=change_percent,
            threshold_percent=self.threshold_percent,
            is_regression=is_regression,
            trend=trend,
            commit=result.commit,
        )

        # Store alert
        self.db.insert_alert(alert)

        return alert if is_regression else None

    def check_all(self, results: list[BenchmarkResult]) -> list[RegressionAlert]:
        """Check multiple benchmark results."""
        alerts = []
        for result in results:
            alert = self.check(result)
            if alert:
                alerts.append(alert)
        return alerts


# ──────────────────────────────────────────────────────────────────────────────
# Git Integration
# ──────────────────────────────────────────────────────────────────────────────

def get_git_info(repo_path: Path) -> tuple[str, str]:
    """Get current commit hash and branch name."""
    import subprocess

    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_path,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()[:12]
    except Exception:
        commit = "unknown"

    try:
        branch = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=repo_path,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except Exception:
        branch = "unknown"

    return commit, branch


# ──────────────────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────────────────

def _cli():
    """CLI entry point for benchmark regression detection."""
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="Benchmark regression detection for Graphify"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Record command
    record_parser = subparsers.add_parser("record", help="Record a benchmark result")
    record_parser.add_argument("category", help="Benchmark category")
    record_parser.add_argument("value", type=float, help="Benchmark value")
    record_parser.add_argument("--unit", default="count", help="Unit of measurement")
    record_parser.add_argument("--db", type=Path, help="Database path")
    record_parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Git repo path")
    record_parser.add_argument("--metadata", type=json.loads, default="{}", help="JSON metadata")

    # Check command
    check_parser = subparsers.add_parser("check", help="Check for regressions")
    check_parser.add_argument("category", help="Benchmark category")
    check_parser.add_argument("value", type=float, help="Benchmark value")
    check_parser.add_argument("--unit", default="count", help="Unit of measurement")
    check_parser.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD_PERCENT, help="Regression threshold %")
    check_parser.add_argument("--db", type=Path, help="Database path")
    check_parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Git repo path")

    # History command
    history_parser = subparsers.add_parser("history", help="Show benchmark history")
    history_parser.add_argument("category", help="Benchmark category")
    history_parser.add_argument("--db", type=Path, help="Database path")
    history_parser.add_argument("--days", type=int, default=DEFAULT_HISTORY_DAYS, help="Days of history")
    history_parser.add_argument("--limit", type=int, default=20, help="Max results")

    # Alerts command
    alerts_parser = subparsers.add_parser("alerts", help="Show regression alerts")
    alerts_parser.add_argument("--category", help="Filter by category")
    alerts_parser.add_argument("--db", type=Path, help="Database path")
    alerts_parser.add_argument("--unacknowledged", action="store_true", help="Only unacknowledged")
    alerts_parser.add_argument("--limit", type=int, default=20, help="Max results")

    args = parser.parse_args()

    # Default database path
    db_path = args.db or (Path.cwd() / ".graphify_benchmarks.db")
    db = BenchmarkDatabase(db_path)

    if args.command == "record":
        commit, branch = get_git_info(args.repo)
        result = BenchmarkResult(
            category=args.category,
            value=args.value,
            unit=args.unit,
            timestamp=datetime.now().isoformat(),
            commit=commit,
            branch=branch,
            metadata=args.metadata,
        )
        db.insert(result)
        print(f"Recorded: {args.category} = {args.value} {args.unit} @ {commit}")

    elif args.command == "check":
        commit, branch = get_git_info(args.repo)
        detector = RegressionDetector(db, threshold_percent=args.threshold)
        result = BenchmarkResult(
            category=args.category,
            value=args.value,
            unit=args.unit,
            timestamp=datetime.now().isoformat(),
            commit=commit,
            branch=branch,
        )
        alert = detector.check(result)
        if alert:
            print(f"⚠️  REGRESSION DETECTED: {alert.category}")
            print(f"   Current: {alert.current_value} {args.unit}")
            print(f"   Baseline: {alert.baseline_value} {args.unit}")
            print(f"   Change: {alert.change_percent:+.1f}% (threshold: {alert.threshold_percent}%)")
            print(f"   Trend: {alert.trend}")
            sys.exit(1)
        else:
            baseline = db.get_baseline(args.category, exclude_commit=commit)
            if baseline is not None:
                change = ((args.value - baseline) / baseline) * 100 if baseline != 0 else 0
                print(f"✓ No regression: {args.category} = {args.value} {args.unit} (baseline: {baseline}, change: {change:+.1f}%)")
            else:
                print(f"✓ No regression: {args.category} = {args.value} {args.unit} (insufficient history)")

    elif args.command == "history":
        results = db.get_history(args.category, days=args.days, limit=args.limit)
        if not results:
            print(f"No history for category: {args.category}")
        else:
            print(f"History for {args.category} (last {args.days} days):")
            for r in results:
                print(f"  {r.timestamp} @ {r.commit} ({r.branch}): {r.value} {r.unit}")

    elif args.command == "alerts":
        alerts = db.get_alerts(
            category=args.category,
            unacknowledged_only=args.unacknowledged,
            limit=args.limit,
        )
        if not alerts:
            print("No regression alerts")
        else:
            for a in alerts:
                status = "🔴 REGRESSION" if a.is_regression else "🟡 WARNING"
                ack = " [ACK]" if False else ""  # Would need to add acknowledged field
                print(f"{status} {a.category} @ {a.commit}: {a.change_percent:+.1f}% ({a.trend})")


if __name__ == "__main__":
    _cli()