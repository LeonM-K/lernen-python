# Session 2: Variablen, Eingaben und der Nachbestell-Rechner
# Regel: Alles, was nach einem # steht, ist ein Kommentar. Python ignoriert es.
# Du schreibst den Code selbst unter die Aufgaben.
# Starten: Play-Dreieck oben rechts.


# ---------------------------------------------------
# Schritt 1: Variablen
# Eine Variable ist eine Schublade mit Namen, in der ein Wert liegt.
# Beispiel:
artikel = "Schrauben M8"

# Aufgabe 1a: Lege eine Variable "bestand" an mit dem Wert 120 (ohne Anfuehrungszeichen).
# Aufgabe 1b: Lege eine Variable "mindestbestand" an mit dem Wert 150.
# Aufgabe 1c: Gib alle drei Variablen mit print() aus.
bestand = 120
mindestbestand = 150
print (artikel)
print (bestand)
print (mindestbestand)


# ---------------------------------------------------
# Schritt 2: Datentypen
# Text steht in Anfuehrungszeichen, Zahlen nicht.
# Ganzzahl: 120   Kommazahl: 2.5 (mit Punkt!)   Text: "Schrauben"
# Mit type() siehst du, was Python in der Schublade findet.
# Aufgabe 2: Gib type(artikel) und type(bestand) mit print() aus.
# Was kommt heraus? Schreib deine Vermutung vorher als Kommentar auf.

# meine Vermutung lautet, dass Typ artikel die Schraube M8 ist, also ein Wort, wobei Typ bestand eine feste Zahl ist 
print(type(artikel))
print(type(bestand))

# ---------------------------------------------------
# Schritt 3: Rechnen und vergleichen
# Rechnen: +  -  *  /
# Vergleichen: <  >  ==  (== bedeutet "ist gleich")
# Aufgabe 3a: Berechne, wie viele Stueck fehlen (mindestbestand minus bestand)
#             und speichere es in der Variable "fehlmenge".
# Aufgabe 3b: Gib print(bestand < mindestbestand) aus. Was steht da?

fehlmenge = mindestbestand - bestand 
print(fehlmenge)

print(bestand < mindestbestand)

# ---------------------------------------------------
# Schritt 4: Text mit Werten mischen (f-String)
# Vor die Anfuehrungszeichen kommt ein f, Variablen kommen in geschweifte Klammern.
# Beispiel:
print(f"Artikel: {artikel}")

# Aufgabe 4: Gib einen Satz aus wie:
# "Schrauben M8: Bestand 120, Mindestbestand 150"
# Nutze dafuer deine Variablen, nicht feste Zahlen.

print(f"{artikel}: Bestand {bestand}, Mindestbestand {mindestbestand}")
print(f"Es fehlen {fehlmenge} Stk.")

# ---------------------------------------------------
# Schritt 5: Eingaben vom Nutzer
# input() fragt den Nutzer und gibt IMMER Text zurueck.
# Fuer Zahlen packst du int() drumherum:
# alter = int(input("Wie alt bist du? "))
# Aufgabe 5: Frage nach dem Artikelnamen (Text), dem Bestand (Zahl)
#            und dem Mindestbestand (Zahl). Speichere alles in Variablen.

artikel = input("Wie heisst der Artikel?")
bestand = int(input("Wie hoch ist der bestand?"))
mindestbestand = int(input("Wie hoch ist der mindestbestand?"))

#print(f"{artikel}: Bestand {bestand}, Mindestbestand {mindestbestand}")

# ---------------------------------------------------
# Schritt 6 (Hauptaufgabe): Nachbestell-Rechner
# Das Programm soll am Ende ausgeben, ob nachbestellt werden muss.
# Fuer das "ob" brauchst du if und else. Das lernst du in dieser Session gleich dazu:
#
# if bestand < mindestbestand:
#     print("Nachbestellen!")
# else:
#     print("Alles gut.")
#
# Achtung: Die Zeilen unter if und else sind eingerueckt (4 Leerzeichen oder Tab).
#
# Aufgabe 6: Baue alles zusammen:
#   - Nutzer gibt Artikel, Bestand, Mindestbestand ein
#   - Ist der Bestand zu niedrig, gib aus, wie viele Stueck fehlen
#   - Sonst gib aus, dass alles in Ordnung ist
# Bonus: Gib bei zu niedrigem Bestand die Menge so aus:
# "Schrauben M8: 30 Stueck nachbestellen"

if bestand < mindestbestand:
    fehlmenge = mindestbestand - bestand
    print(f"{artikel}: {fehlmenge} Stueck bitte zwingend nachbestellen ASAP!!!")
else:
    print(f"{artikel} Bestand ausreichend")