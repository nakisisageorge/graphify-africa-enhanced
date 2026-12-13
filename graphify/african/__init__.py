"""
African domain extensions for Graphify.

This package provides African-specific utilities for code knowledge graphs:
- 23 African currencies with CFA franc euro-peg
- 7 African languages with RTL support
- 18+ mobile money providers across 30+ countries
- Formatting utilities (numbers, dates, phones, addresses)
"""

from __future__ import annotations

from graphify.african.currencies import (
    AfricanCurrency,
    AFRICAN_CURRENCIES,
    CFA_FRANC_EUR_RATE,
    get_currency,
    list_currencies,
    format_amount,
    convert_cfa_to_eur,
    convert_eur_to_cfa,
    is_cfa_franc,
    get_cfa_countries,
)

from graphify.african.languages import (
    AfricanLanguage,
    AFRICAN_LANGUAGES,
    HAUSA_AJAMI,
    LOCALE_MAP,
    get_language,
    list_languages,
    get_rtl_languages,
    get_languages_by_region,
    get_languages_by_country,
    get_locale,
)

from graphify.african.mobile_money import (
    MobileMoneyProvider,
    MOBILE_MONEY_PROVIDERS,
    get_provider,
    list_providers,
    get_providers_by_country,
    get_providers_by_currency,
    get_providers_by_category,
    get_providers_with_sandbox,
    get_providers_with_webhooks,
    get_providers_by_sdk_language,
    get_providers_by_ussd,
)

from graphify.african.formatting import (
    format_number,
    format_compact_number,
    format_phone_number,
    validate_phone_number,
    AFRICAN_COUNTRY_CODES,
    MOBILE_PATTERNS,
    format_date,
    format_datetime,
    DATE_FORMATS,
    AfricanAddress,
    format_address,
    format_currency,
)

__all__ = [
    # Currencies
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
    # Languages
    "AfricanLanguage",
    "AFRICAN_LANGUAGES",
    "HAUSA_AJAMI",
    "LOCALE_MAP",
    "get_language",
    "list_languages",
    "get_rtl_languages",
    "get_languages_by_region",
    "get_languages_by_country",
    "get_locale",
    # Mobile Money
    "MobileMoneyProvider",
    "MOBILE_MONEY_PROVIDERS",
    "get_provider",
    "list_providers",
    "get_providers_by_country",
    "get_providers_by_currency",
    "get_providers_by_category",
    "get_providers_with_sandbox",
    "get_providers_with_webhooks",
    "get_providers_by_sdk_language",
    "get_providers_by_ussd",
    # Formatting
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

__version__ = "0.1.0"