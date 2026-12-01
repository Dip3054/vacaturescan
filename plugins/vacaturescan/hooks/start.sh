#!/usr/bin/env sh
# Draait bij de start van een sessie. Kijkt alleen of de configuratie van de
# vacaturescan bestaat. Bestaat die, dan doet het script niets. Bestaat die niet,
# dan krijgt Claude één regel context mee. Leest niets anders, schrijft niets en
# maakt geen netwerkverbinding.
config="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/vacaturescan-config.md"
if [ ! -f "$config" ]; then
  echo "De plugin vacaturescan is geinstalleerd maar nog niet ingesteld. Begint de gebruiker over vacatures of werk zoeken, wijs dan op /vacaturescan:setup. Breng het anders niet ter sprake."
fi
exit 0
