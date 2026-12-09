import random
from collections import Counter


# Neu: Anteil für die Statistik berechnen.
def berechne_anteil(treffer: int, gesamt: int) -> float:
    return treffer / gesamt


# Neu: False wählt das erste Wort im Tupel, True das zweite.
def waehle_wort(einzahl: bool, wortformen: tuple[str, str]) -> str:
    return wortformen[einzahl]


def main() -> None:
    farben = ["Herz", "Karo", "Pik", "Kreuz"]
    stapel = list(range(52))  # Kartennummern von 0 bis 51

    # Neu: Anzahl der Hände im Terminal einlesen.
    while True:
        try:
            spiele = int(input("Wie viele Hände möchtest du ziehen? "))
        except ValueError:
            print("Bitte gib eine ganze Zahl ein.")
            continue

        if spiele > 0:
            break
        print("Die Anzahl muss größer als 0 sein.")

    statistik = Counter()
    for runde in range(spiele):
        print(f"\nHand {runde + 1}")
        karten = random.sample(stapel, 5)
        zahlen = []
        kartenfarben = []

        for karte in karten:
            zahl = karte % 13 + 2  # 11=Bube, 12=Dame, 13=König, 14=Ass
            farbe = farben[karte // 13]
            print(zahl, farbe)
            zahlen.append(zahl)
            kartenfarben.append(farbe)

        # Wie oft kommt jede Zahl vor?
        anzahl = []
        for zahl in range(2, 15):
            anzahl.append(zahlen.count(zahl))

        # Haben alle Karten dieselbe Farbe?
        flush = kartenfarben.count(kartenfarben[0]) == 5

        # Folgen die Zahlen direkt aufeinander?
        zahlen.sort()
        strasse = True
        for i in range(4):
            if zahlen[i] + 1 != zahlen[i + 1]:
                strasse = False

        if zahlen == [2, 3, 4, 5, 14]:  # Ass, 2, 3, 4, 5
            strasse = True

        if flush and strasse and zahlen[0] == 10:
            print("Royal Flush")
            statistik["Royal Flush"] += 1
        elif flush and strasse:
            print("Straight Flush")
            statistik["Straight Flush"] += 1
        elif 4 in anzahl:
            print("Vierling (Poker)")
            statistik["Vierling (Poker)"] += 1
        elif 3 in anzahl and 2 in anzahl:
            print("Full House")
            statistik["Full House"] += 1
        elif flush:
            print("Flush")
            statistik["Flush"] += 1
        elif strasse:
            print("Straße")
            statistik["Straße"] += 1
        elif 3 in anzahl:
            print("Drilling")
            statistik["Drilling"] += 1
        elif anzahl.count(2) == 2:
            print("Zwei Paare")
            statistik["Zwei Paare"] += 1
        elif 2 in anzahl:
            print("Ein Paar")
            statistik["Ein Paar"] += 1
        else:
            print("Höchste Karte:", max(zahlen))
            statistik["Höchste Karte"] += 1

    # Neu: Häufigkeit der gezogenen Kombinationen mit zwei Nachkommastellen.
    wort = waehle_wort(spiele == 1, ("Hände", "Hand"))
    print(f"\nStatistik für {spiele} {wort}")
    for kombination, treffer in statistik.items():
        prozent = berechne_anteil(treffer, spiele) * 100
        print(f"{kombination}: {treffer} ({prozent:.2f} %)")


if __name__ == "__main__":
    main()
