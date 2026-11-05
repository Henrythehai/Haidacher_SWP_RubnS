import random

farben = ["Herz", "Karo", "Pik", "Kreuz"]
stapel = list(range(52))
karten = random.sample(stapel, 5)

zahlen = []
kartenfarben = []

for karte in karten:
    zahl = karte // 4 + 2
    farbe = farben[karte % 4]

    print(zahl, farbe)
    zahlen.append(zahl)
    kartenfarben.append(farbe)

# Gleiche Zahlen zählen
anzahl = []
for zahl in range(2, 15):
    anzahl.append(zahlen.count(zahl))

# Alle Karten haben dieselbe Farbe
flush = kartenfarben.count(kartenfarben[0]) == 5

# Zahlen folgen direkt aufeinander
zahlen.sort()
strasse = True
for i in range(4):
    if zahlen[i] + 1 != zahlen[i + 1]:
        strasse = False

if zahlen == [2, 3, 4, 5, 14]:  # Ass, 2, 3, 4, 5
    strasse = True

# Beste Kombination ausgeben
if flush and strasse and zahlen[0] == 10:
    print("Royal Flush")
elif flush and strasse:
    print("Straight Flush")
elif 4 in anzahl:
    print("Vierling (Poker)")
elif 3 in anzahl and 2 in anzahl:
    print("Full House")
elif flush:
    print("Flush")
elif strasse:
    print("Straße")
elif 3 in anzahl:
    print("Drilling")
elif anzahl.count(2) == 2:
    print("Zwei Paare")
elif 2 in anzahl:
    print("Ein Paar")
else:
    print("Höchste Karte:", max(zahlen))