from Pokersimulator import berechne_anteil, waehle_wort

def test_anteil() -> None:
    assert berechne_anteil(1, 4) == 0.25
    assert berechne_anteil(0, 4) == 0.0

def test_wortform() -> None:
    formen = ("Hände", "Hand")
    assert waehle_wort(True, formen) == "Hand"
    assert waehle_wort(False, formen) == "Hände"

def test_anteil_alle_treffer() -> None:
    assert berechne_anteil(5, 5) == 1.0
