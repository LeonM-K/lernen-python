# Session 8: lager.csv mit pandas lesen
# Voraussetzung: pandas ist installiert (im Terminal: python3 -m pip install pandas)
# Du loest dieselben Aufgaben wie in Session 7, nur ohne Schleife.
# Schreib deinen Code jeweils unter die Aufgabe.


# ----------------------------------------------------------
# Schritt 1: Datei mit pandas einlesen
# Zuerst muss pandas geladen werden. Fachleute kuerzen es mit "pd" ab:
#
# import pandas as pd
# tabelle = pd.read_csv("lager.csv")
# print(tabelle)
#
# Aufgabe 1: Lies lager.csv mit pd.read_csv ein und gib die Tabelle aus.
#            (Kopiere die drei Zeilen oben, ohne die #-Zeichen.)
#
# Erwartete Ausgabe:
#             artikel  bestand  mindestbestand     lieferant
# 0      Schrauben M8      120             100  Schmidt GmbH
# 1        Muttern M8       45             100  Schmidt GmbH
# 2  Unterlegscheiben      300             150      Bauer KG
# 3        Dichtungen       80             100      Bauer KG
# 4            Bolzen       15             100    Mueller AG
# 5            Federn       60              50    Mueller AG
# 6       Kabelbinder      500             200  Schmidt GmbH
# 7            Duebel       35              80      Bauer KG
#
# Frage: Was hat pandas fuer dich gemacht, was du in Session 7 von Hand
#        mit open, read, splitlines und split gebaut hast?

import pandas as pd
tabelle = pd.read_csv("lager.csv")
print(tabelle)

# ----------------------------------------------------------
# Schritt 2: Eine Spalte holen und rechnen
# Eine Spalte holst du mit dem Spaltennamen in eckigen Klammern:
#
print(tabelle["bestand"])
print(tabelle["bestand"].sum())
#
# Aufgabe 2: Gib die Spalte "bestand" aus und danach die Summe aller Bestaende.
#            Zahlen aus der Datei sind in pandas schon Zahlen, du brauchst kein int().
#
# Erwartete Ausgabe fuer die Summe:
# 1155



# ----------------------------------------------------------
# Schritt 3: Zeilen filtern
# Du willst nur die Artikel, bei denen der Bestand unter dem Mindestbestand liegt:

print(tabelle["bestand"] < tabelle["mindestbestand"])
#
zu_wenig = tabelle[tabelle["bestand"] < tabelle["mindestbestand"]]
print(zu_wenig)
#
# Aufgabe 3: Gib die Tabelle mit den Artikeln aus, die nachbestellt werden muessen.
#
# Erwartete Ausgabe:
#       artikel  bestand  mindestbestand     lieferant
# 1  Muttern M8       45             100  Schmidt GmbH
# 3  Dichtungen       80             100      Bauer KG
# 4      Bolzen       15             100    Mueller AG
# 7      Duebel       35              80      Bauer KG

print(tabelle.groupby("lieferant")["bestand"].sum())
#
# Frage: Vergleiche mit deiner Schleife aus Session 7. Welche vier Artikel
#        wurden dort auch zum Nachbestellen angezeigt?



# ----------------------------------------------------------
# Schritt 4 (Hauptaufgabe): Summe pro Lieferant
# In Session 7 hast du dafuer eine Schleife und ein Dictionary gebaut.
# In pandas geht es mit einer Zeile:
#
# print(tabelle.groupby("lieferant")["bestand"].sum())
#
# Aufgabe 4: Gib den Gesamtbestand je Lieferant aus.
#
# Erwartete Ausgabe:
# lieferant
# Bauer KG        415
# Mueller AG       75
# Schmidt GmbH    665
# Name: bestand, dtype: int64
#
# Vergleiche mit deinem Ergebnis aus Session 7: gleiche Zahlen?
