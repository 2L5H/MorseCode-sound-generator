import pytest

from morse_translator import MorseTranslator


def test_translate_single_word():
    translator = MorseTranslator()
    assert translator.translate("SOS") == "... --- ..."


def test_translate_multiple_words():
    translator = MorseTranslator()
    assert translator.translate("HI THERE") == ".... .. / - .... . .-. ."


def test_is_case_insensitive():
    translator = MorseTranslator()
    assert translator.translate("SOS") == translator.translate("sos")


def test_rejects_unsupported_symbols():
    translator = MorseTranslator()
    with pytest.raises(ValueError):
        translator.translate("hello<world")
