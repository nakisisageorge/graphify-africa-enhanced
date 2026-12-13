"""
Mobile Money SDK extractor for Graphify (standalone).

Extracts mobile money integration patterns from codebases:
- M-Pesa Daraja API (Kenya, Tanzania, etc.)
- MTN MoMo API (Uganda, Ghana, Rwanda, etc.)
- Africa's Talking API
- Flutterwave API
- Paystack API
- Chipper Cash API
- And more...

This is a standalone extractor that can be run independently or integrated
into the Graphify extraction pipeline.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from graphify.african.mobile_money import get_provider, list_providers
from graphify.ids import make_id
from graphify.security import sanitize_label


# ──────────────────────────────────────────────────────────────────────────────
# Mobile Money SDK Patterns
# ──────────────────────────────────────────────────────────────────────────────

# M-Pesa Daraja patterns
MPESA_PATTERNS = {
    "python": [
        r"from\s+mpesa\s+import",
        r"import\s+mpesa",
        r"MpesaClient\s*\(",
        r"DarajaClient\s*\(",
        r"mpesa\.STKPush",
        r"mpesa\.B2C",
        r"mpesa\.B2B",
        r"mpesa\.C2B",
        r"ConsumerKey\s*=",
        r"ConsumerSecret\s*=",
        r"BusinessShortCode\s*=",
        r"PassKey\s*=",
        r"LipaNaMpesaOnline",
        r"MpesaExpress",
        r"STKPushQuery",
        r"TransactionStatusQuery",
        r"AccountBalanceQuery",
        r"ReverseTransaction",
    ],
    "javascript": [
        r"require\(['\"]mpesa['\"]\)",
        r"import.*from\s+['\"]mpesa['\"]",
        r"new\s+Mpesa\s*\(",
        r"mpesa\.STKPush",
        r"mpesa\.B2C",
        r"mpesa\.B2B",
        r"mpesa\.C2B",
        r"consumerKey\s*:",
        r"consumerSecret\s*:",
        r"businessShortCode\s*:",
        r"passKey\s*:",
        r"lipaNaMpesaOnline",
        r"STKPushQuery",
    ],
    "typescript": [
        r"import.*from\s+['\"]mpesa['\"]",
        r"new\s+Mpesa\s*\(",
        r"MpesaClient",
        r"STKPushRequest",
        r"B2CRequest",
        r"consumerKey\s*:",
        r"businessShortCode\s*:",
    ],
    "php": [
        r"use\s+Mpesa\\",
        r"new\s+Mpesa\s*\(",
        r"Mpesa::",
        r"STKPush",
        r"B2C",
        r"B2B",
        r"ConsumerKey",
        r"ConsumerSecret",
        r"BusinessShortCode",
    ],
    "go": [
        r"github\.com/.*mpesa",
        r"mpesa\.NewClient",
        r"mpesa\.STKPush",
        r"mpesa\.B2C",
        r"ConsumerKey",
        r"BusinessShortCode",
    ],
    "java": [
        r"import.*\.mpesa\.",
        r"new\s+MpesaClient\s*\(",
        r"\.stkPush\s*\(",
        r"\.b2c\s*\(",
        r"CONSUMER_KEY",
        r"BUSINESS_SHORT_CODE",
    ],
    "csharp": [
        r"using\s+Mpesa;",
        r"new\s+MpesaClient\s*\(",
        r"\.STKPush\s*\(",
        r"\.B2C\s*\(",
        r"ConsumerKey",
        r"BusinessShortCode",
    ],
}

# MTN MoMo patterns
MTN_MOMO_PATTERNS = {
    "python": [
        r"from\s+momo\s+import",
        r"import\s+momo",
        r"MomoClient\s*\(",
        r"MTNMoMo\s*\(",
        r"momo\.Collection",
        r"momo\.Disbursement",
        r"momo\.Remittance",
        r"ApiUser",
        r"ApiKey",
        r"SubscriptionKey",
        r"TargetEnvironment",
        r"RequestToPay",
        r"RequestToPayWithMetadata",
    ],
    "javascript": [
        r"require\(['\"]mtn-momo['\"]\)",
        r"import.*from\s+['\"]mtn-momo['\"]",
        r"new\s+MomoClient\s*\(",
        r"momo\.Collection",
        r"momo\.Disbursement",
        r"apiUser",
        r"apiKey",
        r"subscriptionKey",
        r"requestToPay",
    ],
    "typescript": [
        r"import.*from\s+['\"]mtn-momo['\"]",
        r"MomoClient",
        r"CollectionRequest",
        r"DisbursementRequest",
        r"apiUser\s*:",
        r"subscriptionKey\s*:",
    ],
    "php": [
        r"use\s+MtnMomo\\",
        r"new\s+MomoClient\s*\(",
        r"Collection::",
        r"Disbursement::",
        r"ApiUser",
        r"SubscriptionKey",
    ],
    "go": [
        r"github\.com/.*momo",
        r"momo\.NewClient",
        r"momo\.Collection",
        r"momo\.Disbursement",
    ],
    "java": [
        r"import.*\.momo\.",
        r"new\s+MomoClient\s*\(",
        r"\.collection\s*\(",
        r"\.disbursement\s*\(",
    ],
    "csharp": [
        r"using\s+MtnMomo;",
        r"new\s+MomoClient\s*\(",
        r"\.Collection\s*\(",
        r"\.Disbursement\s*\(",
    ],
}

# Africa's Talking patterns
AFRICAS_TALKING_PATTERNS = {
    "python": [
        r"import\s+africastalking",
        r"from\s+africastalking\s+import",
        r"africastalking\.initialize",
        r"africastalking\.SMS",
        r"africastalking\.Airtime",
        r"africastalking\.Payment",
        r"africastalking\.Voice",
        r"username\s*=",
        r"api_key\s*=",
        r"AT_USERNAME",
        r"AT_API_KEY",
    ],
    "javascript": [
        r"require\(['\"]africastalking['\"]\)",
        r"import.*from\s+['\"]africastalking['\"]",
        r"AfricasTalking\s*\(",
        r"africastalking\.SMS",
        r"africastalking\.Airtime",
        r"africastalking\.Payment",
        r"username\s*:",
        r"apiKey\s*:",
    ],
    "typescript": [
        r"import.*from\s+['\"]africastalking['\"]",
        r"AfricasTalking",
        r"SMSOptions",
        r"PaymentOptions",
        r"username\s*:",
        r"apiKey\s*:",
    ],
    "php": [
        r"use\s+AfricasTalking\\",
        r"AfricasTalking\(",
        r"AfricasTalking::SMS",
        r"AfricasTalking::Payment",
    ],
    "go": [
        r"github\.com/.*africastalking",
        r"africastalking\.NewClient",
        r"africastalking\.SMS",
    ],
    "java": [
        r"import.*\.africastalking\.",
        r"AfricasTalking\.initialize",
        r"AfricasTalking\.SMS",
    ],
    "csharp": [
        r"using\s+AfricasTalking;",
        r"AfricasTalking\.Initialize",
        r"AfricasTalking\.SMS",
    ],
}

# Flutterwave patterns
FLUTTERWAVE_PATTERNS = {
    "python": [
        r"from\s+flutterwave\s+import",
        r"import\s+flutterwave",
        r"flutterwave\.Payment",
        r"flutterwave\.Transfer",
        r"flutterwave\.VirtualAccount",
        r"flutterwave\.Card",
        r"flutterwave\.Bank",
        r"FLUTTERWAVE_SECRET_KEY",
        r"FLUTTERWAVE_PUBLIC_KEY",
        r"FLW_SECRET_KEY",
        r"FLW_PUBLIC_KEY",
        r"Rave\s*\(",
        r"rave\.Card",
        r"rave\.BankTransfer",
    ],
    "javascript": [
        r"require\(['\"]flutterwave-node-v3['\"]\)",
        r"import.*from\s+['\"]flutterwave['\"]",
        r"new\s+Flutterwave\s*\(",
        r"flutterwave\.Payment",
        r"flutterwave\.Transfer",
        r"FLUTTERWAVE_SECRET_KEY",
        r"FLUTTERWAVE_PUBLIC_KEY",
    ],
    "typescript": [
        r"import.*from\s+['\"]flutterwave['\"]",
        r"Flutterwave",
        r"PaymentOptions",
        r"TransferOptions",
        r"secretKey\s*:",
        r"publicKey\s*:",
    ],
    "php": [
        r"use\s+Flutterwave\\",
        r"new\s+Flutterwave\s*\(",
        r"Flutterwave::",
        r"FLUTTERWAVE_SECRET_KEY",
    ],
    "go": [
        r"github\.com/.*flutterwave",
        r"flutterwave\.NewClient",
        r"flutterwave\.Payment",
    ],
    "java": [
        r"import.*\.flutterwave\.",
        r"new\s+Flutterwave\s*\(",
        r"\.payment\s*\(",
    ],
    "csharp": [
        r"using\s+Flutterwave;",
        r"new\s+FlutterwaveClient\s*\(",
        r"\.Payment\s*\(",
    ],
}

# Paystack patterns
PAYSTACK_PATTERNS = {
    "python": [
        r"import\s+paystack",
        r"from\s+paystack\s+import",
        r"paystack\.Transaction",
        r"paystack\.Customer",
        r"paystack\.Plan",
        r"paystack\.Subscription",
        r"paystack\.Transfer",
        r"PAYSTACK_SECRET_KEY",
        r"PAYSTACK_PUBLIC_KEY",
    ],
    "javascript": [
        r"require\(['\"]paystack['\"]\)",
        r"import.*from\s+['\"]paystack['\"]",
        r"new\s+Paystack\s*\(",
        r"paystack\.Transaction",
        r"paystack\.Customer",
        r"PAYSTACK_SECRET_KEY",
    ],
    "typescript": [
        r"import.*from\s+['\"]paystack['\"]",
        r"Paystack",
        r"TransactionOptions",
        r"CustomerOptions",
        r"secretKey\s*:",
    ],
    "php": [
        r"use\s+Paystack\\",
        r"new\s+Paystack\s*\(",
        r"Paystack::",
    ],
    "go": [
        r"github\.com/.*paystack",
        r"paystack\.NewClient",
    ],
    "java": [
        r"import.*\.paystack\.",
        r"new\s+PaystackClient\s*\(",
    ],
    "csharp": [
        r"using\s+Paystack;",
        r"new\s+PaystackClient\s*\(",
    ],
}

# Chipper Cash patterns
CHIPPER_CASH_PATTERNS = {
    "python": [
        r"import\s+chipper",
        r"from\s+chipper\s+import",
        r"chipper\.Transfer",
        r"chipper\.Wallet",
        r"CHIPPER_API_KEY",
    ],
    "javascript": [
        r"require\(['\"]chipper-cash['\"]\)",
        r"import.*from\s+['\"]chipper['\"]",
        r"new\s+Chipper\s*\(",
        r"chipper\.Transfer",
    ],
    "go": [
        r"github\.com/.*chipper",
        r"chipper\.NewClient",
    ],
}

# WorldRemit patterns
WORLDREMIT_PATTERNS = {
    "python": [
        r"import\s+worldremit",
        r"from\s+worldremit\s+import",
    ],
    "javascript": [
        r"require\(['\"]worldremit['\"]\)",
        r"import.*from\s+['\"]worldremit['\"]",
    ],
}

# Wave patterns
WAVE_PATTERNS = {
    "python": [
        r"import\s+wave",
        r"from\s+wave\s+import",
    ],
    "javascript": [
        r"require\(['\"]wave-money['\"]\)",
        r"import.*from\s+['\"]wave['\"]",
    ],
}

# Orange Money patterns
ORANGE_MONEY_PATTERNS = {
    "python": [
        r"import\s+orange_money",
        r"from\s+orange_money\s+import",
    ],
    "javascript": [
        r"require\(['\"]orange-money['\"]\)",
        r"import.*from\s+['\"]orange-money['\"]",
    ],
}

# Generic mobile money patterns (USSD, SIM toolkit, etc.)
GENERIC_MOBILE_MONEY_PATTERNS = {
    "python": [
        r"ussd\s*\(",
        r"sim_toolkit",
        r"mobile_money",
        r"USSD_CODE",
        r"STK_PUSH",
        r"STK_PULL",
    ],
    "javascript": [
        r"ussd\s*\(",
        r"simToolkit",
        r"mobileMoney",
        r"USSD_CODE",
    ],
    "typescript": [
        r"ussd\s*\(",
        r"simToolkit",
        r"mobileMoney",
    ],
}

# Combined patterns by provider
PROVIDER_PATTERNS = {
    "mpesa": MPESA_PATTERNS,
    "mtn_momo": MTN_MOMO_PATTERNS,
    "africastalking": AFRICAS_TALKING_PATTERNS,
    "flutterwave": FLUTTERWAVE_PATTERNS,
    "paystack": PAYSTACK_PATTERNS,
    "chipper_cash": CHIPPER_CASH_PATTERNS,
    "worldremit": WORLDREMIT_PATTERNS,
    "wave": WAVE_PATTERNS,
    "orange_money": ORANGE_MONEY_PATTERNS,
    "generic": GENERIC_MOBILE_MONEY_PATTERNS,
}

# File extensions to language mapping
EXT_TO_LANG = {
    ".py": "python",
    ".js": "javascript",
    ".jsx": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".php": "php",
    ".go": "go",
    ".java": "java",
    ".cs": "csharp",
    ".kt": "kotlin",
    ".swift": "swift",
    ".rb": "ruby",
    ".rs": "rust",
}


# ──────────────────────────────────────────────────────────────────────────────
# Extractor Functions
# ──────────────────────────────────────────────────────────────────────────────

def _compile_patterns() -> dict[str, dict[str, list[re.Pattern]]]:
    """Pre-compile all regex patterns."""
    compiled = {}
    for provider, lang_patterns in PROVIDER_PATTERNS.items():
        compiled[provider] = {}
        for lang, patterns in lang_patterns.items():
            compiled[provider][lang] = [
                re.compile(p, re.IGNORECASE | re.MULTILINE) for p in patterns
            ]
    return compiled


_COMPILED_PATTERNS = _compile_patterns()


def _get_language(path: Path) -> str:
    """Determine language from file extension."""
    return EXT_TO_LANG.get(path.suffix.lower(), "text")


def _scan_file(path: Path, content: str) -> list[dict[str, Any]]:
    """Scan a file for mobile money patterns."""
    lang = _get_language(path)
    matches = []

    for provider, lang_patterns in _COMPILED_PATTERNS.items():
        patterns = lang_patterns.get(lang, [])
        for pattern in patterns:
            for match in pattern.finditer(content):
                line_no = content[:match.start()].count("\n") + 1
                matches.append({
                    "provider": provider,
                    "pattern": pattern.pattern,
                    "match": match.group()[:100],
                    "line": line_no,
                    "column": match.start() - content.rfind("\n", 0, match.start()),
                })

    return matches


def _classify_pattern(match_text: str) -> str:
    """Classify the type of mobile money pattern matched."""
    match_lower = match_text.lower()

    if any(kw in match_lower for kw in ["stk", "push", "lipa", "express"]):
        return "STK Push"
    elif any(kw in match_lower for kw in ["b2c", "business.*customer"]):
        return "B2C Payment"
    elif any(kw in match_lower for kw in ["b2b", "business.*business"]):
        return "B2B Payment"
    elif any(kw in match_lower for kw in ["c2b", "customer.*business"]):
        return "C2B Payment"
    elif any(kw in match_lower for kw in ["collection", "request.*pay"]):
        return "Collection"
    elif any(kw in match_lower for kw in ["disbursement", "payout"]):
        return "Disbursement"
    elif any(kw in match_lower for kw in ["transfer", "send.*money"]):
        return "Transfer"
    elif any(kw in match_lower for kw in ["wallet", "account"]):
        return "Wallet Management"
    elif any(kw in match_lower for kw in ["ussd", "sim.*toolkit", "stk"]):
        return "USSD/SIM Toolkit"
    elif any(kw in match_lower for kw in ["webhook", "callback", "notification"]):
        return "Webhook/Callback"
    elif any(kw in match_lower for kw in ["auth", "token", "key", "secret", "credential"]):
        return "Authentication"
    elif any(kw in match_lower for kw in ["balance", "account.*balance"]):
        return "Balance Inquiry"
    elif any(kw in match_lower for kw in ["transaction.*status", "query.*status"]):
        return "Transaction Status"
    elif any(kw in match_lower for kw in ["reversal", "refund"]):
        return "Reversal/Refund"
    else:
        return "Integration"


def _add_node(nodes, seen, *, nid, label, kind, source_file, line, metadata=None):
    if nid in seen:
        return
    seen.add(nid)
    node = {
        "id": nid,
        "label": sanitize_label(label),
        "file_type": "code",
        "source_file": source_file,
        "source_location": f"L{line}",
    }
    if metadata:
        node["metadata"] = metadata
    nodes.append(node)


def _add_edge(edges, seen, *, source, target, relation, source_file, line, context=None):
    key = (source, target, relation)
    if key in seen:
        return
    seen.add(key)
    edge = {
        "source": source,
        "target": target,
        "relation": relation,
        "confidence": "EXTRACTED",
        "confidence_score": 1.0,
        "source_file": source_file,
        "source_location": f"L{line}",
        "weight": 1.0,
    }
    if context:
        edge["context"] = context
    edges.append(edge)


def extract_mobile_money(path: Path) -> dict[str, Any]:
    """
    Extract mobile money nodes and edges from a file.

    Returns dict with "nodes" and "edges" lists compatible with Graphify's format.
    """
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return {"nodes": [], "edges": [], "error": str(e)}

    matches = _scan_file(path, content)
    if not matches:
        return {"nodes": [], "edges": []}

    str_path = str(path)
    file_nid = make_id(str_path)
    nodes = []
    edges = []
    seen_node_ids = set()
    seen_edge_keys = set()

    # Add file node
    _add_node(nodes, seen_node_ids,
        nid=file_nid, label=path.name, kind="file",
        source_file=str_path, line=1
    )

    # Group matches by provider
    providers_found: dict[str, list[dict]] = {}
    for match in matches:
        providers_found.setdefault(match["provider"], []).append(match)

    for provider_id, provider_matches in providers_found.items():
        provider = get_provider(provider_id)
        provider_name = provider.name if provider else provider_id.replace("_", " ").title()

        # Create provider node
        provider_nid = make_id(str_path, "mobile_money_provider", provider_id)
        _add_node(nodes, seen_node_ids,
            nid=provider_nid, label=provider_name, kind="mobile_money_provider",
            source_file=str_path, line=provider_matches[0]["line"],
            metadata={
                "provider_id": provider_id,
                "country": provider.country if provider else "",
                "currency": provider.currency if provider else "",
                "ussd_code": provider.ussd_code if provider else "",
                "categories": provider.categories if provider else (),
            }
        )

        # Edge: file -> provider
        _add_edge(edges, seen_edge_keys,
            source=file_nid, target=provider_nid, relation="uses",
            source_file=str_path, line=provider_matches[0]["line"],
            context="mobile_money_integration"
        )

        # Create pattern nodes for each unique pattern type
        pattern_types = set()
        for match in provider_matches:
            pattern_type = _classify_pattern(match["match"])
            if pattern_type and pattern_type not in pattern_types:
                pattern_types.add(pattern_type)
                pattern_nid = make_id(str_path, "mobile_money_pattern", provider_id, pattern_type)
                _add_node(nodes, seen_node_ids,
                    nid=pattern_nid, label=pattern_type, kind="mobile_money_pattern",
                    source_file=str_path, line=match["line"],
                    metadata={"provider_id": provider_id, "pattern_type": pattern_type}
                )
                _add_edge(edges, seen_edge_keys,
                    source=provider_nid, target=pattern_nid, relation="implements",
                    source_file=str_path, line=match["line"]
                )

    return {"nodes": nodes, "edges": edges}


def extract_mobile_money_from_directory(
    directory: Path,
    *,
    extensions: tuple[str, ...] = (".py", ".js", ".ts", ".php", ".go", ".java", ".cs"),
    max_files: int = 10000,
) -> dict[str, list[dict]]:
    """
    Extract mobile money patterns from all code files in a directory.

    Args:
        directory: Root directory to scan
        extensions: File extensions to scan
        max_files: Maximum files to process

    Returns:
        Combined nodes and edges from all files
    """
    all_nodes = []
    all_edges = []
    seen_node_ids = set()
    seen_edge_keys = set()
    file_count = 0

    for ext in extensions:
        for path in directory.rglob(f"*{ext}"):
            if file_count >= max_files:
                break
            if path.is_file():
                result = extract_mobile_money(path)
                for node in result.get("nodes", []):
                    if node["id"] not in seen_node_ids:
                        seen_node_ids.add(node["id"])
                        all_nodes.append(node)
                for edge in result.get("edges", []):
                    key = (edge["source"], edge["target"], edge["relation"])
                    if key not in seen_edge_keys:
                        seen_edge_keys.add(key)
                        all_edges.append(edge)
                file_count += 1

    return {"nodes": all_nodes, "edges": all_edges}


# ──────────────────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────────────────

def _cli():
    """CLI entry point for mobile money extraction."""
    import argparse
    import json
    import sys

    parser = argparse.ArgumentParser(
        description="Extract mobile money SDK integrations from codebases"
    )
    parser.add_argument("path", type=Path, help="File or directory to scan")
    parser.add_argument("-o", "--output", type=Path, help="Output JSON file")
    parser.add_argument("--extensions", nargs="+", default=[".py", ".js", ".ts", ".php", ".go", ".java", ".cs"])
    parser.add_argument("--max-files", type=int, default=10000)
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")

    args = parser.parse_args()

    if args.path.is_file():
        result = extract_mobile_money(args.path)
    elif args.path.is_dir():
        result = extract_mobile_money_from_directory(
            args.path,
            extensions=tuple(args.extensions),
            max_files=args.max_files,
        )
    else:
        print(f"Error: {args.path} does not exist", file=sys.stderr)
        sys.exit(1)

    output = json.dumps(result, indent=2 if args.pretty else None)
    if args.output:
        args.output.write_text(output)
    else:
        print(output)


if __name__ == "__main__":
    _cli()