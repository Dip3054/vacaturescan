# Vacaturescan voor Claude Code

Een plugin voor Claude Code die voor je op zoek gaat naar vacatures. Hij loopt vacaturesites en de eigen sites van werkgevers af, leest elke vacature helemaal, beoordeelt hem op jouw situatie en houdt bij wat hij al gezien heeft. Per ronde krijg je alleen wat nieuw is, met een eerlijk oordeel erbij.

Gemaakt voor de Nederlandse arbeidsmarkt (bronnen, reistijd via NS en 9292, netto-schatting met Nederlandse belasting). Werkt voor elk vak: wat je zoekt, stel je in bij de eerste setup.

## Wat hij doet

- **Leest vacatures helemaal**, niet alleen de titel.
- **Scheidt eisen en pluspunten.** "Ervaring is een pre" is geen eis.
- **Leest de opleidingseis letterlijk.** "Hbo werk- en denkniveau" is geen diplomaeis; een associate degree is een afgeronde hbo-opleiding.
- **Rekent reistijd uit** in plaats van kilometers, en rangschikt daarop.
- **Schat het netto maandloon** bij elke vacature met een salaris.
- **Geeft elke vacature een code** (V001, V002, ...) zodat je er later naar kunt vragen.
- **Onthoudt wat hij zag** in een register, en houdt per bron bij wanneer die voor het laatst is nagelopen.
- **Sluit elke ronde af met een verslag:** wat lukte, wat niet, en waarom.
- Optioneel: een **overzichtspagina**, een **geplande ronde** op werkdagen, en een **koppeling met je mail** om te zien of een sollicitatie verstuurd is.

Wat hij **nooit** doet: solliciteren, mailen, formulieren invullen of ergens inloggen. Sollicitatiebrieven schrijft hij ook niet.

## Wat je nodig hebt

- **Claude Code**, het liefst in de Claude-desktopapp (ingebouwde browser, overzichtspagina, geplande taken). De CLI werkt ook.
- **uv** (aanbevolen), voor de netto-schatting en om een cv of functieprofiel in pdf of Word te lezen. uv haalt zelf Python op; je hoeft Python niet te installeren. Installeren op Windows:

  ```powershell
  winget install --id=astral-sh.uv -e
  ```

  Op macOS of Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`. Zie docs.astral.sh/uv. De eerste keer dat een pdf wordt omgezet, downloadt uv ongeveer 60 MB; daarna gaat het direct.
- Optioneel: de **Indeed-connector** (op claude.ai onder Settings > Connectors), een **mailconnector** (Outlook of Gmail) en **Claude in Chrome**.

De setup kijkt zelf wat er is en past zich daarop aan. Zonder uv werkt de scan ook, alleen zonder netto-schatting en zonder pdf-omzetting.

## Installeren

In Claude Code:

```
/plugin marketplace add <github-gebruiker>/<repo>
/plugin install vacaturescan@vacaturescan
```

Start daarna een nieuwe sessie.

## De eerste keer

```
/vacaturescan:setup
```

Claude loopt in een gesprek van ongeveer twintig minuten met je door: wat er beschikbaar is, waar je woont en hoe lang je wilt reizen, je opleiding en ervaring (hij kan je cv lezen; jij bevestigt de vaardigheden), wat je zoekt en wat juist niet, en een voorstel voor zoektermen, harde eisen, valkuilen, werkgevers en bronnen. Daarna maakt hij je bestanden aan en test hij elke bron één keer.

Daarna:

- **`/vacaturescan:ronde`** of **"doe een vacaturescan"** draait een ronde;
- **"pas mijn zoekprofiel aan: geen detachering meer"** past je regels aan;
- **"past V012 bij mij?"** voor losse vragen.

## Wat de plugin op je computer doet

Zodat je kunt controleren wat je installeert:

- **Eén hook** (`hooks/start.sh`), bij de start van een sessie. Hij kijkt alleen of `~/.claude/vacaturescan-config.md` bestaat. Zo niet, dan krijgt Claude één regel mee dat de setup nog moet gebeuren. Hij schrijft niets en maakt geen netwerkverbinding.
- **Geen meegeleverde MCP-servers.** markitdown en het netto-script draaien alleen als ze nodig zijn, via `uvx` en `uv run`, en stoppen daarna.
- **Twee slash-commando's:** `/vacaturescan:setup` en `/vacaturescan:ronde`.

## Waar je gegevens staan

| Bestand | Inhoud |
|---|---|
| `~/.claude/vacaturescan-config.md` | Waar je datamap staat en welke koppelingen aan staan |
| `<datamap>/Zoekprofiel.md` | Jouw regels: wat je zoekt, reisgrens, uitsluitingen, zoektermen. Mag je zelf bewerken. |
| `<datamap>/Vacature-register.md` | Elke gelezen vacature met code en oordeel |
| `<datamap>/Rondelog.md` | Bronstand en een verslag per ronde |
| `<datamap>/Sollicitaties.md` | Waar je solliciteert (optioneel) |

Alles blijft lokaal op je eigen computer, buiten de pluginmap, dus een update van de plugin raakt je gegevens niet.

## Tips

- **Het zoekprofiel groeit.** Zeg na elke ronde wat je niet wilde zien; de skill schrijft dat in je profiel.
- **Bel als het mag.** Staat er een contactpersoon met telefoonnummer bij een vacature waar je twijfelt, dan adviseert de skill eerst te bellen.
- **Indeed heeft een daglimiet** van ongeveer 25 aanroepen. Draai dus niet vijf rondes op een dag.
- **Een ronde zonder treffers is normaal.** De skill verzint niets om de lijst te vullen.
- **Sites veranderen.** Werkt een bron niet meer, dan meldt de skill dat. In `skills/vacaturescan/references/bronnen-nederland.md` staat wat er bij het maken werkte.

De netto-schatting is een benadering (geen toeslagen, 7% pensioenpremie, tarieven 2025) en geen loonstrook.
