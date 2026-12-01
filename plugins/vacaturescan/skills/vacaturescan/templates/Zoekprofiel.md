---
type: zoekprofiel
aangemaakt: {{DATUM}}
bijgewerkt: {{DATUM}}
---

# Zoekprofiel

De regels en voorkeuren voor de vacaturescan. De skill `vacaturescan` leest dit bestand aan het begin van elke ronde. **Dit bestand wint bij tegenspraak met de skill.** Wijzigingen krijgen een datum, zodat later te zien is waarom iets zo is.

## Wie

- Aanspreken als: {{NAAM}}
- Woonplaats: {{WOONPLAATS}}
- Vertrekstation of vertrekpunt: {{STATION}}
- Vervoer: {{VERVOER}}

## Opleiding en ervaring

- Opleiding: {{OPLEIDING}} ({{NIVEAU}}), {{AFGEROND}}
- Werkervaring: {{ERVARING}}
- Stages en projecten (geen dienstverbanden): {{STAGES}}
- Wat de gebruiker in eigen projecten wél en niet deed (niet opwaarderen): {{ROLGRENS}}

## Wat gezocht wordt

### Richtingen

Op volgorde van voorkeur. Per richting: wat het werk is, en een voorbeeld van een passende vacature als dat er is.

1. {{RICHTING_1}}

### Niveau en voorwaarden

- Niveau: {{NIVEAU_RANGE}} (bijvoorbeeld schaal 8-10, FWG 45-55)
- Uren: {{UREN}}
- Minimum salaris: {{SALARIS_MIN}}
- Contract: {{CONTRACT}}

### Sectoren

- Voorkeur: {{SECTOR_VOORKEUR}}
- Ook goed: {{SECTOR_OOK}}

### Lager ingeschaalde functies

{{LAGER_REGEL}}
<!-- Bijvoorbeeld: "Functies onder het gewone niveau zonder ervaringseis tellen mee, maar alleen binnen 30 minuten reizen. Op de kaart het label 'laag maar dichtbij'." Of: "Niet." -->



## Regio en reistijd

- On-site: maximaal {{GRENS_ONSITE}} enkele reis
- Hybride: maximaal {{GRENS_HYBRIDE}} enkele reis
- Volledig op afstand: {{REMOTE}} (doet mee ongeacht de afstand: ja/nee)

### Geklokte reistijden

Vanaf {{STATION}}, aankomst rond 09:00 op een dinsdag.

| Bestemming | Reistijd | Overstap | Laatste stuk | Geklokt op |
|---|---|---|---|---|

## Uitsluitingen

Wordt vóór het lezen weggefilterd: niet op de scanpagina, niet in het register.

- Sectoren of soorten organisaties: {{UITSLUITING_SECTOR}}
- Werkgevers: {{UITSLUITING_WERKGEVER}}
- Specifieke vacatures die de gebruiker niet meer wil zien: (code, rol, organisatie, datum)
- Vacatures zonder herleidbare werkgever (bureaus en recruiters die de opdrachtgever niet noemen): {{HERLEIDBAAR}}

## Poortwachters

Harde eisen die deze gebruiker blokkeren. "Ervaring is een pre" en "bij voorkeur" zijn géén poortwachters.

- Senioriteit: een hard aantal jaren ervaring in een soortgelijke functie, of hoger dan {{NIVEAU_MAX}}.
- Registraties of bevoegdheden die ontbreken: {{REGISTRATIES}}
- Gereedschap of methodiek dat ontbreekt (alleen blokkerend als de gebruiker het zelf moet doen): {{GEREEDSCHAP_GAT}}

## Valkuilen

Functies waarvan de titel klopt maar het werk niet. Per valkuil: waar je hem aan herkent.

1. {{VALKUIL_1}}

## Zoektermen

### Titelvarianten

{{ZOEKTERMEN}}

### Brede termen (alleen met controle in de tekst)

{{BREDE_TERMEN}}
Controlevraag bij een brede treffer: {{CONTROLEVRAAG}}

### Termen per bron

Welke termen waar werken (sommige sites zoeken in de hele tekst en geven op brede termen alleen ruis).

| Bron | Termen |
|---|---|

## Vaardigheden (uit het cv)

Alleen deze noemen als match op een kaart; niets bij verzinnen.

{{VAARDIGHEDEN}}

## Doelwerkgevers

Eigen vacaturesites die elke ronde of om de twee weken worden nagelopen. De cadans staat in de Bronstand.

| Werkgever | Plaats | Reistijd | Vacaturesite |
|---|---|---|---|

## Doorgroei

{{DOORGROEI}}
<!-- Bijvoorbeeld: "Een functie die zelf geen doelrol is, maar waar je met een systeem werkt dat in hetzelfde huis beheerd wordt, krijgt extra gewicht." Of: "Niet apart gewogen." -->

## Werkwijze

- Volledig lezen per ronde: maximaal {{BUDGET}} vacatures
- Netwerkstap op de lijst bij elke ronde: {{NETWERKSTAP}}
- Thema van de scanpagina: {{THEMA}}

## Wijzigingen

| Datum | Wat | Waarom |
|---|---|---|
| {{DATUM}} | Profiel aangemaakt bij de eerste setup | |
