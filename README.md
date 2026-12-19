# Hebreeuws oefenen

Een oefenapp voor de woordenschat van de cursus *Digitaal Hebreeuws* (Luce/CRC, Tilburg University), hoofdstuk 1: 109 woorden in 10 lessen, met transcriptie volgens de regels van Luce. Je oefent Hebreeuws → Nederlands; nieuwe woorden komen in lesvolgorde en je voortgang wordt in de browser bewaard.

## Gebruiken

Open de app via GitHub Pages: `https://rutger-gast.github.io/Hebreews/`

Op Android (Chrome): menu ⋮ → **Toevoegen aan startscherm** of **App installeren**. Daarna werkt de app ook offline.

Je voortgang staat in de browser van je toestel. Wil je hem overzetten (bijvoorbeeld van de losse HTML-versie naar de GitHub-versie), gebruik dan in de instellingen van de app **Voortgang opslaan** en daarna op de nieuwe plek **Voortgang terugzetten**.

## Bestanden

| Pad | Wat |
| --- | --- |
| `index.html` | De app zelf (gebouwd, één bestand) |
| `manifest.webmanifest`, `sw.js`, `icon-*.png` | Installeren op het startscherm en offline werken |
| `bron/template.html` | Opmaak en code van de app; `/*DATA*/` wordt gevuld door het bouwscript |
| `bron/lessen.py` | Indeling van de woorden per les, plus woorden die niet in de TSV staan |
| `bron/luce.py` | Transcriptie per woord volgens de regels van Luce |
| `bron/build.py` | Bouwt `index.html` uit de woordenlijst |
| `bron/pdf.py` | Maakt een afdrukbare woordenlijst per les (HTML, om naar PDF om te zetten) |
| `woordenlijsten/` | Woordenlijst H1 als TSV en PDF |

## Opnieuw bouwen

Na een wijziging in de woordenlijst, de lessen of de transcriptie:

```sh
cd bron
python3 build.py ../woordenlijsten/H1_woordenlijst_met_uitspraak.tsv ../index.html
```

Woord-id's zijn `hoofdstuk:Hebreeuws`, dus bestaande voortgang blijft bewaard als je woorden toevoegt.

## Transcriptie (Luce)

א = ’, ע = ‘, ק = q, שׁ = š, שׂ/ס = s, צ = ts, ח = ch, י = j, ו = w. ב/כ/פ met dagesj = b/k/p, zonder dagesj onderstreept (<u>b</u>, <u>k</u>, <u>p</u>; uitgesproken als v, ch, f). Een dubbele medeklinker = dagesj forte. Superscript (ᵉ, ᵃ) = vervluchtigde klinker. De beklemtoonde lettergreep staat **vet** (eigen toevoeging, niet uit het schema van Luce).
