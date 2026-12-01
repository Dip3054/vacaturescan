# Eerste keer instellen

Volg dit als `~/.claude/vacaturescan-config.md` nog niet bestaat, of als de gebruiker om de setup vraagt. Het doel: na ongeveer twintig minuten heeft de gebruiker een ingevuld zoekprofiel, een datamap met register en rondelog, geteste bronnen en eventueel een scanpagina en een geplande ronde.

**Werk in gesprek, in blokken.** Stel per blok een paar vragen (met de vraagtool als die er is, anders gewoon in de chat), vat samen wat je hoorde en ga dan door. Vraag nooit naar wachtwoorden, BSN, bankgegevens of andere gevoelige gegevens; die heeft de scan niet nodig. Leg uit dat alles lokaal in de datamap blijft.

Bestaat er al een configuratie en vraagt de gebruiker opnieuw om de setup: vraag of het om **het profiel aanpassen** gaat (dan alleen de betreffende blokken doorlopen en het bestaande `Zoekprofiel.md` bijwerken) of om **opnieuw beginnen** (dan eerst bevestigen dat het oude register en rondelog bewaard blijven of in een nieuwe map komen; overschrijf nooit zonder akkoord).

## Blok 1: wat er beschikbaar is

Kijk zelf, zonder de gebruiker te vragen, welke middelen in deze omgeving werken, en vertel daarna in een paar regels wat dat betekent:

| Middel | Hoe je het herkent | Zonder dit |
|---|---|---|
| Webpagina's lezen | WebFetch, een web-fetch-agent, of curl/Python via de shell | Geen scan mogelijk. Stop en leg uit. |
| Ingebouwde browser of Claude in Chrome | tools `mcp__Claude_Browser__*` of `mcp__claude-in-chrome__*` | Sites die alleen in een browser laden vallen af; kies bronnen die zonder browser werken. |
| Indeed-connector | tools waarvan de naam eindigt op `search_jobs` en `get_job_details` (ze hebben een voorvoegsel met een id; zoek ze zo nodig op met ToolSearch) | Geen Indeed. Optioneel: de gebruiker kan hem op claude.ai koppelen onder Connectors. |
| uv | `uv --version` | Geen netto-schatting en geen omzetting van pdf- en Word-bestanden (cv, functieprofielen), tenzij Python of een pdf-skill er wel is. Installeren kan de gebruiker zelf; de instructie staat op docs.astral.sh/uv. Installeer het niet namens de gebruiker. |
| Artifact-tool | tool `Artifact` | Scanpagina wordt een lokaal HTML-bestand. |
| Mailconnector (Outlook, Gmail) | tools voor e-mail zoeken | Geen controle op verstuurde sollicitaties. |
| Geplande taken (alleen de lokale planner van de desktopapp; een cloudroutine kan de datamap niet lezen) | `create_scheduled_task` of een vergelijkbare tool | Rondes alleen met de hand ("doe een vacaturescan"). |

## Blok 2: wie en waar

- Hoe wil je aangesproken worden? (voornaam is genoeg)
- Waar woon je, en wat is je vertrekstation of vertrekpunt?
- Hoe reis je: OV, auto, fiets, of een combinatie?
- Hoe lang mag de reis maximaal duren, enkele reis: voor een functie op locatie, en voor een hybride functie? Tellen functies die volledig op afstand kunnen altijd mee?

Tip voor de gebruiker: een grens in reistijd werkt beter dan een grens in kilometers.

## Blok 3: opleiding en ervaring

- Welke opleiding, op welk niveau (mbo, associate degree, hbo-bachelor, wo), en wanneer (verwacht) afgerond?
- Hoeveel betaalde werkervaring, en waarin? Welke stages en projecten?
- Heb je een cv als bestand? Vraag het pad. Lees het: markdown en tekst direct, pdf en Word met `uvx --from "markitdown[pdf,docx]" markitdown "<pad>"` (of de Read-tool of een pdf-skill als uv er niet is). Lees het en haal eruit: vaardigheden, methodes, gereedschap, en wat de gebruiker in projecten zelf deed. **Laat de lijst bevestigen** voordat hij in het profiel komt, en verzin niets bij.

## Blok 4: wat je zoekt

- Welke functies of soort werk zoek je? Vraag naar twee of drie voorbeelden van vacatures die de gebruiker aanspraken, en wat daar dan aan trok. Daaruit maak je de **richtingen**.
- Wat wil je juist níet doen, ook al heet het hetzelfde? Daaruit komen de **valkuilen**.
- Welke sectoren hebben de voorkeur, welke zijn ook goed, en welke sluit je uit (bijvoorbeeld gemeenten, defensie, politiek, commerciële sales)? Zijn er werkgevers die je niet wilt?
- Niveau en voorwaarden: schaal of salarisrange, minimum salaris, uren per week, soort contract.
- Wil je ook functies onder je niveau zien als ze zonder ervaring te doen zijn? Zo ja: alleen dichtbij, en hoe dichtbij?
- Wil je vacatures van bureaus en recruiters die de werkgever niet noemen? (Standaard: nee.)

## Blok 5: voorstel van Claude

Maak op basis van blok 2 tot en met 4 zelf een voorstel en leg dat in één overzicht voor. Laat de gebruiker schrappen en aanvullen.

1. **Zoektermen:** titelvarianten per richting (functienamen wisselen sterk per werkgever; denk aan medewerker, adviseur, specialist, coördinator, consultant, analist, junior, trainee, en sectorspecifieke namen). Markeer brede termen en schrijf er een controlevraag bij.
2. **Poortwachters:** welke harde eisen deze gebruiker waarschijnlijk tegenhouden (op basis van het cv: welke registratie, welk gereedschap, hoeveel jaar).
3. **Valkuilen:** twee tot vijf, uit blok 4 en uit de algemene lijst in SKILL.md.
4. **Doelwerkgevers:** de grotere werkgevers in de sectoren van voorkeur binnen de reisgrens. Zoek hun vacaturesite op en controleer dat die echt een lijst heeft. De "werken bij"-pagina op de hoofdsite is vaak alleen een landingspagina; de lijst staat dan op een apart domein (zoals `werkenbij<naam>.nl`). Zet de URL van de lijst zelf in het profiel.
5. **Bronnen:** kies uit `references/bronnen-nederland.md` wat past bij vak en regio, plus de doelwerkgevers, plus Indeed als die er is. Geef elke bron een cadans (standaard: de belangrijkste vier elke ronde, de rest om de twee weken).

## Blok 6: werkwijze

- **Datamap:** waar moeten de bestanden komen? Stel voor: `~/Documents/Vacaturescan` (Windows: `%USERPROFILE%\Documents\Vacaturescan`). Een Obsidian-vault of een gesynchroniseerde map mag ook.
- **Scanpagina:** wil je een overzichtspagina die elke ronde wordt bijgewerkt? Licht, donker of volgens het systeem?
- **Sollicitaties bijhouden:** ja of nee. Zo ja, en er is een mailconnector: mag de scan in je mail kijken of een sollicitatie verstuurd is en of er antwoord is? Mag hij bevestigde gesprekken in je agenda zetten (zonder ooit iets te versturen of uit te nodigen)?
- **Automatisch:** wil je een geplande ronde (bijvoorbeeld werkdagen om 8:00), of alleen met de hand?
- **Netwerkstap:** wil je elke ronde een herinnering om bijvoorbeeld LinkedIn bij te werken?

## Blok 7: bestanden aanmaken

1. Maak de datamap aan, met een submap `Scanruns` als er een geplande ronde komt.
2. Vul de sjablonen uit `templates/` in en schrijf ze naar de datamap: `Zoekprofiel.md`, `Vacature-register.md`, `Rondelog.md` (met een Bronstand-regel per gekozen bron, "laatst nagelopen" leeg) en, als gekozen, `Sollicitaties.md`. Vervang elke `{{...}}` en verwijder de `<!-- -->`-toelichtingen; laat niets als placeholder staan. Wat niet van toepassing is, schrijf je als "n.v.t." of laat je weg. Controleer daarna met een zoekopdracht op `{{` dat er niets is blijven staan.
3. Schrijf `~/.claude/vacaturescan-config.md`:

```markdown
# Vacaturescan: configuratie

- Aanspreken als: <naam>
- Datamap: <absoluut pad>
- Scanpagina: <artifact-URL, "lokaal: <pad>/Scanpagina.html", of "uit">
- Sollicitaties bijhouden: ja/nee
- Mailkoppeling: uit / alleen lezen / lezen + agenda
- Indeed-connector: ja/nee (max 25 aanroepen per dag)
- Browser: ingebouwd / Chrome / geen
- Geplande ronde: <naam van de taak en tijd, of "geen">
- Ingesteld op: <datum>
```

## Blok 8: bronnen testen

Loop elke gekozen bron één keer kort af: laadt hij, hoeveel vacatures staan er, en werkt de extractie? Zet de telling en de werkwijze in de opmerking van de Bronstand. Een bron die niet werkt, krijgt die opmerking en een voorstel (een andere URL, de browser, of schrappen). Lees in deze stap nog geen vacatures volledig.

## Blok 9: scanpagina en geplande ronde

- **Scanpagina:** maak hem aan volgens `references/scanpagina.md`, met als inhoud alleen de kop ("Ronde 0, ingesteld op <datum>"), de vijver per bron uit blok 8 en een lege sectie Kansen. Zet de URL of het pad in de configuratie.
- **Geplande ronde:** maak de taak aan met het sjabloon uit `references/geplande-taak.md`. Zeg erbij dat de pc (en de Claude-app) aan moet staan op het geplande tijdstip, en dat bronnen die toestemming of een login vragen in een geplande ronde worden overgeslagen.

## Afsluiten

Vat in een paar regels samen: waar de bestanden staan, welke bronnen werken, wat er niet beschikbaar is en wat dat betekent, en hoe de gebruiker verder gaat:

- "doe een vacaturescan" voor een ronde;
- "pas mijn zoekprofiel aan: ..." voor een wijziging;
- "past V012 bij mij?" voor een losse vraag.

Bied aan meteen de eerste ronde te draaien.
