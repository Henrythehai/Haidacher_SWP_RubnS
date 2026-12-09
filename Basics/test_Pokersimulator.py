from unittest.mock import patch

from Pokersimulator import berechne_anteil, main, waehle_wort

def test_anteil() -> None:
    assert berechne_anteil(1, 4) == 0.25
    assert berechne_anteil(0, 4) == 0.0

def test_wortform() -> None:
    formen = ("Hände", "Hand")
    assert waehle_wort(True, formen) == "Hand"
    assert waehle_wort(False, formen) == "Hände"

def test_royal_flush() -> None:
    # Die Kartennummern 8 bis 12 sind Herz 10 bis Herz Ass.
    with patch("builtins.input", return_value="1"), \
         patch("random.sample", return_value=[8, 9, 10, 11, 12]), \
         patch("builtins.print") as ausgabe:
        main()

    ausgabe.assert_any_call("Royal Flush")
    ausgabe.assert_any_call("Royal Flush: 1 (100.00 %)")
