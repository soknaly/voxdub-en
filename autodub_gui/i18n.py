"""UI language: English by default, Vietnamese optional.

Vietnamese source strings are the lookup keys. ``t()`` returns English when
the active language is ``en``, and the original text when it is ``vi``.
Switching language is applied on the next launch (widgets are built once).
"""
from __future__ import annotations

import json
import os
from pathlib import Path

SUPPORTED = ("en", "vi")
DEFAULT = "en"

_lang = DEFAULT
_catalog: dict[str, str] = {}
_loaded = False

_CATALOG_PATH = Path(__file__).with_name("i18n_en.json")


def language() -> str:
    """Active UI language code: ``en`` or ``vi``."""
    return _lang


def set_language(code: str) -> None:
    """Set the UI language for this process. Unknown codes fall back to English."""
    global _lang
    code = (code or DEFAULT).strip().lower()
    _lang = code if code in SUPPORTED else DEFAULT


def t(text: str, **kwargs) -> str:
    """Translate a Vietnamese UI string (or return it unchanged in Vietnamese).

    Extra ``kwargs`` are applied with ``str.format`` after translation, so
    callers can write ``t("Chào {name}!", name=name)``.
    """
    if not text:
        return text
    _ensure_catalog()
    out = text if _lang == "vi" else _catalog.get(text, text)
    if kwargs:
        try:
            return out.format(**kwargs)
        except (KeyError, IndexError, ValueError):
            return out
    return out


def _ensure_catalog() -> None:
    global _catalog, _loaded
    if _loaded:
        return
    _loaded = True
    if _CATALOG_PATH.is_file():
        try:
            _catalog = json.loads(_CATALOG_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            _catalog = {}


def load_language() -> str:
    """Load the English catalog and the saved ``UI_LANGUAGE`` (default English)."""
    _ensure_catalog()
    code = os.environ.get("UI_LANGUAGE", "").strip().lower()
    if not code:
        try:
            from autodub_gui.env_store import read_env
            code = (read_env().get("UI_LANGUAGE") or "").strip().lower()
        except Exception:  # noqa: BLE001 — missing .env must not block startup
            code = ""
    set_language(code or DEFAULT)
    return _lang
