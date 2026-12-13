"""
African currencies module for Graphify.

Provides 23 African currencies with proper formatting, including CFA franc euro-peg.
All currency data follows ISO 4217 standards.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional


@dataclass(frozen=True)
class AfricanCurrency:
    """African currency with formatting rules."""
    code: str                    # ISO 4217 code (e.g., "NGN", "KES")
    name: str                    # Full name (e.g., "Nigerian Naira")
    symbol: str                  # Currency symbol (e.g., "₦", "KSh")
    decimal_places: int          # Number of decimal places (0, 2, or 3)
    symbol_position: str         # "before" or "after"
    thousands_separator: str     # Thousands separator
    decimal_separator: str       # Decimal separator
    is_cfa_franc: bool = False   # Whether this is a CFA franc (XOF/XAF)
    countries: tuple[str, ...] = ()  # Countries using this currency


# ──────────────────────────────────────────────────────────────────────────────
# African Currencies (23 total)
# CFA franc zone: XOF (West Africa, 8 countries), XAF (Central Africa, 6 countries)
# Both pegged to EUR at 1 EUR = 655.957 XOF/XAF
# ──────────────────────────────────────────────────────────────────────────────

AFRICAN_CURRENCIES: dict[str, AfricanCurrency] = {
    # West African CFA franc (XOF) - 8 countries, pegged to EUR
    "XOF": AfricanCurrency(
        code="XOF",
        name="West African CFA Franc",
        symbol="CFA",
        decimal_places=0,
        symbol_position="after",
        thousands_separator=" ",
        decimal_separator=",",
        is_cfa_franc=True,
        countries=("Benin", "Burkina Faso", "Guinea-Bissau", "Ivory Coast",
                   "Mali", "Niger", "Senegal", "Togo"),
    ),

    # Central African CFA franc (XAF) - 6 countries, pegged to EUR
    "XAF": AfricanCurrency(
        code="XAF",
        name="Central African CFA Franc",
        symbol="FCFA",
        decimal_places=0,
        symbol_position="after",
        thousands_separator=" ",
        decimal_separator=",",
        is_cfa_franc=True,
        countries=("Cameroon", "Central African Republic", "Chad",
                   "Republic of Congo", "Equatorial Guinea", "Gabon"),
    ),

    # Major African currencies
    "NGN": AfricanCurrency(
        code="NGN", name="Nigerian Naira", symbol="₦", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Nigeria",),
    ),
    "KES": AfricanCurrency(
        code="KES", name="Kenyan Shilling", symbol="KSh", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Kenya",),
    ),
    "ZAR": AfricanCurrency(
        code="ZAR", name="South African Rand", symbol="R", decimal_places=2,
        symbol_position="before", thousands_separator=" ", decimal_separator=".",
        countries=("South Africa", "Lesotho", "Namibia", "Eswatini"),
    ),
    "GHS": AfricanCurrency(
        code="GHS", name="Ghanaian Cedi", symbol="₵", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Ghana",),
    ),
    "EGP": AfricanCurrency(
        code="EGP", name="Egyptian Pound", symbol="E£", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Egypt",),
    ),
    "MAD": AfricanCurrency(
        code="MAD", name="Moroccan Dirham", symbol="MAD", decimal_places=2,
        symbol_position="after", thousands_separator=" ", decimal_separator=".",
        countries=("Morocco", "Western Sahara"),
    ),
    "TND": AfricanCurrency(
        code="TND", name="Tunisian Dinar", symbol="DT", decimal_places=3,
        symbol_position="after", thousands_separator=" ", decimal_separator=".",
        countries=("Tunisia",),
    ),
    "DZD": AfricanCurrency(
        code="DZD", name="Algerian Dinar", symbol="DA", decimal_places=2,
        symbol_position="after", thousands_separator=" ", decimal_separator=".",
        countries=("Algeria",),
    ),
    "ETB": AfricanCurrency(
        code="ETB", name="Ethiopian Birr", symbol="Br", decimal_places=2,
        symbol_position="after", thousands_separator=",", decimal_separator=".",
        countries=("Ethiopia",),
    ),
    "UGX": AfricanCurrency(
        code="UGX", name="Ugandan Shilling", symbol="USh", decimal_places=0,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Uganda",),
    ),
    "TZS": AfricanCurrency(
        code="TZS", name="Tanzanian Shilling", symbol="TSh", decimal_places=0,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Tanzania",),
    ),
    "RWF": AfricanCurrency(
        code="RWF", name="Rwandan Franc", symbol="RF", decimal_places=0,
        symbol_position="after", thousands_separator=" ", decimal_separator=".",
        countries=("Rwanda",),
    ),
    "ZMW": AfricanCurrency(
        code="ZMW", name="Zambian Kwacha", symbol="ZK", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Zambia",),
    ),
    "MWK": AfricanCurrency(
        code="MWK", name="Malawian Kwacha", symbol="MK", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Malawi",),
    ),
    "BWP": AfricanCurrency(
        code="BWP", name="Botswana Pula", symbol="P", decimal_places=2,
        symbol_position="before", thousands_separator=" ", decimal_separator=".",
        countries=("Botswana",),
    ),
    "NAD": AfricanCurrency(
        code="NAD", name="Namibian Dollar", symbol="N$", decimal_places=2,
        symbol_position="before", thousands_separator=" ", decimal_separator=".",
        countries=("Namibia",),
    ),
    "CDF": AfricanCurrency(
        code="CDF", name="Congolese Franc", symbol="FC", decimal_places=2,
        symbol_position="after", thousands_separator=" ", decimal_separator=".",
        countries=("Democratic Republic of Congo",),
    ),
    "AOA": AfricanCurrency(
        code="AOA", name="Angolan Kwanza", symbol="Kz", decimal_places=2,
        symbol_position="before", thousands_separator=" ", decimal_separator=".",
        countries=("Angola",),
    ),
    "STN": AfricanCurrency(
        code="STN", name="São Tomé and Príncipe Dobra", symbol="Db", decimal_places=2,
        symbol_position="after", thousands_separator=" ", decimal_separator=".",
        countries=("São Tomé and Príncipe",),
    ),
    "MUR": AfricanCurrency(
        code="MUR", name="Mauritian Rupee", symbol="₨", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Mauritius",),
    ),
    "SCR": AfricanCurrency(
        code="SCR", name="Seychellois Rupee", symbol="₨", decimal_places=2,
        symbol_position="before", thousands_separator=",", decimal_separator=".",
        countries=("Seychelles",),
    ),
    "KMF": AfricanCurrency(
        code="KMF", name="Comorian Franc", symbol="CF", decimal_places=0,
        symbol_position="after", thousands_separator=" ", decimal_separator=",",
        countries=("Comoros",),
    ),
}

# CFA franc euro-peg rate (fixed)
CFA_FRANC_EUR_RATE = Decimal("655.957")  # 1 EUR = 655.957 XOF/XAF


def get_currency(code: str) -> Optional[AfricanCurrency]:
    """Get currency by ISO code (case-insensitive)."""
    return AFRICAN_CURRENCIES.get(code.upper())


def list_currencies() -> list[AfricanCurrency]:
    """Return all African currencies sorted by code."""
    return sorted(AFRICAN_CURRENCIES.values(), key=lambda c: c.code)


def format_amount(
    amount: Decimal | float | int,
    currency_code: str,
    *,
    include_symbol: bool = True,
    include_code: bool = False,
) -> str:
    """
    Format an amount in the specified African currency.

    Args:
        amount: The amount to format
        currency_code: ISO 4217 currency code
        include_symbol: Whether to include the currency symbol
        include_code: Whether to include the ISO code

    Returns:
        Formatted amount string
    """
    currency = get_currency(currency_code)
    if not currency:
        raise ValueError(f"Unknown African currency: {currency_code}")

    amount_decimal = Decimal(str(amount))
    decimal_places = currency.decimal_places

    # Round to the correct number of decimal places
    if decimal_places > 0:
        quantizer = Decimal("0.1") ** decimal_places
        amount_decimal = amount_decimal.quantize(quantizer, rounding=ROUND_HALF_UP)

    # Format the number with separators
    integer_part = str(int(amount_decimal))
    if currency.thousands_separator != "":
        # Add thousands separators
        parts = []
        while len(integer_part) > 3:
            parts.append(integer_part[-3:])
            integer_part = integer_part[:-3]
        parts.append(integer_part)
        integer_part = currency.thousands_separator.join(reversed(parts))

    if decimal_places > 0:
        fractional_part = str(amount_decimal - int(amount_decimal))[2:].zfill(decimal_places)
        formatted = f"{integer_part}{currency.decimal_separator}{fractional_part}"
    else:
        formatted = integer_part

    # Add symbol
    if include_symbol:
        if currency.symbol_position == "before":
            formatted = f"{currency.symbol}{formatted}"
        else:
            formatted = f"{formatted} {currency.symbol}"

    # Add code
    if include_code:
        formatted = f"{formatted} {currency.code}"

    return formatted


def convert_cfa_to_eur(amount_cfa: Decimal | float | int) -> Decimal:
    """Convert CFA franc amount (XOF or XAF) to EUR using fixed peg rate."""
    return Decimal(str(amount_cfa)) / CFA_FRANC_EUR_RATE


def convert_eur_to_cfa(amount_eur: Decimal | float | int) -> Decimal:
    """Convert EUR to CFA franc amount (XOF or XAF) using fixed peg rate."""
    return Decimal(str(amount_eur)) * CFA_FRANC_EUR_RATE


def is_cfa_franc(currency_code: str) -> bool:
    """Check if a currency code is a CFA franc (XOF or XAF)."""
    currency = get_currency(currency_code)
    return currency.is_cfa_franc if currency else False


def get_cfa_countries(zone: str = "both") -> tuple[str, ...]:
    """
    Get countries using CFA franc.

    Args:
        zone: "XOF" for West Africa, "XAF" for Central Africa, "both" for all
    """
    if zone == "XOF":
        return AFRICAN_CURRENCIES["XOF"].countries
    elif zone == "XAF":
        return AFRICAN_CURRENCIES["XAF"].countries
    else:
        return AFRICAN_CURRENCIES["XOF"].countries + AFRICAN_CURRENCIES["XAF"].countries


__all__ = [
    "AfricanCurrency",
    "AFRICAN_CURRENCIES",
    "CFA_FRANC_EUR_RATE",
    "get_currency",
    "list_currencies",
    "format_amount",
    "convert_cfa_to_eur",
    "convert_eur_to_cfa",
    "is_cfa_franc",
    "get_cfa_countries",
]