"""
African formatting utilities for Graphify.

Provides number, date, phone, and address formatting for African locales.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional

from graphify.african.currencies import AfricanCurrency, get_currency, format_amount as _fmt_amount
from graphify.african.languages import AfricanLanguage, get_language


# ──────────────────────────────────────────────────────────────────────────────
# Number Formatting
# ──────────────────────────────────────────────────────────────────────────────

def format_number(
    value: Decimal | float | int,
    *,
    decimal_places: int = 2,
    thousands_separator: str = ",",
    decimal_separator: str = ".",
    min_integer_digits: int = 1,
) -> str:
    """
    Format a number with custom separators.

    Args:
        value: Number to format
        decimal_places: Number of decimal places
        thousands_separator: Character for thousands grouping
        decimal_separator: Character for decimal point
        min_integer_digits: Minimum integer digits (pads with zeros)

    Returns:
        Formatted number string
    """
    value_decimal = Decimal(str(value))

    if decimal_places > 0:
        quantizer = Decimal("0.1") ** decimal_places
        value_decimal = value_decimal.quantize(quantizer, rounding=ROUND_HALF_UP)

    # Split integer and fractional parts
    integer_part = str(int(value_decimal))
    if min_integer_digits > len(integer_part):
        integer_part = integer_part.zfill(min_integer_digits)

    # Add thousands separators
    if thousands_separator:
        parts = []
        while len(integer_part) > 3:
            parts.append(integer_part[-3:])
            integer_part = integer_part[:-3]
        parts.append(integer_part)
        integer_part = thousands_separator.join(reversed(parts))

    if decimal_places > 0:
        fractional_part = str(value_decimal - int(value_decimal))[2:].zfill(decimal_places)
        return f"{integer_part}{decimal_separator}{fractional_part}"

    return integer_part


def format_compact_number(
    value: Decimal | float | int,
    *,
    locale: str = "en",
    max_fraction_digits: int = 1,
) -> str:
    """
    Format a number in compact notation (1.2K, 3.5M, etc.).

    Args:
        value: Number to format
        locale: Locale for formatting (affects separators)
        max_fraction_digits: Max decimal places in compact form

    Returns:
        Compact formatted string
    """
    value_float = float(value)
    abs_value = abs(value_float)

    if abs_value >= 1_000_000_000:
        formatted = value_float / 1_000_000_000
        suffix = "B"
    elif abs_value >= 1_000_000:
        formatted = value_float / 1_000_000
        suffix = "M"
    elif abs_value >= 1_000:
        formatted = value_float / 1_000
        suffix = "K"
    else:
        return format_number(value, decimal_places=0, thousands_separator=",")

    # Round to max_fraction_digits
    formatted = round(formatted, max_fraction_digits)

    # Format with locale-appropriate separators
    if locale in ("sw", "lug", "amh", "ha", "yo", "zu", "xh"):
        # African locales typically use space for thousands
        return f"{formatted:g}{suffix}"
    else:
        return f"{formatted:g}{suffix}"


# ──────────────────────────────────────────────────────────────────────────────
# Phone Number Formatting
# ──────────────────────────────────────────────────────────────────────────────

# Country calling codes for African countries
AFRICAN_COUNTRY_CODES = {
    "NG": "+234", "KE": "+254", "ZA": "+27", "GH": "+233", "EG": "+20",
    "MA": "+212", "TN": "+216", "DZ": "+213", "ET": "+251", "UG": "+256",
    "TZ": "+255", "RW": "+250", "ZM": "+260", "MW": "+265", "BW": "+267",
    "NA": "+264", "CD": "+243", "AO": "+244", "ST": "+239", "MU": "+230",
    "SC": "+248", "KM": "+269", "SN": "+221", "CI": "+225", "ML": "+223",
    "BF": "+226", "GN": "+224", "SL": "+232", "LR": "+231", "CM": "+237",
    "TD": "+235", "CF": "+236", "CG": "+242", "GQ": "+240", "GA": "+241",
    "MZ": "+258", "LS": "+266", "SZ": "+268", "ZW": "+263", "SO": "+252",
    "DJ": "+253", "ER": "+291", "SS": "+211", "MR": "+222", "GM": "+220",
    "GW": "+245", "CV": "+238", "ST": "+239",
}

# Mobile number patterns by country (regex for validation)
MOBILE_PATTERNS = {
    "KE": r"^(?:\+254|0)(?:7|1)\d{8}$",  # Safaricom, Airtel, Telkom
    "NG": r"^(?:\+234|0)(?:7|8|9)\d{9}$",  # MTN, Airtel, Glo, 9mobile
    "ZA": r"^(?:\+27|0)(?:6|7|8)\d{8}$",  # Vodacom, MTN, Cell C, Telkom
    "GH": r"^(?:\+233|0)(?:2|5)\d{9}$",  # MTN, Vodafone, AirtelTigo
    "UG": r"^(?:\+256|0)(?:7|3)\d{8}$",  # MTN, Airtel
    "TZ": r"^(?:\+255|0)(?:6|7)\d{8}$",  # Vodacom, Tigo, Airtel, Halotel
    "RW": r"^(?:\+250|0)(?:7)\d{8}$",  # MTN, Airtel
    "ET": r"^(?:\+251|0)(?:9)\d{8}$",  # Ethio Telecom, Safaricom
    "SN": r"^(?:\+221|0)(?:7)\d{8}$",  # Orange, Free, Expresso
    "CI": r"^(?:\+225|0)(?:0|4|5|6|7)\d{8}$",  # Orange, MTN, Moov
    "CM": r"^(?:\+237|0)(?:6)\d{8}$",  # MTN, Orange
    "MA": r"^(?:\+212|0)(?:6|7)\d{8}$",  # Maroc Telecom, Orange, Inwi
    "TN": r"^(?:\+216|0)(?:2|5|9)\d{7}$",  # Tunisie Telecom, Orange, Ooredoo
    "DZ": r"^(?:\+213|0)(?:5|6|7)\d{8}$",  # Mobilis, Djezzy, Ooredoo
    "MZ": r"^(?:\+258|0)(?:8)\d{8}$",  # Vodacom, mCel, Movitel
    "ZM": r"^(?:\+260|0)(?:9|7)\d{8}$",  # MTN, Airtel, Zamtel
    "MW": r"^(?:\+265|0)(?:9|8)\d{8}$",  # Airtel, TNM
    "BW": r"^(?:\+267|0)(?:7)\d{7}$",  # Mascom, Orange, beMobile
    "NA": r"^(?:\+264|0)(?:81)\d{7}$",  # MTC, TN Mobile
    "ZW": r"^(?:\+263|0)(?:7)\d{8}$",  # Econet, NetOne, Telecel
}


def format_phone_number(
    number: str,
    country_code: str,
    *,
    format_type: str = "international",
    strict: bool = False,
) -> str:
    """
    Format an African phone number.

    Args:
        number: Phone number (with or without country code)
        country_code: ISO 3166-1 alpha-2 country code (e.g., "KE", "NG")
        format_type: "international" | "national" | "e164" | "rfc3966"
        strict: If True, raise on invalid; if False, return as-is

    Returns:
        Formatted phone number
    """
    country_code = country_code.upper()
    cc = AFRICAN_COUNTRY_CODES.get(country_code)

    if not cc:
        if strict:
            raise ValueError(f"Unknown African country code: {country_code}")
        return number

    # Normalize: remove all non-digits
    digits = re.sub(r"\D", "", number)

    # Remove leading zeros
    digits = digits.lstrip("0")

    # Remove country code if present
    cc_digits = cc.lstrip("+")
    if digits.startswith(cc_digits):
        digits = digits[len(cc_digits):]

    # Validate pattern if available
    pattern = MOBILE_PATTERNS.get(country_code)
    if pattern and strict:
        full_number = cc + digits
        if not re.match(pattern, full_number):
            raise ValueError(f"Invalid phone number for {country_code}: {number}")

    # Format based on type
    if format_type == "e164":
        return f"+{cc_digits}{digits}"
    elif format_type == "international":
        # +CC N XXXX XXXX (varies by country)
        if country_code in ("KE", "UG", "TZ", "RW", "ET", "SN", "CI", "CM", "ZM", "MW", "BW", "NA", "ZW", "MZ"):
            return f"+{cc_digits} {digits[:3]} {digits[3:6]} {digits[6:]}"
        elif country_code in ("NG", "GH"):
            return f"+{cc_digits} {digits[:4]} {digits[4:7]} {digits[7:]}"
        elif country_code == "ZA":
            return f"+{cc_digits} {digits[:2]} {digits[2:5]} {digits[5:]}"
        elif country_code in ("MA", "TN", "DZ"):
            return f"+{cc_digits} {digits[:2]} {digits[2:5]} {digits[5:7]} {digits[7:]}"
        else:
            return f"+{cc_digits} {digits}"
    elif format_type == "national":
        # 0XX XXX XXXX (varies by country)
        if country_code in ("KE", "UG", "TZ", "RW", "ET", "SN", "CI", "CM", "ZM", "MW", "BW", "NA", "ZW", "MZ"):
            return f"0{digits[:3]} {digits[3:6]} {digits[6:]}"
        elif country_code in ("NG", "GH"):
            return f"0{digits[:4]} {digits[4:7]} {digits[7:]}"
        elif country_code == "ZA":
            return f"0{digits[:2]} {digits[2:5]} {digits[5:]}"
        elif country_code in ("MA", "TN", "DZ"):
            return f"0{digits[:2]} {digits[2:5]} {digits[5:7]} {digits[7:]}"
        else:
            return f"0{digits}"
    elif format_type == "rfc3966":
        return f"tel:+{cc_digits}{digits}"
    else:
        return f"+{cc_digits}{digits}"


def validate_phone_number(number: str, country_code: str) -> bool:
    """Validate a phone number for an African country."""
    try:
        format_phone_number(number, country_code, strict=True)
        return True
    except ValueError:
        return False


# ──────────────────────────────────────────────────────────────────────────────
# Date/Time Formatting
# ──────────────────────────────────────────────────────────────────────────────

# African locale date formats
DATE_FORMATS = {
    "sw": "%d/%m/%Y",      # Swahili: DD/MM/YYYY
    "sw-KE": "%d/%m/%Y",
    "sw-TZ": "%d/%m/%Y",
    "lug": "%d/%m/%Y",     # Luganda
    "amh": "%Y/%m/%d",     # Amharic (Ethiopian calendar differs, but Gregorian format)
    "ha": "%d/%m/%Y",      # Hausa
    "yo": "%d/%m/%Y",      # Yoruba
    "zu": "%Y/%m/%d",      # Zulu
    "xh": "%Y/%m/%d",      # Xhosa
    "en-KE": "%d/%m/%Y",   # English (Kenya)
    "en-NG": "%d/%m/%Y",   # English (Nigeria)
    "en-ZA": "%Y/%m/%d",   # English (South Africa)
    "en-GH": "%d/%m/%Y",   # English (Ghana)
    "fr-SN": "%d/%m/%Y",   # French (Senegal)
    "fr-CI": "%d/%m/%Y",   # French (Ivory Coast)
    "fr-CM": "%d/%m/%Y",   # French (Cameroon)
    "ar-MA": "%d/%m/%Y",   # Arabic (Morocco)
    "ar-TN": "%d/%m/%Y",   # Arabic (Tunisia)
    "ar-DZ": "%d/%m/%Y",   # Arabic (Algeria)
    "ar-EG": "%d/%m/%Y",   # Arabic (Egypt)
    "pt-MZ": "%d/%m/%Y",   # Portuguese (Mozambique)
    "pt-AO": "%d/%m/%Y",   # Portuguese (Angola)
}


def format_date(
    dt: date | datetime,
    locale: str = "en",
    *,
    format_type: str = "short",
) -> str:
    """
    Format a date for an African locale.

    Args:
        dt: Date or datetime to format
        locale: BCP 47 locale code (e.g., "sw-KE", "en-NG", "fr-SN")
        format_type: "short" | "medium" | "long" | "full"

    Returns:
        Formatted date string
    """
    locale_lower = locale.lower()

    # Get format string
    fmt = DATE_FORMATS.get(locale_lower)
    if not fmt:
        # Try language only
        lang_code = locale_lower.split("-")[0]
        fmt = DATE_FORMATS.get(lang_code, "%Y-%m-%d")

    if format_type == "short":
        pass  # Use default
    elif format_type == "medium":
        fmt = fmt.replace("%d", "%d %b").replace("%m", "%b")
    elif format_type == "long":
        fmt = fmt.replace("%d", "%d %B").replace("%m", "%B")
    elif format_type == "full":
        fmt = "%A, " + fmt.replace("%d", "%d %B").replace("%m", "%B")

    if isinstance(dt, datetime):
        dt = dt.date()

    return dt.strftime(fmt)


def format_datetime(
    dt: datetime,
    locale: str = "en",
    *,
    format_type: str = "short",
    use_24h: bool = True,
) -> str:
    """
    Format a datetime for an African locale.

    Args:
        dt: Datetime to format
        locale: BCP 47 locale code
        format_type: "short" | "medium" | "long" | "full"
        use_24h: Use 24-hour format (default True for most African countries)

    Returns:
        Formatted datetime string
    """
    date_str = format_date(dt, locale, format_type=format_type)

    if use_24h:
        time_str = dt.strftime("%H:%M")
    else:
        time_str = dt.strftime("%I:%M %p")

    return f"{date_str} {time_str}"


# ──────────────────────────────────────────────────────────────────────────────
# Address Formatting
# ──────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class AfricanAddress:
    """Structured African address."""
    street: str = ""
    area: str = ""           # Suburb, estate, ward, etc.
    city: str = ""
    state_province: str = "" # State, province, county, region
    postal_code: str = ""
    country: str = ""        # ISO 3166-1 alpha-2
    landmark: str = ""       # Nearby landmark (common in Africa)


def format_address(address: AfricanAddress, *, locale: str = "en", multi_line: bool = True) -> str:
    """
    Format an African address.

    Args:
        address: AfricanAddress object
        locale: BCP 47 locale code
        multi_line: Return as multi-line string

    Returns:
        Formatted address
    """
    lines = []

    if address.street:
        lines.append(address.street)

    if address.landmark:
        lines.append(f"Near {address.landmark}")

    if address.area:
        lines.append(address.area)

    city_line = []
    if address.city:
        city_line.append(address.city)
    if address.state_province:
        city_line.append(address.state_province)
    if address.postal_code:
        city_line.append(address.postal_code)
    if city_line:
        lines.append(", ".join(city_line))

    if address.country:
        lines.append(address.country.upper())

    if multi_line:
        return "\n".join(lines)
    else:
        return ", ".join(lines)


# ──────────────────────────────────────────────────────────────────────────────
# Currency Formatting (re-export with locale awareness)
# ──────────────────────────────────────────────────────────────────────────────

def format_currency(
    amount: Decimal | float | int,
    currency_code: str,
    locale: str = "en",
    *,
    include_symbol: bool = True,
    include_code: bool = False,
) -> str:
    """
    Format currency amount with locale awareness.

    Args:
        amount: Amount to format
        currency_code: ISO 4217 currency code
        locale: BCP 47 locale code (affects separators)
        include_symbol: Include currency symbol
        include_code: Include ISO code

    Returns:
        Formatted currency string
    """
    # Most African locales use the same separators as the currency definition
    # but some European-influenced locales differ
    currency = get_currency(currency_code)
    if not currency:
        raise ValueError(f"Unknown currency: {currency_code}")

    return _fmt_amount(
        amount,
        currency_code,
        include_symbol=include_symbol,
        include_code=include_code,
    )


__all__ = [
    "format_number",
    "format_compact_number",
    "format_phone_number",
    "validate_phone_number",
    "AFRICAN_COUNTRY_CODES",
    "MOBILE_PATTERNS",
    "format_date",
    "format_datetime",
    "DATE_FORMATS",
    "AfricanAddress",
    "format_address",
    "format_currency",
]