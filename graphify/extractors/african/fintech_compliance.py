"""
FinTech compliance extractor for Graphify.

Extracts regulatory compliance patterns for African FinTech:
- KRA (Kenya Revenue Authority) - Kenya
- URA (Uganda Revenue Authority) - Uganda
- FIRS (Federal Inland Revenue Service) - Nigeria
- GRA (Ghana Revenue Authority) - Ghana
- SARS (South African Revenue Service) - South Africa
- BCEAO (Central Bank of West African States) - CFA zone
- BEAC (Bank of Central African States) - CFA zone
- Central banks and financial regulators
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from graphify.ids import make_id
from graphify.security import sanitize_label


# ──────────────────────────────────────────────────────────────────────────────
# FinTech Compliance Patterns by Regulator
# ──────────────────────────────────────────────────────────────────────────────

# Kenya Revenue Authority (KRA) patterns
KRA_PATTERNS = {
    "python": [
        r"kra\.gov\.ke",
        r"KRA_PIN",
        r"iTax",
        r"TIMS",
        r"ETR",
        r"VAT\s*compliance",
        r"withholding\s*tax",
        r"PAYE",
        r"NHIF",
        r"NSSF",
        r"HELB",
        r"kra_integration",
        r"kra_api",
        r"submit_vat",
        r"file_returns",
    ],
    "javascript": [
        r"kra\.gov\.ke",
        r"KRA_PIN",
        r"iTax",
        r"TIMS",
        r"ETR",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"NHIF",
        r"NSSF",
        r"kraIntegration",
        r"kraApi",
        r"submitVat",
        r"fileReturns",
    ],
    "php": [
        r"kra\.gov\.ke",
        r"KRA_PIN",
        r"iTax",
        r"TIMS",
        r"ETR",
        r"VAT.*compliance",
        r"KRAIntegration",
    ],
    "go": [
        r"kra\.gov\.ke",
        r"KRA_PIN",
        r"iTax",
        r"TIMS",
    ],
    "java": [
        r"kra\.gov\.ke",
        r"KRA_PIN",
        r"iTax",
        r"TIMS",
    ],
    "csharp": [
        r"kra\.gov\.ke",
        r"KRA_PIN",
        r"iTax",
        r"TIMS",
    ],
}

# Uganda Revenue Authority (URA) patterns
URA_PATTERNS = {
    "python": [
        r"ura\.go\.ug",
        r"URA_TIN",
        r"eTax",
        r"EFRIS",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"NSSF",
        r"ura_integration",
        r"ura_api",
        r"submit_vat",
        r"file_returns",
    ],
    "javascript": [
        r"ura\.go\.ug",
        r"URA_TIN",
        r"eTax",
        r"EFRIS",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"NSSF",
        r"uraIntegration",
        r"uraApi",
    ],
    "php": [
        r"ura\.go\.ug",
        r"URA_TIN",
        r"eTax",
        r"EFRIS",
    ],
    "go": [
        r"ura\.go\.ug",
        r"URA_TIN",
        r"eTax",
    ],
    "java": [
        r"ura\.go\.ug",
        r"URA_TIN",
        r"eTax",
    ],
    "csharp": [
        r"ura\.go\.ug",
        r"URA_TIN",
        r"eTax",
    ],
}

# Federal Inland Revenue Service (FIRS) - Nigeria patterns
FIRS_PATTERNS = {
    "python": [
        r"firs\.gov\.ng",
        r"TIN",
        r"TaxPro",
        r"eTax",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"CIT",
        r"PPT",
        r"EDUCATION_TAX",
        r"NITDA_LEVY",
        r"firs_integration",
        r"firs_api",
        r"submit_vat",
        r"file_returns",
    ],
    "javascript": [
        r"firs\.gov\.ng",
        r"TIN",
        r"TaxPro",
        r"eTax",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"CIT",
        r"firsIntegration",
        r"firsApi",
    ],
    "php": [
        r"firs\.gov\.ng",
        r"TIN",
        r"TaxPro",
    ],
    "go": [
        r"firs\.gov\.ng",
        r"TIN",
        r"TaxPro",
    ],
    "java": [
        r"firs\.gov\.ng",
        r"TIN",
        r"TaxPro",
    ],
    "csharp": [
        r"firs\.gov\.ng",
        r"TIN",
        r"TaxPro",
    ],
}

# Ghana Revenue Authority (GRA) patterns
GRA_PATTERNS = {
    "python": [
        r"gra\.gov\.gh",
        r"GRA_TIN",
        r"eTax",
        r"Ghana\.gov",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"SSNIT",
        r"NHIL",
        r"GETFUND",
        r"COVID_LEVY",
        r"gra_integration",
        r"gra_api",
        r"submit_vat",
        r"file_returns",
    ],
    "javascript": [
        r"gra\.gov\.gh",
        r"GRA_TIN",
        r"eTax",
        r"Ghana\.gov",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"SSNIT",
        r"graIntegration",
        r"graApi",
    ],
    "php": [
        r"gra\.gov\.gh",
        r"GRA_TIN",
        r"eTax",
    ],
    "go": [
        r"gra\.gov\.gh",
        r"GRA_TIN",
        r"eTax",
    ],
    "java": [
        r"gra\.gov\.gh",
        r"GRA_TIN",
        r"eTax",
    ],
    "csharp": [
        r"gra\.gov\.gh",
        r"GRA_TIN",
        r"eTax",
    ],
}

# South African Revenue Service (SARS) patterns
SARS_PATTERNS = {
    "python": [
        r"sars\.gov\.za",
        r"SARS_TIN",
        r"eFiling",
        r"Tax_Types",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"UIF",
        r"SDL",
        r"ETI",
        r"sars_integration",
        r"sars_api",
        r"submit_vat",
        r"file_returns",
        r"ITR14",
        r"IRP6",
    ],
    "javascript": [
        r"sars\.gov\.za",
        r"SARS_TIN",
        r"eFiling",
        r"Tax_Types",
        r"VAT.*compliance",
        r"withholding.*tax",
        r"PAYE",
        r"UIF",
        r"sarsIntegration",
        r"sarsApi",
    ],
    "php": [
        r"sars\.gov\.za",
        r"SARS_TIN",
        r"eFiling",
    ],
    "go": [
        r"sars\.gov\.za",
        r"SARS_TIN",
        r"eFiling",
    ],
    "java": [
        r"sars\.gov\.za",
        r"SARS_TIN",
        r"eFiling",
    ],
    "csharp": [
        r"sars\.gov\.za",
        r"SARS_TIN",
        r"eFiling",
    ],
}

# Central Bank patterns (BCEAO, BEAC, etc.)
CENTRAL_BANK_PATTERNS = {
    "python": [
        r"bceao\.int",
        r"beac\.int",
        r"cbn\.gov\.ng",  # Central Bank of Nigeria
        r"bankofghana\.gov\.gh",
        r"centralbank\.go\.ug",
        r"centralbank\.co\.ke",
        r"banque-centrale\.com",
        r"PSD2",
        r"Open_Banking",
        r"API_standard",
        r"regulatory_sandbox",
    ],
    "javascript": [
        r"bceao\.int",
        r"beac\.int",
        r"cbn\.gov\.ng",
        r"bankofghana\.gov\.gh",
        r"PSD2",
        r"Open_Banking",
    ],
    "php": [
        r"bceao\.int",
        r"beac\.int",
        r"cbn\.gov\.ng",
    ],
    "go": [
        r"bceao\.int",
        r"beac\.int",
    ],
    "java": [
        r"bceao\.int",
        r"beac\.int",
    ],
    "csharp": [
        r"bceao\.int",
        r"beac\.int",
    ],
}

# AML/CFT (Anti-Money Laundering / Counter-Financing of Terrorism) patterns
AML_PATTERNS = {
    "python": [
        r"aml",
        r"cft",
        r"kyc",
        r"know_your_customer",
        r"customer_due_diligence",
        r"enhanced_due_diligence",
        r"suspicious_transaction",
        r"str",
        r"ctr",
        r"financial_intelligence",
        r"fiu",
        r"sanctions_screening",
        r"pep",
        r"politically_exposed",
        r"beneficial_owner",
        r"source_of_funds",
        r"source_of_wealth",
    ],
    "javascript": [
        r"aml",
        r"cft",
        r"kyc",
        r"knowYourCustomer",
        r"customerDueDiligence",
        r"enhancedDueDiligence",
        r"suspiciousTransaction",
        r"sanctionsScreening",
        r"pep",
        r"politicallyExposed",
        r"beneficialOwner",
    ],
    "typescript": [
        r"aml",
        r"cft",
        r"kyc",
        r"knowYourCustomer",
        r"customerDueDiligence",
        r"sanctionsScreening",
        r"pep",
    ],
    "php": [
        r"aml",
        r"cft",
        r"kyc",
    ],
    "go": [
        r"aml",
        r"cft",
        r"kyc",
    ],
    "java": [
        r"aml",
        r"cft",
        r"kyc",
    ],
    "csharp": [
        r"aml",
        r"cft",
        r"kyc",
    ],
}

# PCI DSS patterns
PCI_DSS_PATTERNS = {
    "python": [
        r"pci_dss",
        r"pci.*compliance",
        r"cardholder_data",
        r"CHD",
        r"SAD",
        r"tokenization",
        r"encryption.*card",
        r"PA_DSS",
        r"SAQ",
        r"ROC",
        r"AOC",
        r"QSA",
        r"ASV",
    ],
    "javascript": [
        r"pciDSS",
        r"pci.*compliance",
        r"cardholderData",
        r"tokenization",
        r"SAQ",
    ],
    "typescript": [
        r"pciDSS",
        r"pci.*compliance",
    ],
    "php": [
        r"pci_dss",
        r"pci.*compliance",
    ],
    "go": [
        r"pci_dss",
        r"pci.*compliance",
    ],
    "java": [
        r"pci_dss",
        r"pci.*compliance",
    ],
    "csharp": [
        r"pci_dss",
        r"pci.*compliance",
    ],
}

# Financial reporting patterns
FINANCIAL_REPORTING_PATTERNS = {
    "python": [
        r"ifrs",
        r"gaap",
        r"financial_reporting",
        r"trial_balance",
        r"general_ledger",
        r"chart_of_accounts",
        r"cost_center",
        r"profit_center",
        r"reconciliation",
        r"month_end_close",
        r"year_end_close",
        r"audit_trail",
    ],
    "javascript": [
        r"ifrs",
        r"gaap",
        r"financialReporting",
        r"trialBalance",
        r"generalLedger",
        r"chartOfAccounts",
    ],
    "php": [
        r"ifrs",
        r"gaap",
    ],
    "go": [
        r"ifrs",
        r"gaap",
    ],
    "java": [
        r"ifrs",
        r"gaap",
    ],
    "csharp": [
        r"ifrs",
        r"gaap",
    ],
}

# Combined patterns by category
COMPLIANCE_PATTERNS = {
    "kra": KRA_PATTERNS,
    "ura": URA_PATTERNS,
    "firs": FIRS_PATTERNS,
    "gra": GRA_PATTERNS,
    "sars": SARS_PATTERNS,
    "central_bank": CENTRAL_BANK_PATTERNS,
    "aml_cft": AML_PATTERNS,
    "pci_dss": PCI_DSS_PATTERNS,
    "financial_reporting": FINANCIAL_REPORTING_PATTERNS,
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
    for category, lang_patterns in COMPLIANCE_PATTERNS.items():
        compiled[category] = {}
        for lang, patterns in lang_patterns.items():
            compiled[category][lang] = [
                re.compile(p, re.IGNORECASE | re.MULTILINE) for p in patterns
            ]
    return compiled


_COMPILED_PATTERNS = _compile_patterns()


def _get_language(path: Path) -> str:
    """Determine language from file extension."""
    return EXT_TO_LANG.get(path.suffix.lower(), "text")


def _scan_file(path: Path, content: str) -> list[dict[str, Any]]:
    """Scan a file for FinTech compliance patterns."""
    lang = _get_language(path)
    matches = []

    for category, lang_patterns in _COMPILED_PATTERNS.items():
        patterns = lang_patterns.get(lang, [])
        for pattern in patterns:
            for match in pattern.finditer(content):
                line_no = content[:match.start()].count("\n") + 1
                matches.append({
                    "category": category,
                    "pattern": pattern.pattern,
                    "match": match.group()[:100],
                    "line": line_no,
                    "column": match.start() - content.rfind("\n", 0, match.start()),
                })

    return matches


def _classify_compliance_pattern(match_text: str, category: str) -> str:
    """Classify the type of compliance pattern matched."""
    match_lower = match_text.lower()

    if category == "aml_cft":
        if any(kw in match_lower for kw in ["kyc", "know_your_customer"]):
            return "KYC"
        elif any(kw in match_lower for kw in ["pep", "politically_exposed"]):
            return "PEP Screening"
        elif any(kw in match_lower for kw in ["sanctions", "screening"]):
            return "Sanctions Screening"
        elif any(kw in match_lower for kw in ["due_diligence", "edd", "cdd"]):
            return "Due Diligence"
        elif any(kw in match_lower for kw in ["suspicious", "str", "ctr"]):
            return "Transaction Monitoring"
        elif any(kw in match_lower for kw in ["beneficial_owner"]):
            return "Beneficial Ownership"
    elif category == "pci_dss":
        if any(kw in match_lower for kw in ["tokenization"]):
            return "Tokenization"
        elif any(kw in match_lower for kw in ["encryption"]):
            return "Encryption"
        elif any(kw in match_lower for kw in ["saq", "roc", "aoc"]):
            return "Compliance Validation"
    elif category in ("kra", "ura", "firs", "gra", "sars"):
        if any(kw in match_lower for kw in ["vat", "value_added_tax"]):
            return "VAT Compliance"
        elif any(kw in match_lower for kw in ["withholding", "wht"]):
            return "Withholding Tax"
        elif any(kw in match_lower for kw in ["pay", "paye"]):
            return "PAYE"
        elif any(kw in match_lower for kw in ["return", "filing"]):
            return "Tax Filing"
        elif any(kw in match_lower for kw in ["tin", "pin"]):
            return "Tax Identification"
    elif category == "central_bank":
        if any(kw in match_lower for kw in ["psd2", "open_banking"]):
            return "Open Banking"
        elif any(kw in match_lower for kw in ["sandbox"]):
            return "Regulatory Sandbox"
        elif any(kw in match_lower for kw in ["api_standard"]):
            return "API Standard"
    elif category == "financial_reporting":
        if any(kw in match_lower for kw in ["ifrs", "gaap"]):
            return "Accounting Standards"
        elif any(kw in match_lower for kw in ["reconciliation"]):
            return "Reconciliation"
        elif any(kw in match_lower for kw in ["audit_trail"]):
            return "Audit Trail"

    return category.replace("_", " ").title()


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


def extract_fintech_compliance(path: Path) -> dict[str, Any]:
    """
    Extract FinTech compliance patterns from a file.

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

    # Group matches by category
    categories_found: dict[str, list[dict]] = {}
    for match in matches:
        categories_found.setdefault(match["category"], []).append(match)

    category_names = {
        "kra": "Kenya Revenue Authority (KRA)",
        "ura": "Uganda Revenue Authority (URA)",
        "firs": "Federal Inland Revenue Service (FIRS)",
        "gra": "Ghana Revenue Authority (GRA)",
        "sars": "South African Revenue Service (SARS)",
        "central_bank": "Central Banks (BCEAO, BEAC, CBN, etc.)",
        "aml_cft": "AML/CFT Compliance",
        "pci_dss": "PCI DSS Compliance",
        "financial_reporting": "Financial Reporting (IFRS/GAAP)",
    }

    for category_id, category_matches in categories_found.items():
        category_name = category_names.get(category_id, category_id.replace("_", " ").title())

        # Create category node
        category_nid = make_id(str_path, "compliance_category", category_id)
        _add_node(nodes, seen_node_ids,
            nid=category_nid, label=category_name, kind="compliance_category",
            source_file=str_path, line=category_matches[0]["line"],
            metadata={"category_id": category_id}
        )

        # Edge: file -> category
        _add_edge(edges, seen_edge_keys,
            source=file_nid, target=category_nid, relation="implements",
            source_file=str_path, line=category_matches[0]["line"],
            context="fintech_compliance"
        )

        # Create pattern nodes for each unique pattern type
        pattern_types = set()
        for match in category_matches:
            pattern_type = _classify_compliance_pattern(match["match"], category_id)
            if pattern_type and pattern_type not in pattern_types:
                pattern_types.add(pattern_type)
                pattern_nid = make_id(str_path, "compliance_pattern", category_id, pattern_type)
                _add_node(nodes, seen_node_ids,
                    nid=pattern_nid, label=pattern_type, kind="compliance_pattern",
                    source_file=str_path, line=match["line"],
                    metadata={"category_id": category_id, "pattern_type": pattern_type}
                )
                _add_edge(edges, seen_edge_keys,
                    source=category_nid, target=pattern_nid, relation="requires",
                    source_file=str_path, line=match["line"]
                )

    return {"nodes": nodes, "edges": edges}


def extract_fintech_compliance_from_directory(
    directory: Path,
    *,
    extensions: tuple[str, ...] = (".py", ".js", ".ts", ".php", ".go", ".java", ".cs"),
    max_files: int = 10000,
) -> dict[str, list[dict]]:
    """
    Extract FinTech compliance patterns from all code files in a directory.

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
                result = extract_fintech_compliance(path)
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
    """CLI entry point for FinTech compliance extraction."""
    import argparse
    import json
    import sys

    parser = argparse.ArgumentParser(
        description="Extract FinTech compliance patterns from codebases"
    )
    parser.add_argument("path", type=Path, help="File or directory to scan")
    parser.add_argument("-o", "--output", type=Path, help="Output JSON file")
    parser.add_argument("--extensions", nargs="+", default=[".py", ".js", ".ts", ".php", ".go", ".java", ".cs"])
    parser.add_argument("--max-files", type=int, default=10000)
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")

    args = parser.parse_args()

    if args.path.is_file():
        result = extract_fintech_compliance(args.path)
    elif args.path.is_dir():
        result = extract_fintech_compliance_from_directory(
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