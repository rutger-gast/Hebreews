# Hebreeuws oefenen

Een oefenapp voor de woordenschat van de cursus *Digitaal Hebreeuws* (Luce/CRC, Tilburg University), hoofdstuk 1: 109 woorden in 10 lessen, met transcriptie volgens de regels van Luce. Je oefent Hebreeuws → Nederlands; nieuwe woorden komen in lesvolgorde en je voortgang wordt in de browser bewaard, of online met een account.

## Gebruiken

Open de app via GitHub Pages: `https://rutger-gast.github.io/Hebreews/`

Op Android (Chrome): menu ⋮ → **Toevoegen aan startscherm** of **App installeren**. Daarna werkt de app ook offline.

Zonder account staat je voortgang in de browser van je toestel. Met een account (Instellingen → Account) wordt hij online bewaard, zodat je op elk toestel verder kunt en iedereen met een eigen account kan oefenen. Wat je al geoefend had, gaat bij de eerste keer inloggen mee naar je account. Bij uitloggen wordt het toestel leeggemaakt; de voortgang staat dan veilig online.

## Accounts instellen (eenmalig, Supabase)

GitHub Pages kan zelf geen gegevens bewaren, daarom staan accounts en voortgang bij [Supabase](https://supabase.com) (gratis plan).

1. Maak een account op supabase.com en een nieuw project (regio bijvoorbeeld *West EU*).
2. **SQL Editor** → New query → plak de inhoud van `bron/supabase.sql` → **Run**.
3. **Authentication → Sign In / Providers → Email**: zet *Confirm email* uit als nieuwe gebruikers meteen moeten kunnen oefenen (aan = ze moeten eerst op een link in een mail klikken).
4. **Authentication → URL Configuration**: zet *Site URL* op `https://rutger-gast.github.io/Hebreews/` (nodig voor bevestigings- en wachtwoordmails).
5. **Project Settings → API Keys** (of *Connect*): kopieer de *Project URL* en de *publishable key* (of de *anon public* key) naar `config.js`.

De publieke sleutel mag in de openbare repo staan: dankzij de regels in `supabase.sql` kan iedereen alleen zijn eigen voortgang lezen en schrijven. Gebruik nooit de *secret* of *service_role* key.

Samenvoegen gebeurt per woord (het laatst geoefende telt), XP en tellers nemen het hoogste. **Alle voortgang wissen** of **Voortgang terugzetten** vervangt de online voortgang.

## Bestanden

| Pad | Wat |
| --- | --- |
| `index.html` | De app zelf (gebouwd, één bestand) |
| `config.js` | Adres en publieke sleutel van Supabase (accounts) |
| `manifest.webmanifest`, `sw.js`, `icon-*.png` | Installeren op het startscherm en offline werken |
| `bron/template.html` | Opmaak en code van de app; `/*DATA*/` wordt gevuld door het bouwscript |
| `bron/lessen.py` | Indeling van de woorden per les, plus woorden die niet in de TSV staan |
| `bron/luce.py` | Transcriptie per woord volgens de regels van Luce |
| `bron/build.py` | Bouwt `index.html` uit de woordenlijst |
| `bron/supabase.sql` | Tabel en toegangsregels voor de online voortgang |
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
