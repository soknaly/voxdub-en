"""UI language helper: English by default, Vietnamese as the source keys."""
from __future__ import annotations

from autodub_gui.i18n import language, set_language, t


def test_default_language_is_english() -> None:
    set_language("en")
    assert language() == "en"
    assert t("Trang chủ") == "Home"
    assert t("Cài đặt") == "Settings"


def test_vietnamese_passthrough() -> None:
    set_language("vi")
    try:
        assert t("Trang chủ") == "Trang chủ"
        assert t("Cài đặt") == "Cài đặt"
    finally:
        set_language("en")


def test_unknown_code_falls_back_to_english() -> None:
    set_language("fr")
    try:
        assert language() == "en"
        assert t("Trang chủ") == "Home"
    finally:
        set_language("en")


def test_format_kwargs() -> None:
    set_language("en")
    assert t("Chào {name}!", name="Alex") == "Hi Alex!"
