# Sjabloon voor de geplande scan

Gebruikt door de setup als de gebruiker een automatische ronde wil. Maak de taak aan met de tool voor geplande taken die in de omgeving beschikbaar is (in de Claude-desktopapp: `create_scheduled_task`). Vul `{{DATAMAP}}` en `{{NAAM}}` in. Een geplande taak in de cloud werkt meestal niet, omdat de datamap en de browser lokaal zijn.

Kies bij voorkeur werkdagen om 8:00 en laat gemiste runs inhalen. Het slotbestand hieronder voorkomt dat er op één dag twee rondes draaien (die delen dan bijvoorbeeld het Indeed-budget).

---

**Stap 0: is het een werkdag, en is er vandaag al een ronde geweest?**
Bepaal de datum en de weekdag van vandaag (lokale tijd, JJJJ-MM-DD).
- **Zaterdag of zondag:** stop direct. Gebruik geen tools en antwoord alleen: "Vacaturescan draait niet in het weekend."
- **Werkdag:** kijk of `{{DATAMAP}}/Scanruns/vacaturescan-JJJJ-MM-DD.txt` bestaat.
  - **Bestaat het:** stop direct en antwoord alleen: "Vacaturescan is vandaag al gedraaid."
  - **Bestaat het niet:** schrijf het meteen, met de starttijd als inhoud. Ga daarna door.

Draai een ronde van de vacaturescan voor {{NAAM}}. Laad daarvoor de skill `vacaturescan` (als plugin: `vacaturescan:vacaturescan`) en volg die precies: lees de configuratie, het zoekprofiel, de Bronstand en het register; loop alleen de bronnen af die volgens de cadans aan de beurt zijn; lees elke kandidaat helemaal; beoordeel, geef codes, werk register, Bronstand, handoff en (als die aan staat) de scanpagina bij.

Bronnen die alleen werken als de gebruiker erbij is (een login, een toestemmingsvraag, een cookiemelding die niet te weigeren is) sla je over en noem je in de handoff.

Grenzen: nooit solliciteren, mailen, op mails reageren, formulieren versturen of inloggen. Een ronde zonder nieuwe treffers is een geldige uitkomst; verzin niets.

Sluit af met een korte samenvatting: wat nieuw is, wat van status veranderde en wat {{NAAM}} moet doen, met bij elke vacature de code. Is er niets nieuws, zeg dat in één zin.
