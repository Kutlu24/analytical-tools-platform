from lackmus.extraction.fields import EXTRACTION_INSTRUCTIONS


def test_receivables_prompt_has_multilingual_labels():
    assert "Forderungen aus Lieferungen und Leistungen" in EXTRACTION_INSTRUCTIONS
    assert "ticari alacaklar" in EXTRACTION_INSTRUCTIONS
    assert '"alacaklar"' in EXTRACTION_INSTRUCTIONS
