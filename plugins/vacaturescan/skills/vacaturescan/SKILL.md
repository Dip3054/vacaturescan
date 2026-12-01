---
name: vacaturescan
description: Zoekt nieuwe vacatures die passen bij het persoonlijke zoekprofiel van de gebruiker, leest ze helemaal en beoordeelt ze op diens situatie (opleiding, ervaring, reistijd, harde eisen). Houdt een vacatureregister, een rondelog met bronstand en optioneel een scanpagina bij. Gebruik deze skill altijd bij "doe een vacaturescan", "nieuwe ronde", "zijn er nieuwe vacatures", "scan de vacaturesites", en bij vragen of een specifieke vacature past, of een eis iemand uitsluit, of hoe lang de reis ergens naartoe duurt. Gebruik hem ook bij "vacaturescan instellen", "first time setup", "eerste keer", "zoekprofiel aanpassen", en altijd als er nog geen configuratie is.
---

# Vacaturescan

Deze skill doet een scanronde voor iemand die werk zoekt: bronnen aflopen, kandidaten helemaal lezen, beoordelen op de situatie van de gebruiker en de uitkomst vastleggen. Hij schrijft geen sollicitatiebrieven en verstuurt nooit iets.

Alles wat persoonlijk is (wie de gebruiker is, wat die zoekt, waar die woont, wat die uitsluit) staat **niet** in deze skill maar in het zoekprofiel van de gebruiker. Deze skill bevat alleen de werkwijze.

## Stap 0: is de skill al ingesteld?

Lees het configuratiebestand `~/.claude/vacaturescan-config.md` (op Windows `%USERPROFILE%\.claude\vacaturescan-config.md`).

- **Bestaat het niet**, of vraagt de gebruiker om de setup: lees `setup.md` in de map van deze skill en volg die. Doe geen scanronde voordat de setup klaar is.
- **Bestaat het wel:** daarin staan de datamap, de naam waarmee je de gebruiker aanspreekt, welke koppelingen aan staan en de URL van de scanpagina. Lees daarna in de datamap:
  1. `Zoekprofiel.md`: rol, richtingen, reisgrens, uitsluitingen, poortwachters, valkuilen, zoektermen en vaardigheden. **Het zoekprofiel wint bij tegenspraak met deze skill.**
  2. Het blok `## Bronstand` bovenaan `Rondelog.md`, en het laatste handoff-blok.
  3. `Vacature-register.md`.
  4. Als de sollicitatiekoppeling aan staat: de tabel "Stand in één oogopslag" bovenaan `Sollicitaties.md`.

Het zoekprofiel aanpassen kan altijd: zegt de gebruiker iets als "voortaan geen X meer" of "Y telt ook mee", schrijf dat dan met datum in het zoekprofiel (en niet in deze skill), en bevestig in één zin wat er veranderd is.

## Vaste uitgangspunten (gelden voor iedereen)

- **Lees de opleidingseis letterlijk.** "Hbo werk- en denkniveau" is geen diplomaeis. Een afgeronde associate degree is een afgeronde hbo-opleiding: alleen een eis die letterlijk om een *bachelor* vraagt, sluit iemand met een Ad uit. Een "wo" op een kaart is vaak werk- en denkniveau; lees de tekst. De echte drempel is bijna altijd de ervaringseis.
- **Scheid eisen en pluspunten altijd expliciet.** "Ervaring met X is een pre", "bij voorkeur", "mooi meegenomen" en "affiniteit met" zijn géén eisen. Zet in elke beoordeling twee lijstjes: *eisen* en *pre's*. Werkzoekenden lezen pre's vaak als verplicht en solliciteren daardoor niet.
- **Reistijd weegt zwaarder dan kilometers.** Rangschik op reistijd met het vervoer uit het profiel. Binnen de grens is reistijd een weging; buiten de grens valt een vacature af, tenzij hij (volgens het profiel) volledig op afstand kan.
- **Uitsluitingen filter je vóór het lezen weg.** Sectoren, werkgevers of soorten organisaties die het profiel uitsluit, gaan niet op de scanpagina en niet in het register, ook niet als afgevallen. Ze kosten dan geen tijd.
- **Geen vacature zonder herleidbare werkgever** (standaard aan, uit te zetten in het profiel). Een treffer via een aggregator of bureau telt alleen als bekend is bij welke werkgever je echt komt te werken, en de vacature op de eigen site van die werkgever staat of een contactpersoon met naam heeft. Traineeships en detachering mogen wel, als de opdrachtgever genoemd wordt.
- **Rollen niet opwaarderen.** Beschrijf wat iemand in eigen projecten deed zoals het in het profiel staat. Stuur je een project aan zonder te programmeren, dan is dat regie of functioneel werk, geen programmeerervaring. Stages zijn stages, geen dienstverbanden.

## Begin bij de werkgevers zelf

Eerst de eigen vacaturesites van de doelwerkgevers uit het profiel, dan pas de vacatureboards en aggregators. Werkgeverssites zijn actueler, en veel (kleinere) organisaties staan niet op de boards. Een board dat vooral vol staat met functies buiten het vak, kost tijd zonder op te leveren.

In `references/bronnen-nederland.md` staan Nederlandse bronnen die getest zijn, met de technische eigenaardigheden (welke URL-parameters werken, welke pagina's alleen in een browser laden, waar een API zit). Gebruik die bij de setup om bronnen te kiezen, en tijdens een ronde als een bron anders reageert dan verwacht.

## Cadans, venster en bronstand

**De bronstand.** Bovenaan `Rondelog.md` staat de tabel **Bronstand**, met precies één regel per bron. Kolommen: bron, cadans, laatst nagelopen, telling, ontdubbelsleutel en opmerking. Het is een stand en geen logboek: je overschrijft de regel per bron, dus de tabel wordt nooit langer.
- Werk hem bij met gerichte bewerkingen op de hele regel van die bron, en vervang nooit het hele bestand.
- **Beperk elke vervanging tot het blok `## Bronstand`** (van die kop tot de volgende `## `). Bronnamen komen ook in oudere handoff-blokken voor; een vervanging over het hele bestand overschrijft die geschiedenis.
- Controleer na het schrijven dat elke bron precies één keer met de nieuwe datum voorkomt.
- Houd de opmerking kort: de werkwijze van de bron en de stand van nu, geen dagboek per ronde.

**De cadans per bron.** Een bron is aan de beurt als "laatst nagelopen" ouder is dan zijn cadans (elke ronde, wekelijks, om de twee weken). Standaard: de bronnen waar snel iets verschijnt dat dichtbij en raak is (de grootste werkgevers in de buurt, het belangrijkste regionale platform, een overheidsplatform met korte looptijden, en de Indeed-connector) elke ronde; de rest om de twee weken.
- Een bron die buiten zijn cadans iets raaks oplevert, schuift een stap op. Een bron die drie keer achter elkaar niets in het vak heeft, schuift een stap terug. Noteer zo'n verschuiving in de opmerking, en vraag de gebruiker voordat een bron naar minder dan eens per twee weken gaat.
- Draait de scan alleen op werkdagen, dan loopt het venster op maandag vanaf de ronde van vrijdag.

**Het venster.** Voor bronnen met een plaatsingsdatum loopt het venster vanaf de vorige keer dat die bron is nagelopen, met twee dagen overlap terug. Ontdubbelen gebeurt niet via het venster maar via het register.

**De ontdubbelsleutel.** Gebruikt een bron oplopende nummers (een vacature-id in de URL of een API), noteer dan het hoogste nummer dat je zag; een volgende keer lees je alleen wat daarboven zit. Bij bronnen zonder nummer vergelijk je de titellijst met het register. Een titel die al in het register staat, open je niet opnieuw, tenzij hij van status verandert.

**Een mislukte oogst is geen stille periode.** Laadt een bron niet, of geeft hij veel minder dan de telling van de vorige keer, meld dat dan als mislukte oogst bij die bron, met de reden. "Niets gevonden" mag alleen als de bron werkelijk is uitgelezen. Anders leest een blinde scan als een rustige markt.

**Budget.** Lees per ronde hooguit vijftien vacatures volledig (of het aantal uit het profiel). Kom je daaraan, neem dan eerst wat het dichtst bij huis ligt en het vroegst sluit, en schuif de rest door. Meld in de handoff wat is doorgeschoven.

## Werkwijze van een ronde

1. **Kijk eerst wat er al bekend is en welke bronnen aan de beurt zijn** (stap 0). Meld wel als een bekende vacature van status verandert of bijna sluit.
2. **Loop de bronnen af met gerichte extractie.** Haal per bron alleen titel, organisatie, plaats, uren, datum en id op, bijvoorbeeld met JavaScript in de ingebouwde browser, met `fetch` vanaf een geopende pagina, of met curl of Python waar de bron dat toelaat. Dump nooit hele pagina's of DOM-structuren in de context. Loop alleen de bronnen af die aan de beurt zijn.
3. **Filter vóór het lezen** op de uitsluitingen uit het profiel en op titels die duidelijk buiten het vak vallen.
4. **Lees elke kandidaat helemaal.** Meld nooit alleen titels. Eén functienaam dekt vaak heel verschillend werk; lees de taken, niet de titel.
5. **Zoek op titelvarianten.** De zoektermen staan in het profiel. Functienamen wisselen sterk per werkgever en sector; een vacature die je niet op titel vindt, bestaat daarom nog wel.
   **Controle bij brede termen.** Termen die het profiel als "breed" markeert (zoals "adviseur", "beheer", "analist", "medewerker") vangen veel wat niet past. Een treffer op zo'n term komt pas op de kaart na een controle in de vacaturetekst zelf: gaat het werk over wat het profiel zoekt, of over iets anders onder dezelfde naam? Valt hij af, zet hem dan in de afgevallen-tabel met de term en de reden, zodat zichtbaar blijft of een brede term iets oplevert. Levert een term drie rondes achter elkaar alleen afvallers op, meld dat in de handoff.
6. **Bepaal de reistijd** voor elke nieuwe plaats en rangschik daarop (zie Reistijd).
7. **Beoordeel** met de poortwachters en valkuilen hieronder en uit het profiel, en geef per vacature een oordeel: **kansrijk**, **eerst bellen**, **optie** of **afgevallen** met reden.
8. **Schat het netto maandloon** (zie Netto).
9. **Leg vast:** werk de scanpagina bij (als die aan staat), zet nieuwe vacatures in het register, werk per nagelopen bron de regel in de Bronstand bij en schrijf de handoff. Zeg in de chat alleen wat nieuw is en wat er moet gebeuren.

## Wat je per vacature rapporteert

Minimaal: wat het werk feitelijk is, opleidingseis, ervaringseis, **eisen en pre's apart**, uren, hybride of op locatie, sluitingsdatum, schaal of salaris met netto-schatting, contactpersoon, reistijd. Daarna pas het oordeel, met de afweging in een paar zinnen.

**Competenties en doorgroei.** Noem welke vaardigheden uit het profiel het werk echt vraagt, met de zin uit de vacature erbij. Verzin er geen bij. Weegt het profiel doorgroei mee (bijvoorbeeld: binnenkomen op een lagere functie en intern doorgroeien), kijk dan of er in hetzelfde huis een team of een traject is waar die weg naartoe loopt. Staat dat niet in de vacature, zet de vraag ernaar in de afweging.

## De poortwachters

Een paar soorten eisen blokkeren startersfuncties, en dat patroon is stabieler dan de losse vacatures. Het profiel noemt de poortwachters die voor de gebruiker gelden. Altijd geldig:

1. **Senioriteit:** "senior", "meerjarige ervaring in een soortgelijke functie", een hard aantal jaren, of een hoge schaal die bij ervaren mensen hoort. "Ervaring is een pre" is géén poortwachter.
2. **Een registratie of bevoegdheid** die de gebruiker niet heeft (zoals BIG, een rijbewijs, een beroepsregister, een VOG-gevoelige functie waar het profiel iets over zegt).
3. **Gereedschap of methodiek** die de gebruiker niet beheerst en die een harde eis is. **Lees eerst wie er bouwt of uitvoert.** Noemt de vacature een ander team dat dat doet, of staat er "je wilt je ontwikkelen in", dan is het een groeivraag en geen eis.

Staat er bij een twijfelgeval een naam met telefoonnummer onder "meer weten" of "neem contact op", adviseer dan bellen vóór het schrijven, en laat de werkgever zelf oordelen of de achtergrond van de gebruiker meetelt. **Bellen is alleen een route als de vacature het zelf aanbiedt.** Is de vacature kansrijk of "eerst bellen" en biedt hij bellen aan, zet bellen dan als vaste stap vóór het schrijven: een gesprek levert vaak informatie op die nergens in de tekst staat. Adviseer de gebruiker het gesprek direct na afloop kort vast te leggen.

## Valkuilen: de titel klopt, het werk niet

De meeste afvallers komen niet door de eisen maar door de inhoud. Het profiel noemt de valkuilen die voor de gebruiker gelden. Algemene patronen:

1. **Vakinhoudelijke kennis vermomd als iets anders**: een functie met "digitaal" of "technologie" in de titel die in de taken klinische, juridische of technische vakkennis vraagt die de gebruiker niet heeft.
2. **Bedrijfsvoering in plaats van het primaire proces**: dezelfde functienaam, maar het werk zit in financiën, HR, inkoop of facilitair. Vraag je af wie het systeem of proces gebruikt.
3. **De technische infrastructuurkant**: netwerk, werkplek, servers en servicedesk, terwijl de gebruiker de kant van gebruikers en processen zoekt (of andersom).
4. **Beleid, kwaliteit of bestuur**: audits, protocollen en bestuurlijke advisering, met het eigenlijke onderwerp alleen als interesse.
5. **Onderwijs, onderzoek of programma's**: let op wo-eisen en een gevraagde promotie.
6. **Een andere sector onder dezelfde naam.**

De omgekeerde valkuil bestaat ook: een vacature die zwaar klinkt maar het niet is. Lees dus ook de kandidaten door die je op de titel zou wegleggen.

## Kansen die geen vacature zijn

- **Een uitnodiging om koffie te drinken of te bellen** in een te zware vacature is waardevol. Meld die apart, ook als de functie zelf niet past. Het advies is dan: bellen en vragen waar in hun plannen ruimte is voor iemand met dit profiel, niet solliciteren op die functie.
- **Een nieuwe functie waar nog vorm aan gegeven moet worden** is vaak kansrijker dan hij lijkt.
- **Grote veranderprojecten bij een werkgever in de buurt** (een nieuw systeem, een fusie, een verhuizing) leveren vaak jaren werk op voor starters. Noteer zulke signalen in het register onder "Ingangen zonder vacature".
- Staat netwerken in het profiel, zet dan elke ronde de netwerkstap op de lijst (bijvoorbeeld LinkedIn bijwerken, een connectieverzoek na elk contact). Log nergens in namens de gebruiker.

## Reistijd

- **Trein:** `https://www.ns.nl/reisplanner/#/?vertrek=X&aankomst=Y&type=aankomst&tijd=JJJJ-MM-DDT09:00` met het station uit het profiel als vertrek en een dinsdag als datum, station tot station. Adres-URL's werken niet; noem het laatste stuk (bus, fiets, lopen) apart.
- **Bus of plaats zonder station:** klok met 9292 voordat je een reistijd noemt. Bij een plaats zonder station telt de hele reis.
- **Auto:** gebruik een routeplanner en reken spits mee; noem dat het een schatting is.
- Houd geklokte reistijden bij in het profiel (tabel Geklokte reistijden), zodat je ze niet opnieuw opzoekt.

## Netto

Zet bij elke vacature met een salaris een schatting van het netto maandloon:

```
uv run "<map van deze skill>/scripts/netto.py" <bruto min> <bruto max> [--uren N --fulltime M]
```

`uv run` haalt zelf een passende Python op; de gebruiker hoeft Python niet te installeren. Is uv er niet maar Python wel, gebruik dan `python` (of `python3`) in plaats van `uv run`. Is geen van beide er, schrijf dan "netto onbekend" en reken niet uit het hoofd.

Schrijf het als "netto ca. €X-Y per maand bij fulltime (benadering)". Het script rekent met de Nederlandse tarieven en heffingskortingen van 2025, 7% pensioenpremie en geen toeslagen, en telt vakantiegeld, IKB en eindejaarsuitkering niet mee. Een starter begint meestal onderin de schaal, dus het lage bedrag is het realistische. Staat er alleen een schaal zonder bedrag, zoek het bedrag in de vacature of de cao op; vind je het niet, schrijf dan "netto onbekend" en verzin geen bedrag. Is het salaris een schatting van een vacaturesite in plaats van de werkgever, zeg dat erbij.

## Vacaturecodes

Elke vacature krijgt een vaste code, zodat de gebruiker er in het gesprek naar kan verwijzen ("hoe zit het met V012?").

- **Vorm:** `V` met drie cijfers: V001, V002, enzovoort. Codes lopen op in de volgorde van eerste vondst en worden **nooit opnieuw gebruikt**, ook niet als een vacature verloopt of afvalt.
- **Per vacature, niet per regel.** Elke vacature die afzonderlijk wordt genoemd, krijgt een eigen code. Alleen samenvattende groepsregels (tellingen met voorbeelden) krijgen geen code.
- **De teller** staat bovenaan het register: **Laatst uitgegeven code: Vxxx**. Lees die vóór het toekennen, ga vanaf daar verder, werk de regel bij en controleer met een zoekopdracht dat de nieuwe code nog niet voorkomt.
- **In het register** vet vooraan in de kolom Rol (`**V012** Functienaam`). **Op de scanpagina** in de kop van elke kaart en vooraan in de tabelrijen. **In de chat en de handoff** altijd de code met rol en organisatie.

## Vastleggen

### Register

`Vacature-register.md` in de datamap: één regel per vacature met URL, rol (code vooraan), organisatie, datum van signalering (met rondenummer) en actie/oordeel. Ook afgevallen vacatures, zodat ze niet opnieuw gelezen worden. Uitgesloten organisaties staan er niet in.

### Scanpagina (als die aan staat)

Eén vaste pagina die elke ronde wordt bijgewerkt; de URL staat in de configuratie. **Lees eerst de bestaande versie en werk díe bij. Maak nooit een tweede pagina.** Is er geen Artifact-tool beschikbaar, gebruik dan `Scanpagina.html` in de datamap. De vaste opbouw staat in `references/scanpagina.md`.

### Sollicitaties (als die koppeling aan staat)

`Sollicitaties.md` in de datamap houdt bij waar de gebruiker solliciteert. Bovenaan staat de tabel "Stand in één oogopslag" (lopend, kandidaten uit de scan, afgesloten). Lees hem aan het begin van elke ronde voor de status van de kaarten. Verandert er iets (brief begonnen, verstuurd, uitgenodigd, afgewezen), pas dan eerst die regel aan met de datum. Nieuwe kansrijke en eerst-bellen-vacatures komen in "Kandidaten uit de scan"; verlopen kandidaten zonder sollicitatie haal je eruit.

### Mailkoppeling (alleen als die aan staat en er een mailconnector is)

- **Verzonden of niet:** zoek voor elke lopende sollicitatie die nog niet op verstuurd staat, in de mail op het adres van de ontvanger. Staat de mail in Verzonden items, zet de regel op verstuurd met datum. Kijk in dezelfde zoekslag in de inbox naar antwoorden. Een sollicitatie via een webformulier staat niet in Verzonden: zoek in de inbox naar een bevestiging van het domein van de werkgever, en vraag het anders aan de gebruiker.
- **Afspraken in de agenda** (alleen als het profiel dat toestaat): bevestigt een werkgever een afspraak met vaste datum en tijd, controleer dan eerst of hij al in de agenda staat, en maak hem anders aan: onderwerp met organisatie, functie en code, adres als locatie, contactpersoon en praktische punten in de notitie. **Voeg nooit deelnemers toe** (dan gaat er een uitnodiging naar de werkgever) en zet geen online vergadering aan. Een uitnodiging die nog om een keuze vraagt, een verzetting of een afzegging: niets aanpassen, alleen melden.
- Verstuur nooit iets en reageer nooit op een mail.

## Handoff na elke ronde

Sluit elke ronde af met een handoff-blok bovenaan `Rondelog.md`, direct onder de Bronstand, met datum en rondenummer, en vat hem in de chat samen in een paar regels. In de handoff staat:

- **Wat er is afgelopen:** welke bronnen, met welke zoektermen en filters, en hoeveel vacatures er per bron uit kwamen.
- **Wat niet lukte en waarom:** een bron die niet laadde, een gewijzigde URL, een login, een vacature die alleen als pdf bestond.
- **Wat is aangenomen:** een reistijd die niet is geklokt, een salaris uit een aggregator.
- **Verwachte tegenover werkelijke opbrengst**, en of een tekort aan de bronnen, het profiel of de markt ligt.
- **Wat is overgeslagen en waarom:** niet aan de beurt, doorgeschoven wegens budget, of mislukte oogst.
- **Blijft liggen:** treffers die gevonden maar niet geopend zijn, en zoektermen die niet gedraaid zijn. Die komen de volgende ronde als eerste.
- **Zoektermvoorstel, alleen als er aanleiding is:** kwam er een functienaam langs die geen bestaande zoekterm vond? Stel hooguit vijf termen voor, elk met de vacature die de aanleiding was. Voeg een term pas na akkoord van de gebruiker toe aan het profiel.

Houd het eerlijk en kort. Een ronde zonder treffers is een geldige uitkomst; verzin geen kansen om de lijst te vullen.

## Externe middelen

- **Indeed-connector** (claude.ai-connector, `search_jobs` en `get_job_details`), als die aangesloten is. Werkt voor Nederland met `country_code: "NL"` en een plaatsnaam. **Korte zoektermen werken, lange niet.** De relevantie is zwak: gebruik hem als extra net, niet als hoofdbron, en lees elke treffer net zo volledig als de rest.
  - **Budget: hooguit 25 aanroepen per dag**, zoeken en openen samen, over alle rondes die dag. Daarboven weigert de connector de rest van de dag. Plan de ronde vooraf: ongeveer 16 zoekopdrachten en 8 keer openen. Bundel plaatsen (een provincie in plaats van vier steden).
  - **Nul treffers op een specifieke term in één stad is normaal.** Probeer die term een volgende ronde met de provincie als plaats, in plaats van meteen meer aanroepen te besteden.
  - **Bij de snelheidslimiet meteen stoppen.** Eén herkansing na de opgegeven wachttijd; lukt die niet, die dag niets meer proberen. Schrijf wat open staat onder "Blijft liggen".
  - **Gebruik geen browser als vervanging:** indeed.com toont een Cloudflare-controle, en daar ga je niet omheen.
- **Ingebouwde browser** (Claude-desktopapp) of Claude in Chrome: voor sites die alleen in een browser laden. Gebruik JavaScript voor gerichte extractie. Sluit cookiemeldingen met de meest privacyvriendelijke keuze. Vraagt een site een login, toestemming of een CAPTCHA: stop en laat dat aan de gebruiker.
- **WebFetch, curl of Python:** voor sites die zonder browser te lezen zijn (vaak sneller en goedkoper).
- **markitdown via uv:** voor functieprofielen die als pdf of Word-bijlage hangen. Download de bijlage naar een tijdelijke map en zet hem om met `uvx --from "markitdown[pdf,docx]" markitdown "<bestand>"`. Er draait dan geen server; uv haalt markitdown alleen op als het nodig is. Doet geen OCR: een gescande pdf geeft geen tekst. Zonder uv: een pdf-skill of de Read-tool, als die er is.

## Grenzen

- Nooit solliciteren, mailen, op mails reageren of formulieren versturen. Alleen zoeken, lezen, beoordelen en vastleggen.
- Nergens inloggen en geen CAPTCHA's of botcontroles omzeilen. Meld het als een bron een login vraagt.
- Geen persoonsgegevens van de gebruiker in URL's of zoekopdrachten naar externe diensten, behalve de woonplaats als zoeklocatie.
- Tokens sparen: gerichte extractie, lage `max_chars`, geen screenshots van vacaturepagina's en geen volledige paginatekst in de context.
