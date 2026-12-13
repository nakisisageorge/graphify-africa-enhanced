"""
African languages module for Graphify.

Provides 7 major African languages with RTL support and locale information.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class AfricanLanguage:
    """African language with locale and RTL information."""
    code: str                    # ISO 639-1/2/3 code (e.g., "sw", "lug", "amh")
    name: str                    # English name (e.g., "Swahili")
    native_name: str             # Native name (e.g., "Kiswahili")
    rtl: bool = False            # Right-to-left script
    countries: tuple[str, ...] = ()  # Countries where spoken
    speakers_millions: float = 0.0   # Approximate speakers in millions
    regions: tuple[str, ...] = ()    # African regions (East, West, North, Central, Southern)


# ──────────────────────────────────────────────────────────────────────────────
# 7 Major African Languages
# ──────────────────────────────────────────────────────────────────────────────

AFRICAN_LANGUAGES: dict[str, AfricanLanguage] = {
    "sw": AfricanLanguage(
        code="sw",
        name="Swahili",
        native_name="Kiswahili",
        rtl=False,
        countries=("Tanzania", "Kenya", "Uganda", "Rwanda", "Burundi",
                   "Democratic Republic of Congo", "Mozambique", "Somalia",
                   "Comoros", "Mayotte"),
        speakers_millions=200.0,
        regions=("East Africa", "Central Africa"),
    ),
    "lug": AfricanLanguage(
        code="lug",
        name="Luganda",
        native_name="Oluganda",
        rtl=False,
        countries=("Uganda",),
        speakers_millions=20.0,
        regions=("East Africa",),
    ),
    "amh": AfricanLanguage(
        code="amh",
        name="Amharic",
        native_name="አማርኛ",
        rtl=False,  # Amharic uses Ge'ez script (left-to-right)
        countries=("Ethiopia",),
        speakers_millions=57.0,
        regions=("East Africa",),
    ),
    "ha": AfricanLanguage(
        code="ha",
        name="Hausa",
        native_name="Hausa",
        rtl=False,  # Hausa uses Latin (boko) and Arabic (ajami) scripts
        countries=("Nigeria", "Niger", "Ghana", "Cameroon", "Benin", "Togo",
                   "Chad", "Sudan", "Ivory Coast"),
        speakers_millions=80.0,
        regions=("West Africa", "Central Africa"),
    ),
    "yo": AfricanLanguage(
        code="yo",
        name="Yoruba",
        native_name="Èdè Yorùbá",
        rtl=False,
        countries=("Nigeria", "Benin", "Togo"),
        speakers_millions=45.0,
        regions=("West Africa",),
    ),
    "zu": AfricanLanguage(
        code="zu",
        name="Zulu",
        native_name="isiZulu",
        rtl=False,
        countries=("South Africa", "Lesotho", "Eswatini", "Malawi",
                   "Mozambique", "Botswana"),
        speakers_millions=28.0,
        regions=("Southern Africa",),
    ),
    "xh": AfricanLanguage(
        code="xh",
        name="Xhosa",
        native_name="isiXhosa",
        rtl=False,
        countries=("South Africa", "Lesotho", "Botswana"),
        speakers_millions=19.0,
        regions=("Southern Africa",),
    ),
}

# Hausa Ajami (Arabic script variant) - treated as a script variant
HAUSA_AJAMI = AfricanLanguage(
    code="ha-Arab",
    name="Hausa (Ajami)",
    native_name="هَوُسَا",
    rtl=True,  # Arabic script is RTL
    countries=("Nigeria", "Niger", "Ghana"),
    speakers_millions=25.0,  # Subset of Hausa speakers using Ajami
    regions=("West Africa",),
)


def get_language(code: str) -> Optional[AfricanLanguage]:
    """Get language by code (case-insensitive)."""
    code_lower = code.lower()
    if code_lower in AFRICAN_LANGUAGES:
        return AFRICAN_LANGUAGES[code_lower]
    if code_lower == "ha-arab" or code_lower == "hausa-ajami":
        return HAUSA_AJAMI
    return None


def list_languages(include_ajami: bool = True) -> list[AfricanLanguage]:
    """Return all African languages sorted by code."""
    languages = list(AFRICAN_LANGUAGES.values())
    if include_ajami:
        languages.append(HAUSA_AJAMI)
    return sorted(languages, key=lambda l: l.code)


def get_rtl_languages() -> list[AfricanLanguage]:
    """Return only RTL languages."""
    return [lang for lang in list_languages() if lang.rtl]


def get_languages_by_region(region: str) -> list[AfricanLanguage]:
    """Get languages spoken in a specific African region."""
    region_lower = region.lower().replace(" ", "_")
    return [
        lang for lang in list_languages()
        if any(r.lower().replace(" ", "_") == region_lower for r in lang.regions)
    ]


def get_languages_by_country(country: str) -> list[AfricanLanguage]:
    """Get languages spoken in a specific country."""
    country_lower = country.lower()
    return [
        lang for lang in list_languages()
        if any(c.lower() == country_lower for c in lang.countries)
    ]


# Locale codes for common use (BCP 47 format)
LOCALE_MAP = {
    "sw": "sw-KE",      # Swahili (Kenya)
    "sw-TZ": "sw-TZ",   # Swahili (Tanzania)
    "lug": "lug-UG",    # Luganda (Uganda)
    "amh": "am-ET",     # Amharic (Ethiopia)
    "ha": "ha-NG",      # Hausa (Nigeria) - Latin script
    "ha-Arab": "ha-Arab-NG",  # Hausa (Nigeria) - Arabic script
    "yo": "yo-NG",      # Yoruba (Nigeria)
    "zu": "zu-ZA",      # Zulu (South Africa)
    "xh": "xh-ZA",      # Xhosa (South Africa)
}


def get_locale(code: str, country: Optional[str] = None) -> str:
    """Get BCP 47 locale code for language."""
    key = code.lower()
    if key in LOCALE_MAP:
        return LOCALE_MAP[key]
    # Fallback: construct from language + country
    lang = get_language(code)
    if lang and country:
        return f"{lang.code}-{country.upper()}"
    if lang:
        # Default to first country
        default_country = lang.countries[0][:2].upper() if lang.countries else "XX"
        return f"{lang.code}-{default_country}"
    return code


__all__ = [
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
]