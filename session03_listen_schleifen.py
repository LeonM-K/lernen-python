# Session 3: Listen und Schleifen
# Du baust den Nachbestell-Rechner von Session 2 aus:
# Statt eines Artikels pruefst du jetzt ein ganzes Lager auf einmal.
# Regel wie immer: Du schreibst den Code selbst unter die Aufgaben.


# ---------------------------------------------------
# Schritt 1: Listen
# Eine Liste ist eine Schublade mit mehreren Faechern. Sie steht in eckigen Klammern.
artikel = ["Schrauben M8", "Muttern M8", "Unterlegscheiben", "Dichtungen"]
bestaende = [120, 45, 300, 80]

# Jedes Fach hat eine Nummer. Gezaehlt wird ab 0 (nicht ab 1!):
print(artikel[0])

# Aufgabe 1a: Gib den zweiten Artikel aus. Welche Nummer brauchst du?
# Aufgabe 1b: Gib mit print(len(artikel)) aus, wie viele Artikel in der Liste sind.
# Aufgabe 1c: Haenge mit artikel.append("Bolzen") einen neuen Artikel an
#             und haenge mit bestaende.append(15) den passenden Bestand an.
#             Gib danach beide Listen mit print() aus.

print(artikel[1])
print(len(artikel))
artikel.append("Bolzen")
bestaende.append(15)
artikel.append("Federn")
bestaende.append(40)

print(artikel)
print(bestaende)
# ---------------------------------------------------
# Schritt 2: for-Schleife
# Eine Schleife wiederholt etwas, ohne dass du es mehrfach tippen musst.
# Beispiel:
#for name in artikel:
 #   print(f"Im Lager: {name}")

# Auch hier gilt: Doppelpunkt am Ende, Zeilen darunter eingerueckt.
# Aufgabe 2a: Schreib eine Schleife, die alle Bestaende ausgibt, in der Form
#             "Bestand: 120" (eine Zeile pro Zahl).
# Aufgabe 2b: Schreib eine Schleife, die die Summe aller Bestaende berechnet.
#             Tipp: Lege vor der Schleife summe = 0 an und zaehle in der Schleife
#             mit summe = summe + zahl hoch. Gib die Summe danach aus.

#for zahl in bestaende:
#    print(f"Bestand: {zahl}")

#summe = 0 

#for zahl in bestaende:
 #   summe = summe + zahl
#print(f"Summe: {summe}")

# ---------------------------------------------------
# Schritt 3: Zwei Listen gleichzeitig durchgehen
# Artikel und Bestand gehoeren zusammen: Platz 0 passt zu Platz 0, Platz 1 zu Platz 1.
# Dafuer gibt es range(len(...)): Das liefert die Nummern 0, 1, 2, ...
# Beispiel:
#for i in range(len(artikel)):
 #   print(f"{artikel[i]} hat Bestand {bestaende[i]}")

# Aufgabe 3: Aendere die Schleife so, dass sie zusaetzlich sagt,
#            ob der Bestand unter 100 liegt. Nutze dafuer if und else aus Session 2.
#            Beispiel-Ausgabe:
#            "Muttern M8: 45 Stueck, nachbestellen!"
#            "Schrauben M8: 120 Stueck, ausreichend"

#for i in range(len(artikel)):
    
 #   if bestaende[i] < 100:
  #      print(f"{artikel[i]}: {bestaende[i]} Stueck, nachbestellen!")
   # else:
    #    print(f"{artikel[i]}: {bestaende[i]} Stueck, ausreichend")

# ---------------------------------------------------
# Schritt 4 (Hauptaufgabe): Lagerpruefung
# Baue ein Programm, das das gesamte Lager prueft:
#   - Der Mindestbestand ist fuer alle Artikel 100.
#   - Fuer jeden Artikel mit zu wenig Bestand gibst du die Fehlmenge aus
#     (wie in Session 2: "Muttern M8: 55 Stueck nachbestellen").
#   - Am Ende gibst du aus, wie viele Artikel nachbestellt werden muessen
#     (dafuer brauchst du einen Zaehler, wie bei der Summe in Aufgabe 2b).
#   - Bonus: Gib am Ende auch die Gesamtfehlmenge aller Artikel aus.

anzahl = 0
gesamtfehlmenge = 0



#for i in range(len(bestaende)):
    #if bestaende[i] < 100:
        # (1) Fehlmenge berechnen (Mindestbestand 100 minus Bestand)
     #   fehlmenge = 100 - bestaende[i]

        # (2) Zeile ausgeben: Artikel, Fehlmenge, "Stueck nachbestellen"
      #  print(f"bei {artikel[i]} muss {fehlmenge} nachbestellt werden")

        # (3) anzahl um 1 erhoehen
       # anzahl = anzahl + 1


        # (4) gesamtfehlmenge um die Fehlmenge erhoehen
        #gesamtfehlmenge = gesamtfehlmenge + fehlmenge

#print(f"Zu bestellen sind {anzahl} Artikel")
#print(f"Gesamtfehlenge {gesamtfehlmenge} Stueck")


# Hier, ganz links ohne Einrueckung, nach der Schleife:
# (5) Anzahl der Artikel ausgeben
# (6) Gesamtfehlmenge ausgeben




# ---------------------------------------------------
# Schritt 5 (Bonus, wenn noch Zeit ist): while-Schleife
# Eine while-Schleife laeuft, solange eine Bedingung stimmt.
# Beispiel:
# zaehler = 3
# while zaehler > 0:
#     print(zaehler)
#     zaehler = zaehler - 1
#
# Aufgabe 5: Frage den Nutzer wiederholt nach einem Artikelnamen und haenge ihn
#            an die Liste an, bis er "ende" eintippt.
#            Tipp: while True: ... und mit break verlaesst du die Schleife.
while True:
  name = input("Artikelname (oder ende): ")
  if name == str("ende"):
    break
  artikel.append(name)
print(artikel)

