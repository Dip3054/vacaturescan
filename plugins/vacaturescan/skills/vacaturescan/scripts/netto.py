# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Schat het netto maandloon bij een bruto maandsalaris, voor de vacaturescan (Nederland).

  python netto.py 3496 5535              # bruto bij 36 uur, fulltime
  python netto.py 3496 5535 --uren 32    # zelfde schaal, omgerekend naar 32 uur
  python netto.py 3496 5535 --uren 32 --fulltime 38

Benadering, geen loonstrook. Aannames, bewust gemiddeld:
- Tarieven en heffingskortingen box 1 van 2025 (onder de AOW-leeftijd).
  2026 wijkt daar een paar procent van af; voor een vergelijking tussen
  vacatures maakt dat niet uit.
- Pensioenpremie werknemer 7% van het bruto (ABP en PFZW zitten daar rond).
- 8% vakantiegeld telt mee voor het tarief, maar niet in het maandbedrag.
  Een eindejaarsuitkering, IKB of 13e maand komt er nog bovenop.
- Geen toeslagen, geen partner, geen andere inkomsten.
"""
import argparse

SCHIJVEN = [(38441, 0.3582), (76817, 0.3748), (float("inf"), 0.4950)]


def belasting(jaar):
    t, onder = 0.0, 0.0
    for grens, tarief in SCHIJVEN:
        if jaar > onder:
            t += (min(jaar, grens) - onder) * tarief
        onder = grens
    return t


def algemene_heffingskorting(jaar):
    if jaar <= 28406:
        return 3068.0
    return max(0.0, 3068 - 0.06337 * (jaar - 28406))


def arbeidskorting(jaar):
    if jaar <= 12169:
        return 0.08053 * jaar
    if jaar <= 26288:
        return 980 + 0.30030 * (jaar - 12169)
    if jaar <= 43071:
        return 5220 + 0.02258 * (jaar - 26288)
    return max(0.0, 5599 - 0.0651 * (jaar - 43071))


def netto_maand(bruto_maand, pensioen=0.07):
    jaar = bruto_maand * 12 * 1.08              # met vakantiegeld
    pensioen_jaar = jaar * pensioen
    belastbaar = jaar - pensioen_jaar
    heffing = max(0.0, belasting(belastbaar) - algemene_heffingskorting(belastbaar) - arbeidskorting(belastbaar))
    netto_jaar = jaar - pensioen_jaar - heffing
    return netto_jaar / 1.08 / 12              # maandbedrag zonder vakantiegeld


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("bruto", type=float, nargs="+", help="bruto maandsalaris bij fulltime, één of twee bedragen (min en max)")
    p.add_argument("--uren", type=float, help="uren per week van de functie")
    p.add_argument("--fulltime", type=float, default=36, help="fulltime-uren waarop het bruto is opgegeven (standaard 36)")
    a = p.parse_args()
    factor = (a.uren / a.fulltime) if a.uren else 1.0
    uit = []
    for b in a.bruto:
        bm = b * factor
        uit.append(f"bruto €{bm:,.0f} → netto ca. €{round(netto_maand(bm), -1):,.0f}".replace(",", "."))
    print(" | ".join(uit) + (f"  (omgerekend naar {a.uren:g} uur)" if a.uren else ""))
