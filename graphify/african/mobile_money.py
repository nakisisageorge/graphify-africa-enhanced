"""
African mobile money providers module for Graphify.

Provides metadata for 18+ major mobile money providers across 30+ African countries.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class MobileMoneyProvider:
    """Mobile money provider with technical and geographic metadata."""
    id: str                    # Unique identifier (lowercase, no spaces)
    name: str                  # Display name
    short_name: str            # Short name for display
    country: str               # Primary country
    countries: tuple[str, ...] # All countries where operational
    ussd_code: str             # Primary USSD code (e.g., "*150#")
    api_base_url: Optional[str] = None  # Developer API base URL
    sdk_languages: tuple[str, ...] = ()  # Official SDK languages
    webhook_support: bool = False        # Supports webhooks
    currency: str = ""       # Primary currency code
    regulatory_body: str = "" # Regulatory authority
    api_docs_url: Optional[str] = None  # API documentation URL
    sandbox_available: bool = False     # Has sandbox environment
    categories: tuple[str, ...] = ()    # Categories (p2p, merchant, bills, savings, credit, international)


# ──────────────────────────────────────────────────────────────────────────────
# 18+ Major African Mobile Money Providers
# ──────────────────────────────────────────────────────────────────────────────

MOBILE_MONEY_PROVIDERS: dict[str, MobileMoneyProvider] = {
    # ─── Kenya ───
    "mpesa": MobileMoneyProvider(
        id="mpesa",
        name="M-Pesa",
        short_name="M-Pesa",
        country="Kenya",
        countries=("Kenya", "Tanzania", "Mozambique", "DRC", "Lesotho", "Ghana", "Egypt", "Ethiopia"),
        ussd_code="*334#",
        api_base_url="https://api.safaricom.co.ke",
        sdk_languages=("Python", "Node.js", "Java", "PHP", "Go", "C#"),
        webhook_support=True,
        currency="KES",
        regulatory_body="Central Bank of Kenya (CBK)",
        api_docs_url="https://developer.safaricom.co.ke/docs",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings", "credit", "international"),
    ),
    "airtel_money_ke": MobileMoneyProvider(
        id="airtel_money_ke",
        name="Airtel Money Kenya",
        short_name="Airtel Money",
        country="Kenya",
        countries=("Kenya",),
        ussd_code="*334#",
        api_base_url="https://openapi.airtel.africa",
        sdk_languages=("Python", "Node.js", "PHP"),
        webhook_support=True,
        currency="KES",
        regulatory_body="Central Bank of Kenya (CBK)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),

    # ─── Tanzania ───
    "mpesa_tz": MobileMoneyProvider(
        id="mpesa_tz",
        name="M-Pesa Tanzania",
        short_name="M-Pesa TZ",
        country="Tanzania",
        countries=("Tanzania",),
        ussd_code="*150*00#",
        api_base_url="https://api.vodacom.co.tz",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="TZS",
        regulatory_body="Bank of Tanzania (BoT)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "tigo_pesa": MobileMoneyProvider(
        id="tigo_pesa",
        name="Tigo Pesa",
        short_name="Tigo Pesa",
        country="Tanzania",
        countries=("Tanzania", "Rwanda", "Ghana"),
        ussd_code="*150*01#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="TZS",
        regulatory_body="Bank of Tanzania (BoT)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "airtel_money_tz": MobileMoneyProvider(
        id="airtel_money_tz",
        name="Airtel Money Tanzania",
        short_name="Airtel Money TZ",
        country="Tanzania",
        countries=("Tanzania",),
        ussd_code="*150*60#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="TZS",
        regulatory_body="Bank of Tanzania (BoT)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "halopesa": MobileMoneyProvider(
        id="halopesa",
        name="HaloPesa",
        short_name="HaloPesa",
        country="Tanzania",
        countries=("Tanzania",),
        ussd_code="*150*88#",
        sdk_languages=("Python",),
        webhook_support=False,
        currency="TZS",
        regulatory_body="Bank of Tanzania (BoT)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Uganda ───
    "mtn_momo_ug": MobileMoneyProvider(
        id="mtn_momo_ug",
        name="MTN Mobile Money Uganda",
        short_name="MTN MoMo UG",
        country="Uganda",
        countries=("Uganda",),
        ussd_code="*165#",
        api_base_url="https://api.mtn.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP", "Go"),
        webhook_support=True,
        currency="UGX",
        regulatory_body="Bank of Uganda (BoU)",
        api_docs_url="https://developer.mtn.com",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings", "credit"),
    ),
    "airtel_money_ug": MobileMoneyProvider(
        id="airtel_money_ug",
        name="Airtel Money Uganda",
        short_name="Airtel Money UG",
        country="Uganda",
        countries=("Uganda",),
        ussd_code="*185#",
        api_base_url="https://openapi.airtel.africa",
        sdk_languages=("Python", "Node.js", "PHP"),
        webhook_support=True,
        currency="UGX",
        regulatory_body="Bank of Uganda (BoU)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),

    # ─── Ghana ───
    "mtn_momo_gh": MobileMoneyProvider(
        id="mtn_momo_gh",
        name="MTN Mobile Money Ghana",
        short_name="MTN MoMo GH",
        country="Ghana",
        countries=("Ghana",),
        ussd_code="*170#",
        api_base_url="https://api.mtn.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP", "Go"),
        webhook_support=True,
        currency="GHS",
        regulatory_body="Bank of Ghana (BoG)",
        api_docs_url="https://developer.mtn.com",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings", "credit"),
    ),
    "vodafone_cash": MobileMoneyProvider(
        id="vodafone_cash",
        name="Vodafone Cash",
        short_name="Vodafone Cash",
        country="Ghana",
        countries=("Ghana",),
        ussd_code="*110#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="GHS",
        regulatory_body="Bank of Ghana (BoG)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "airteltigo_money": MobileMoneyProvider(
        id="airteltigo_money",
        name="AirtelTigo Money",
        short_name="AirtelTigo",
        country="Ghana",
        countries=("Ghana",),
        ussd_code="*888#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="GHS",
        regulatory_body="Bank of Ghana (BoG)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Nigeria ───
    "paga": MobileMoneyProvider(
        id="paga",
        name="Paga",
        short_name="Paga",
        country="Nigeria",
        countries=("Nigeria",),
        ussd_code="*242#",
        api_base_url="https://api.paga.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP", "Go"),
        webhook_support=True,
        currency="NGN",
        regulatory_body="Central Bank of Nigeria (CBN)",
        api_docs_url="https://developers.paga.com",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings", "credit"),
    ),
    "opay": MobileMoneyProvider(
        id="opay",
        name="OPay",
        short_name="OPay",
        country="Nigeria",
        countries=("Nigeria", "Egypt", "Pakistan"),
        ussd_code="*955#",
        api_base_url="https://api.opayweb.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="NGN",
        regulatory_body="Central Bank of Nigeria (CBN)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings", "credit"),
    ),
    "flutterwave_mobile": MobileMoneyProvider(
        id="flutterwave_mobile",
        name="Flutterwave Mobile Money",
        short_name="Flutterwave",
        country="Nigeria",
        countries=("Nigeria", "Ghana", "Kenya", "Uganda", "Tanzania", "South Africa",
                   "Rwanda", "Zambia", "Cameroon", "Ivory Coast", "Senegal"),
        ussd_code="",  # Primarily API-based
        api_base_url="https://api.flutterwave.com",
        sdk_languages=("Python", "Node.js", "PHP", "Go", "Java", "C#", "Ruby"),
        webhook_support=True,
        currency="NGN",
        regulatory_body="Central Bank of Nigeria (CBN)",
        api_docs_url="https://developer.flutterwave.com",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "international"),
    ),
    "chipper_cash": MobileMoneyProvider(
        id="chipper_cash",
        name="Chipper Cash",
        short_name="Chipper",
        country="Nigeria",
        countries=("Nigeria", "Ghana", "Kenya", "Uganda", "Tanzania", "Rwanda",
                   "South Africa", "USA", "UK"),
        ussd_code="",
        api_base_url="https://api.chippercash.com",
        sdk_languages=("Python", "Node.js", "Go"),
        webhook_support=True,
        currency="NGN",
        regulatory_body="Central Bank of Nigeria (CBN)",
        sandbox_available=True,
        categories=("p2p", "international", "merchant"),
    ),
    "worldremit": MobileMoneyProvider(
        id="worldremit",
        name="WorldRemit",
        short_name="WorldRemit",
        country="Nigeria",
        countries=("Nigeria", "Ghana", "Kenya", "Uganda", "Tanzania", "Rwanda",
                   "Zambia", "Malawi", "Somalia", "Zimbabwe", "50+ countries"),
        ussd_code="",
        api_base_url="https://api.worldremit.com",
        sdk_languages=("Python", "Node.js", "PHP"),
        webhook_support=True,
        currency="NGN",
        regulatory_body="Central Bank of Nigeria (CBN)",
        sandbox_available=True,
        categories=("international", "p2p"),
    ),

    # ─── Francophone West Africa (CFA Zone) ───
    "orange_money_ci": MobileMoneyProvider(
        id="orange_money_ci",
        name="Orange Money Ivory Coast",
        short_name="Orange Money CI",
        country="Ivory Coast",
        countries=("Ivory Coast", "Senegal", "Mali", "Burkina Faso", "Guinea",
                   "Sierra Leone", "Liberia", "Morocco", "Tunisia", "Jordan"),
        ussd_code="#150#",
        api_base_url="https://api.orange.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="XOF",
        regulatory_body="BCEAO (Banque Centrale des États de l'Afrique de l'Ouest)",
        api_docs_url="https://developer.orange.com",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings", "credit"),
    ),
    "orange_money_sn": MobileMoneyProvider(
        id="orange_money_sn",
        name="Orange Money Senegal",
        short_name="Orange Money SN",
        country="Senegal",
        countries=("Senegal",),
        ussd_code="#150#",
        api_base_url="https://api.orange.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="XOF",
        regulatory_body="BCEAO",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "wave": MobileMoneyProvider(
        id="wave",
        name="Wave",
        short_name="Wave",
        country="Senegal",
        countries=("Senegal", "Ivory Coast"),
        ussd_code="",
        api_base_url="https://api.wave.com",
        sdk_languages=("Python", "Node.js", "Go"),
        webhook_support=True,
        currency="XOF",
        regulatory_body="BCEAO",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "ecocash": MobileMoneyProvider(
        id="ecocash",
        name="EcoCash",
        short_name="EcoCash",
        country="Zimbabwe",
        countries=("Zimbabwe",),
        ussd_code="*151#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="ZWL",  # Zimbabwe Gold (ZiG) as of 2024
        regulatory_body="Reserve Bank of Zimbabwe (RBZ)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills", "savings"),
    ),

    # ─── Francophone Central Africa (CFA Zone) ───
    "mtn_momo_cm": MobileMoneyProvider(
        id="mtn_momo_cm",
        name="MTN Mobile Money Cameroon",
        short_name="MTN MoMo CM",
        country="Cameroon",
        countries=("Cameroon",),
        ussd_code="*157#",
        api_base_url="https://api.mtn.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="XAF",
        regulatory_body="BEAC (Banque des États de l'Afrique Centrale)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "orange_money_cm": MobileMoneyProvider(
        id="orange_money_cm",
        name="Orange Money Cameroon",
        short_name="Orange Money CM",
        country="Cameroon",
        countries=("Cameroon",),
        ussd_code="#150#",
        api_base_url="https://api.orange.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="XAF",
        regulatory_body="BEAC",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Southern Africa ───
    "mtn_momo_za": MobileMoneyProvider(
        id="mtn_momo_za",
        name="MTN Mobile Money South Africa",
        short_name="MTN MoMo ZA",
        country="South Africa",
        countries=("South Africa",),
        ussd_code="*120*321#",
        api_base_url="https://api.mtn.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="ZAR",
        regulatory_body="South African Reserve Bank (SARB)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "vodacom_mpesa": MobileMoneyProvider(
        id="vodacom_mpesa",
        name="Vodacom M-Pesa",
        short_name="Vodacom M-Pesa",
        country="South Africa",
        countries=("South Africa", "Tanzania", "DRC", "Mozambique", "Lesotho"),
        ussd_code="*120*001#",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="ZAR",
        regulatory_body="South African Reserve Bank (SARB)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills", "savings"),
    ),

    # ─── East Africa (Additional) ───
    "mpesa_rw": MobileMoneyProvider(
        id="mpesa_rw",
        name="M-Pesa Rwanda",
        short_name="M-Pesa RW",
        country="Rwanda",
        countries=("Rwanda",),
        ussd_code="*182#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="RWF",
        regulatory_body="National Bank of Rwanda (BNR)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "airtel_money_rw": MobileMoneyProvider(
        id="airtel_money_rw",
        name="Airtel Money Rwanda",
        short_name="Airtel Money RW",
        country="Rwanda",
        countries=("Rwanda",),
        ussd_code="*130#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="RWF",
        regulatory_body="National Bank of Rwanda (BNR)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "mtn_momo_rw": MobileMoneyProvider(
        id="mtn_momo_rw",
        name="MTN Mobile Money Rwanda",
        short_name="MTN MoMo RW",
        country="Rwanda",
        countries=("Rwanda",),
        ussd_code="*182*8#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="RWF",
        regulatory_body="National Bank of Rwanda (BNR)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Ethiopia ───
    "telebirr": MobileMoneyProvider(
        id="telebirr",
        name="TeleBirr",
        short_name="TeleBirr",
        country="Ethiopia",
        countries=("Ethiopia",),
        ussd_code="*127#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="ETB",
        regulatory_body="National Bank of Ethiopia (NBE)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills", "savings"),
    ),
    "cbe_birr": MobileMoneyProvider(
        id="cbe_birr",
        name="CBE Birr",
        short_name="CBE Birr",
        country="Ethiopia",
        countries=("Ethiopia",),
        ussd_code="*888#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="ETB",
        regulatory_body="National Bank of Ethiopia (NBE)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills", "savings"),
    ),

    # ─── DRC ───
    "mpesa_cd": MobileMoneyProvider(
        id="mpesa_cd",
        name="M-Pesa DRC",
        short_name="M-Pesa CD",
        country="Democratic Republic of Congo",
        countries=("Democratic Republic of Congo",),
        ussd_code="*150#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="CDF",
        regulatory_body="Banque Centrale du Congo (BCC)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills"),
    ),
    "airtel_money_cd": MobileMoneyProvider(
        id="airtel_money_cd",
        name="Airtel Money DRC",
        short_name="Airtel Money CD",
        country="Democratic Republic of Congo",
        countries=("Democratic Republic of Congo",),
        ussd_code="*131#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="CDF",
        regulatory_body="Banque Centrale du Congo (BCC)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Zambia ───
    "airtel_money_zm": MobileMoneyProvider(
        id="airtel_money_zm",
        name="Airtel Money Zambia",
        short_name="Airtel Money ZM",
        country="Zambia",
        countries=("Zambia",),
        ussd_code="*115#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="ZMW",
        regulatory_body="Bank of Zambia (BoZ)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "mtn_momo_zm": MobileMoneyProvider(
        id="mtn_momo_zm",
        name="MTN Mobile Money Zambia",
        short_name="MTN MoMo ZM",
        country="Zambia",
        countries=("Zambia",),
        ussd_code="*303#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="ZMW",
        regulatory_body="Bank of Zambia (BoZ)",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Malawi ───
    "mpawa": MobileMoneyProvider(
        id="mpawa",
        name="M-Pawa",
        short_name="M-Pawa",
        country="Malawi",
        countries=("Malawi",),
        ussd_code="*444#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=False,
        currency="MWK",
        regulatory_body="Reserve Bank of Malawi (RBM)",
        sandbox_available=False,
        categories=("p2p", "savings"),
    ),
    "tnm_mpamba": MobileMoneyProvider(
        id="tnm_mpamba",
        name="TNM Mpamba",
        short_name="Mpamba",
        country="Malawi",
        countries=("Malawi",),
        ussd_code="*444#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=False,
        currency="MWK",
        regulatory_body="Reserve Bank of Malawi (RBM)",
        sandbox_available=False,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Mozambique ───
    "m_pesa_mz": MobileMoneyProvider(
        id="m_pesa_mz",
        name="M-Pesa Mozambique",
        short_name="M-Pesa MZ",
        country="Mozambique",
        countries=("Mozambique",),
        ussd_code="*150#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="MZN",
        regulatory_body="Banco de Moçambique",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "mtn_momo_mz": MobileMoneyProvider(
        id="mtn_momo_mz",
        name="MTN Mobile Money Mozambique",
        short_name="MTN MoMo MZ",
        country="Mozambique",
        countries=("Mozambique",),
        ussd_code="*150#",
        sdk_languages=("Python", "Node.js"),
        webhook_support=True,
        currency="MZN",
        regulatory_body="Banco de Moçambique",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),

    # ─── Morocco ───
    "orange_money_ma": MobileMoneyProvider(
        id="orange_money_ma",
        name="Orange Money Morocco",
        short_name="Orange Money MA",
        country="Morocco",
        countries=("Morocco",),
        ussd_code="#150#",
        api_base_url="https://api.orange.com",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="MAD",
        regulatory_body="Bank Al-Maghrib",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
    "mtn_momo_ma": MobileMoneyProvider(
        id="mtn_momo_ma",
        name="MTN Mobile Money Morocco",
        short_name="MTN MoMo MA",
        country="Morocco",
        countries=("Morocco",),
        ussd_code="*150#",
        sdk_languages=("Python", "Node.js", "Java", "PHP"),
        webhook_support=True,
        currency="MAD",
        regulatory_body="Bank Al-Maghrib",
        sandbox_available=True,
        categories=("p2p", "merchant", "bills"),
    ),
}


def get_provider(provider_id: str) -> Optional[MobileMoneyProvider]:
    """Get provider by ID (case-insensitive)."""
    return MOBILE_MONEY_PROVIDERS.get(provider_id.lower())


def list_providers() -> list[MobileMoneyProvider]:
    """Return all providers sorted by country then name."""
    return sorted(MOBILE_MONEY_PROVIDERS.values(), key=lambda p: (p.country, p.name))


def get_providers_by_country(country: str) -> list[MobileMoneyProvider]:
    """Get all providers operating in a country."""
    country_lower = country.lower()
    return [
        p for p in MOBILE_MONEY_PROVIDERS.values()
        if any(c.lower() == country_lower for c in p.countries)
    ]


def get_providers_by_currency(currency: str) -> list[MobileMoneyProvider]:
    """Get all providers using a specific currency."""
    currency_upper = currency.upper()
    return [
        p for p in MOBILE_MONEY_PROVIDERS.values()
        if p.currency.upper() == currency_upper
    ]


def get_providers_by_category(category: str) -> list[MobileMoneyProvider]:
    """Get all providers supporting a specific category."""
    category_lower = category.lower()
    return [
        p for p in MOBILE_MONEY_PROVIDERS.values()
        if category_lower in (c.lower() for c in p.categories)
    ]


def get_providers_with_sandbox() -> list[MobileMoneyProvider]:
    """Get all providers with sandbox environments."""
    return [p for p in MOBILE_MONEY_PROVIDERS.values() if p.sandbox_available]


def get_providers_with_webhooks() -> list[MobileMoneyProvider]:
    """Get all providers supporting webhooks."""
    return [p for p in MOBILE_MONEY_PROVIDERS.values() if p.webhook_support]


def get_providers_by_sdk_language(language: str) -> list[MobileMoneyProvider]:
    """Get all providers with official SDK in a specific language."""
    language_lower = language.lower()
    return [
        p for p in MOBILE_MONEY_PROVIDERS.values()
        if any(l.lower() == language_lower for l in p.sdk_languages)
    ]


# Provider lookup by USSD code
_USSD_LOOKUP: dict[str, list[MobileMoneyProvider]] = {}
for _provider in MOBILE_MONEY_PROVIDERS.values():
    if _provider.ussd_code:
        _USSD_LOOKUP.setdefault(_provider.ussd_code, []).append(_provider)


def get_providers_by_ussd(ussd_code: str) -> list[MobileMoneyProvider]:
    """Get providers by USSD code."""
    return _USSD_LOOKUP.get(ussd_code, [])


__all__ = [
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
]