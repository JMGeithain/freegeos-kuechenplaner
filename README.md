# Küchenplaner für FreeGEOS

Küchen planen, einrichten, von vorn und in 3D ansehen – unter FreeGEOS
(PC/GEOS 2.x und neuer). Der Küchenplaner enthält die Werkzeuge, Menüs und
Leisten von GeoDraw und dazu das Menü und die Leiste **Küche**.

![Beispielküche](bilder/programm.png)

[Schränke wählen](bilder/schraenke.png) · [3D-Ansicht](bilder/3d.png) ·
[Küche prüfen](bilder/pruefen.png) · [Symbole](icon/vorschau.png)

## Installation

`KUECHE.GEO` (oder die Fehlerprüf-Version `KUECHEEC.GEO`) aus dem Ordner
`fertig` in den Ordner `WORLD` der FreeGEOS-Installation kopieren,
`MUSTER_L.000` (das Beispiel *Muster L-Zeile*) in den Ordner `DOCUMENT`.

## In sechs Schritten zur Küche

1. **Raum** aufziehen oder *Küche → Raum nach Maß* eintippen.
2. **Tür** und **Fenster**: auf die Wand klicken.
3. **Schränke …**: Teil wählen, ins Blatt klicken. Es stellt sich an die Wand
   und schließt bündig an den Nachbarn an. Mit dem Eckschrank anfangen.
4. **Wandansicht** (letztes Symbol der Leiste): vor der Wand drücken und an eine
   freie Stelle ziehen. Die Zeile erscheint von vorn, mit Maßketten.
5. **3D …** ansehen, **Prüfen …** und **Liste …** aufrufen.
6. Drucken. 3D-Bild und Stückliste lassen sich vorher ins Blatt einsetzen.

## Menü und Leiste Küche

| Befehl | Wirkung |
|---|---|
| Wand, Raum, Tür, Fenster, Maß, Raumfläche | wie in GeoGrundriss; Maße in cm |
| Schränke und Geräte | 64 Teile in 6 Gruppen; Breite, Tiefe, Drehung wählbar, Normbreiten 15 bis 120 cm |
| Wandansicht | eine Wand von vorn mit Schränken, Geräten, Anschlüssen, Tür und Fenster, vermaßt |
| 3D-Ansicht | perspektivisches Bild, in 15-Grad-Schritten drehbar, drei Blickhöhen; einsetzbar |
| Prüfen | vergleicht die Planung mit üblichen Faustregeln |
| Stückliste | alle Teile mit Maßen, Laufmeter Arbeitsplatte und Sockelblende; einsetzbar |
| Höhen | Raum, Arbeitsplatte, Unterkante und Höhe der Hängeschränke |
| Farbe der Fronten / der Arbeitsplatte | für Wandansicht und 3D-Bild |
| Maßstab, Gitter, Einrasten auf | 1:20 bis 1:100, je Dokument gespeichert |

## Werkzeuggruppen

Die Küchenwerkzeuge bestehen aus neun eigenen Gruppen: Wand, Raum,
Raumfläche, Tür, Fenster, Schränke und Geräte, Maß, Wandansicht sowie „3D,
Prüfen, Liste“. *Optionen → Werkzeugleisten einrichten* setzt jede einzeln in
eine andere Leiste oder in den schwebenden Werkzeugkasten; einzelne Teile
lassen sich ausblenden. *Optionen → Einstellungen sichern* merkt sich das.

## Was geprüft wird

Kochfeld, Spüle und Kühlschrank vorhanden · Teile ineinander, in der Wand, vor
Tür oder Fenster · 120 cm Platz vor den Schränken · 80 cm zwischen Kochfeld und
Spüle in derselben Zeile · 40 cm neben dem Kochfeld · 50 cm zum Kühlschrank ·
Dunstabzug: vorhanden, breit genug, 60 cm (Gas 65 cm) über der Platte ·
Kochfeld am Fenster · Geschirrspüler nah an der Spüle · Arbeitsdreieck
höchstens 7 m · Abstand und Höhe der Hängeschränke · Anschlüsse.

Das sind Empfehlungen, keine Vorschriften; die Grenzwerte stehen am Anfang von
`gpruef.goh`. Die Prüfung ersetzt weder Aufmaß noch Fachplanung.

## Gut zu wissen

- 3D-Bild, Stückliste und Prüfung lesen die Teile jedes Mal neu vom Blatt. Sie
  stimmen darum auch, nachdem Schränke mit GeoDraw-Werkzeugen verschoben,
  gedreht, kopiert oder gruppiert wurden. Schon eingesetzte Wandansichten,
  3D-Bilder und Listen bleiben dagegen stehen: löschen und neu einsetzen.
- Nur das Einsetzen reiht Schränke aneinander, nicht das spätere Verschieben.
- Nicht „Gruppierung aufheben“: Ein zerlegter Schrank lässt sich nicht mehr als
  Ganzes verschieben.
- Hängeschränke sind im Grundriss gestrichelt und liegen über den
  Unterschränken. Zum Anklicken ihre Linie treffen.
- Dokumente ohne Umlaut in den ersten acht Zeichen benennen („Kueche Oma“): Aus
  ihnen bildet GEOS den DOS-Namen, und der lässt sich mit Umlaut nicht auf jedem
  System anlegen.
- Die Hilfedatei heißt *Kuechenplaner Hilfe*, ebenfalls ohne Umlaut.
- Bis zu 100 Wände und 120 Teile je Blatt.
- Fensterbrüstung (105 cm) und Türhöhe (201 cm) sind in den Ansichten fest.
- Das Lineal zeigt Papiermaß.

## Hilfe

![Hilfe](bilder/hilfe.png)

`fertig/KUECHEH.000` („Kuechenplaner Hilfe“) in den Ordner `USERDATA\HELP` kopieren. Die Hilfe öffnet
das Fragezeichen in der Titelleiste und das im Fenster *Neu/Öffnen*. Der Text steht in `hilfe/kuechenplaner.txt`, daraus baut
`tools/hilfe.py` die Hilfedatei:

```
python3 tools/hilfe.py hilfe/kuechenplaner.txt "Kuechenplaner Hilfe" fertig/KUECHEH.000
```

## Technik

- Einstieg in den Quelltext: Der Kopf von `kueche.goc` erklärt Aufbau,
  Dateien und Ablauf am Beispiel „Schrank einsetzen“.
- Alle Teile sind gewöhnliche Objekte der GrObj-Bibliothek.
- Neues Teil ergänzen: Anleitung im Kopf von `gsym.goh`.
- `tools/make_icon.py` erzeugt die Symbole, `tools/pruefe_tasten.py` prüft die
  unterstrichenen Buchstaben der Menüs.
- Kennung KUEP, Dokumente KUED, Hersteller-ID 16506.
- Ausgangspunkt ist GeoGrundriss 1.1.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos, CI-latest) und Open Watcom 2:

```
cp -r Kuechenplaner $LOCAL_ROOT/Appl/Kuechenplaner
cd $LOCAL_ROOT/Appl/Kuechenplaner
mkmf && pmake depend
pmake kueche.geo kuecheec.geo
```

## Änderungen

- **1.1** – neue Dokumente und die Hilfedatei haben keinen Umlaut mehr im Namen
  (behebt „nicht mehr als 99 unbenannte Dokumente“; Hinweis von Nico).
- **1.0** – erste Fassung.

---

2026 © Johannes Möller, Syhra · Apache-2.0
