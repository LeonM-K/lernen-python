# Session 4: Funktionen
# Eine Funktion ist ein Baustein mit einem Namen. Du schreibst ihn einmal
# und kannst ihn danach beliebig oft aufrufen.
# Regel wie immer: Du schreibst den Code selbst unter die Aufgaben.

# Diese Listen brauchst du ab Schritt 5. Sie sind gleich lang.
artikel = ["Schrauben M8", "Muttern M8", "Unterlegscheiben", "Dichtungen", "Bolzen"]
bestaende = [120, 45, 300, 80, 15]

print(bestaende[0])


# ---------------------------------------------------
# Schritt 1: Die erste Funktion
# Eine Funktion wird mit "def" angelegt. Danach kommen Name, Klammern und Doppelpunkt.
# Der Inhalt ist eingerueckt, genau wie bei if und for.
# Beispiel (so sieht sie aus, der Aufruf steht darunter):
#
#def begruessung():
    # print("Willkommen im Lager")
#
#begruessung()
#begruessung()
#
# Erwartete Ausgabe:
# Willkommen im Lager
# Willkommen im Lager
#
# Wichtig: Beim "def" passiert noch nichts. Erst beim Aufruf (Name mit Klammern) laeuft der Inhalt.
#
# Aufgabe 1: Schreib eine Funktion "lager_info", die den Satz
#            "Das Lager hat 5 Artikel." ausgibt. Rufe sie dreimal auf.

def lager_info():
    print("Das Lager hat 5 Artikel")

lager_info()


# ---------------------------------------------------
# Schritt 2: Funktion mit Eingabewerten (Parameter)
# In die Klammern schreibst du, was die Funktion von aussen bekommt.
# Beispiel:
#
# def zeige_artikel(name, bestand):
#     print(f"{name}: {bestand} Stueck")
#
# zeige_artikel("Schrauben M8", 120)
# zeige_artikel("Muttern M8", 45)
#
# Erwartete Ausgabe:
# Schrauben M8: 120 Stueck
# Muttern M8: 45 Stueck
#
# Aufgabe 2: Schreib eine Funktion "zeige_artikel" wie im Beispiel und rufe sie
#            mit zwei Artikeln deiner Wahl auf.

def zeige_artikel(name, bestand): 
    print(f"{name}: {bestand} Stueck")

zeige_artikel("Bolzen", 15)
zeige_artikel("Dichtungen", 80)

# ---------------------------------------------------
# Schritt 3: Funktion mit Ergebnis (return)
# Eine Funktion kann etwas zurueckgeben, das du weiterverwenden kannst.
# Beispiel:
#
#def verdoppeln(zahl):
 #    return zahl * 2
#
#ergebnis = verdoppeln(21)
#print(ergebnis)
#
# Erwartete Ausgabe:
# 42
#
# Der Unterschied zu print: print zeigt etwas an. return gibt den Wert zurueck,
# damit du ihn in einer Variable speichern kannst.
#
# Aufgabe 3: Schreib eine Funktion "fehlmenge" mit zwei Parametern
#            (bestand, mindestbestand), die mindestbestand minus bestand zurueckgibt.
#            Rufe sie mit fehlmenge(45, 100) auf, speichere das Ergebnis in einer
#            Variable und gib es aus. Erwartet: 55

def fehlmenge(bestand, mindestbestand):
    return mindestbestand - bestand

ergebnis = fehlmenge(45, 100)
print(ergebnis)

ergebnis = fehlmenge(1, 100)
print(ergebnis)

# ---------------------------------------------------
# Schritt 4: Funktionen kombinieren
# Eine Funktion darf eine andere Funktion benutzen.
#
# Aufgabe 4: Schreib eine Funktion "pruefe_artikel" mit den Parametern
#            name, bestand, mindestbestand.
#            - Ist der Bestand zu niedrig, gib aus: "Muttern M8: 55 Stueck nachbestellen"
#              (die Fehlmenge holst du dir mit deiner Funktion aus Schritt 3)
#            - Sonst gib aus: "Schrauben M8: ausreichend"
#            Rufe sie zweimal auf, einmal mit niedrigem und einmal mit hohem Bestand.

def pruefe_artikel(name, bestand, mindestbestand):
    if bestand < mindestbestand:
        menge = fehlmenge(bestand, mindestbestand)
        print(f"{name}: {menge} Stueck nachbestellen")
    else:
        print(f"{name}: ausreichend")


pruefe_artikel("Muttern M8", 45, 100)
pruefe_artikel("Schrauben M8", 120, 100)
# ---------------------------------------------------
# Schritt 5 (Hauptaufgabe): Die Lagerpruefung als Funktion
# Benutze deine Funktion pruefe_artikel in einer Schleife ueber die beiden Listen
# vom Anfang der Datei. Der Mindestbestand ist 100.
# Der Schleifen-Teil ist jetzt nur noch drei Zeilen lang.

for i in range(len(artikel)):
    pruefe_artikel(artikel[i], bestaende[i], 100)

#
# Erwartete Ausgabe:
# Schrauben M8: ausreichend
# Muttern M8: 55 Stueck nachbestellen
# Unterlegscheiben: ausreichend
# Dichtungen: 20 Stueck nachbestellen
# Bolzen: 85 Stueck nachbestellen



# ---------------------------------------------------
# Schritt 6 (Bonus): Eine Funktion mit Liste als Eingabe
# Aufgabe 6: Schreib eine Funktion "gesamtbestand", die eine Liste von Zahlen
#            bekommt und die Summe zurueckgibt. Teste sie mit gesamtbestand(bestaende).

def gesamtbestand(liste):
    summe = 0
    for i in range(len(liste)):
        summe = summe + bestaende[i]
    return summe
print(gesamtbestand([10, 20, 30]))

#            Erwartet: 560
