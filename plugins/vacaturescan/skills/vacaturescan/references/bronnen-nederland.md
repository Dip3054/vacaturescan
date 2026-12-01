# Nederlandse vacaturebronnen: wat werkt en hoe

Ervaringskennis uit een paar maanden dagelijkse scans (najaar 2026). Sites veranderen: klopt iets niet meer, meld het in de handoff en pas de opmerking in de Bronstand aan. Kies bij de setup alleen de bronnen die bij het vak en de regio van de gebruiker passen.

Legenda: **[landelijk]**, **[regio: ...]**, **[zorg]**, **[overheid]**, **[browser]** = laadt alleen in een browser, **[fetch]** = te lezen met curl, Python of `fetch`.

## Algemene technieken

- **Gerichte extractie:** haal per bron alleen titel, organisatie, plaats, uren, datum en id op. In een browser: JavaScript dat de kaarten uitleest, bijvoorbeeld `[...document.querySelectorAll('a[href*="/vacature"]')].map(a => ...)`.
- **Probeer eerst zonder browser.** Veel werkgeverssites geven hun lijst gewoon terug aan curl of Python urllib. Lukt dat niet (lege lijst, alleen een JavaScript-skelet), gebruik dan de browser.
- **Paginering via knoppen** ("Laad meer", "Volgende"): klik in JavaScript tot het aantal links niet meer groeit. Verdeel lange lijsten over meerdere aanroepen.
- **Verborgen API's:** veel sites halen hun vacatures uit een JSON-endpoint. Kijk naar de netwerkverzoeken; zo'n endpoint is vaak de snelste en schoonste bron.
- **Landingspagina is geen lijst.** De "werken bij"-pagina op de hoofdsite van een werkgever linkt vaak door naar een apart domein (`werkenbij<naam>.nl`), waar de echte lijst staat. Gebruik die URL. Vindt urllib 0 vacaturelinks op een pagina die wel laadt, dan wordt de lijst waarschijnlijk in de browser opgebouwd: probeer de browser voordat je de bron afschrijft.
- **Redirectlussen** zijn meestal een kapotte link in het CMS, geen botblokkade. Probeer een dieper pad (zoals `/vacatures/vacatures`).
- **Cookiemeldingen:** kies alleen functionele cookies. Let op: bij sommige sites wist dat de filterstand; navigeer daarna opnieuw.

## Landelijke en overheidsbronnen

| Bron | Hoe | Let op |
|---|---|---|
| **Werken voor Nederland** [landelijk] [overheid] [fetch] | Zoekparameter is `term`. Snelst via `https://www.werkenvoornederland.nl/vacatures?_hn:type=resource&_hn:ref=r46_r1_r4&_hn:rid=vacancy-results&term=X&pagina=N`, met curl of Python urllib (geen browser nodig, getest 01-12-2026) of met `fetch` vanaf een geopende WvN-pagina: geeft de resultaat-HTML, 10 per pagina, met titel, organisatie, plaats, schaal, niveau en sluitdatum. | Rijksvacatures staan vaak maar 2-3 weken open: elke ronde. Het afstandsfilter laat zich niet via de URL zetten; filter zelf op plaats. De schaal op de kaart is de snelste eerste poort. Zoekt in de hele tekst: brede termen ("adviseur", "innovatie") geven ruis, gebruik samengestelde termen. Defensie herken je aan `DEF-`, `KL-`, `KM-`, `KLU-`, `KMAR-` in de URL, de Tweede Kamer aan `TK-`. Rijkstraineeships staan hier ook. |
| **Nationale Vacaturebank** [landelijk] [browser] | `/vacature/zoeken?sort=date&location=<plaats>&distance=20`; scroll in JavaScript tot het aantal links naar `/vacature/` niet meer groeit (30 per keer). | Achter de cookiemelding van DPG Media (curl krijgt een redirect naar de privacypagina) en de browser vraagt vaak toestemming per actie: **alleen draaien als de gebruiker erbij is**, niet in een geplande ronde. `?page=` en `fetch` werken niet. Gebruik nooit `/plaats/noorden`: dat is het dorp Noorden in Zuid-Holland. Het salaris is vaak een schatting van de site zelf; zeg dat erbij. |
| **Indeed** [landelijk] | Via de Indeed-connector (zie SKILL.md). Korte termen, plaats of provincie. | Niet via de browser (Cloudflare). Veel bureaus zonder opdrachtgever: pas de regel "herleidbare werkgever" toe. |
| **LinkedIn** | Alleen als de gebruiker zelf inlogt en aanbevolen vacatures plakt. | De klassieke zoekfunctie leverde weinig op; de aanbevelingen op de eigen vacaturepagina wel. Nooit namens de gebruiker inloggen. |

## Regionale bronnen

| Bron | Hoe | Let op |
|---|---|---|
| **Noorderlink** [regio: Groningen, Friesland, Drenthe] [fetch] | `https://noorderlink.nl/vacatures?workfields=7` (ICT) of `?educations=5` (alle hbo); pagineren met `&page=N`. | Beste opbrengst in Noord-Nederland. **De detailpagina toont de vacaturetekst niet: haal die uit `/api/vacancies/ID`** (`text_blocks`, `contacts`). `q=` wordt genegeerd; filter-ids staan op `/api/vacancies/filter-options`. Vacature-id is een goede ontdubbelsleutel. |
| **BanenrijkNoord** [regio: Noord] | `https://www.banenrijknoord.nl/vacatures/<categorie>` (bv. `ict`, `zorg-welzijn`); detail `/vacature/slug-ID`. | Vacaturesite van de regionale kranten; grotendeels dezelfde set als Noorderlink, met een paar extra's. Om de twee weken. |
| **Werken in Friesland** [regio: Friesland] [overheid] [fetch] | `https://www.werkeninfriesland.nl/vacatures`, 24 per pagina; detail leest goed via WebFetch. | Collectief van Friese gemeenten, provincie, veiligheidsregio en enkele uitvoeringsdiensten. Heeft ook een traineeprogramma. |
| **WRK.frl** [regio: Friesland] [fetch] | `https://www.wrk.frl/werken-in-friesland/vacatures/pagina/N/`, 12 per pagina; kaarten zijn `article.card-vacancy-badge`, titel in `h3`. | Vooral Fries mkb dat elders niet staat. Veel plaatsingen zijn maanden oud: controleer op de eigen site of de vacature nog open is. Ontdubbelen via de URL-slugs. Een Groningse of Drentse tegenhanger bestaat niet (getest). |

## Zorg en welzijn

De RegioPlus-platforms delen veel software; de wegwijzer staat op `ontdekdezorg.nu/vacatures`.

| Bron | Hoe | Let op |
|---|---|---|
| **ZorgpleinNoord** [zorg] [regio: Noord] | Functiegroep ICT of staf. | Weinig aanbod, snel gecontroleerd. Bron achter ggznoord.nl. |
| **ZorgSelect** [zorg] [regio: Oost] [browser] | Filter op functie met `job[]`, niet op `query=`. | Kaarten worden in de browser opgebouwd; `fetch` werkt niet. Het detailpaneel toont alleen de bovenste kaart. Cookiebanner weigeren wist de filters. |
| **Jouwzorgbaan.nl** [zorg] [regio: Utrecht] [fetch] | Categorie-URL `/vacatures/functiecategorieen/vacatures-ict-automatisering`, paginering `/page/N`. | Toont per vacature `Opleidingsniveau` en onderscheidt "hbo / associate degree" van "bachelor": daar is de opleidingspoort vooraf leesbaar. Querystring-filters worden genegeerd; gebruik de categorie. |
| **komwerkeninzorgenwelzijn.nl** [zorg] [regio: Noord-Holland] [fetch] | Zelfde software en URL-opbouw als Jouwzorgbaan. | Het opleidingsveld is maar half betrouwbaar. |
| **werkeninzorgenwelzijn.nl** [zorg] [regio: Gelderland] [fetch] | `/functiecategorie/vacatures-ict-automatisering`. | Het opleidingsfilter kent geen Ad. |
| **BrabantZorg.net** [zorg] [regio: Brabant] | `/vacatures/functiecategorie/ict-automatisering/`. | Werkgevers vullen het opleidingsveld zelf in, en dat gaat vaak mis. |
| **werkeninderotterdamsezorg.nl** [zorg] [regio: Rotterdam] | `/functiecategorieen/vacatures-ict-automatisering`. | |
| **Medische banenbank, Skipr** [zorg] [landelijk] | Zoek op functienaam. | Tonen grotendeels dezelfde landelijke set. |

**Werkgevers en platforms in zorg-IT die starters zoeken** (om de twee weken): ChipSoft (`chipsoft.com/nl-nl/werken-bij/vacatures/`, Young Professionals zonder jaren-eis), Ztorm (traineeship vernieuwing zorg), implementatiebureaus voor zorgsoftware (zoals Quint, Bij Ons Advies), zorgdata-organisaties (Vektis, Nictiz).

## Werkgeverssites met bekende eigenaardigheden (Noord-Nederland, zorg)

- **UMCG:** `fetch` op `/vacatures?delta=20&start=N`; codes in de links zijn hoofdletterongevoelig en lopen op, dus geschikt als ontdubbelsleutel.
- **Martini (Groningen):** `https://www.werkenbijmartiniziekenhuis.nl/vacatures`; 5 per pagina, paginering met knoppen.
- **Treant:** gebruik `https://www.treant.nl/werken-leren/vacatures/vacatures` (dubbel "vacatures"); het kortere adres loopt in een redirectlus. Haal alles op met `?page=N&loadmore=1`, werkt met curl.
- **Isala (Zwolle):** `https://www.isalawerkt.nl/vacatures`, alleen in de browser, paginering via de knop "Volgende".
- **Ommelander:** `https://www.ommelanderziekenhuis.nl/werken-bij/vacatures/`, alleen in de browser.
- **Nij Smellinghe:** `nijsmellinghe.nl/werken-en-leren/vacatures`, werkt met curl.
- **Noorderbreedte:** `https://www.werkenbijnoorderbreedte.nl/vacatures` ("Laad meer").
- **Patyna:** `https://www.patyna.nl/vacatures/` ("Toon meer vacatures").
- **Kleine organisaties** staan vaak niet op de boards maar wel op hun eigen site. Controleer één keer; wie geen eigen lijst heeft, valt af als bron.

## Getest en afgevallen

- zorgvoorhetnoorden.nl (alleen verpleegkundige en klinische functies), zorgictbanen.nl (verouderd), gemeentebanen.nl, magnet.me (voor zorg vooral Randstad), traineeshipsoverzicht.nl (laadt niet), datajobs.nl en werkenbijhogescholen.nl (403).
- wurk.frl (vooral uitzendbureaus in productie en logistiek), werkenaanhetnoorden.nl (detacheerder, opdrachtgever vaak niet genoemd), vacaturebank-groningen/-drenthe/-friesland.nl (techniek en uitzend), werkingroningen.nl en werkindrenthe.nl (leeg), makeitinthenorth.nl (Engelstalig, vooral stages en engineering).
- ZipRecruiter en Dice: op de Verenigde Staten gericht.
