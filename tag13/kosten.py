"""Rechnet aus Annahmen und Messwerten: Auslastung, Server, Kosten je Anfrage."""
import json
import math
import sys

a = json.load(open("annahmen.json"))
nachfrage = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
hebel = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0

stunden = [n * nachfrage for n in a["anfragen_je_stunde"]]
je_server = a["kapazitaet_je_s"] * 3600 * hebel
anfragen = sum(stunden)

fest = math.ceil(max(stunden) / je_server)
mitlaufend = sum(max(1, math.ceil(n / je_server)) for n in stunden)

print(f"Anfragen am Tag:        {anfragen:.0f}, stärkste Stunde {max(stunden):.0f}")
print(f"ein Server schafft:     {je_server:.0f} in der Stunde")
for name, server_stunden in (("feste Zahl", fest * 24), ("mitlaufend", mitlaufend)):
    kosten = server_stunden * a["preis_je_stunde"]
    auslastung = anfragen / (server_stunden * je_server)
    puenktlich = anfragen * a["anteil_im_ziel"]
    print(f"{name}: {server_stunden:3} Serverstunden, {kosten:5.2f} Euro am Tag, "
          f"Auslastung {auslastung:4.0%}, "
          f"{kosten / puenktlich * 1000:.2f} Euro je 1000 pünktliche Anfragen")
