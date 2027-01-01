"""Stellt feste Aufgaben und zaehlt: Inhalt richtig? Format eingehalten?"""
import json
import re
import sys
import urllib.request

URL = "http://172.16.0.233:8080/v1/chat/completions"
SCHEMA = {
    "type": "object",
    "properties": {"antwort": {"type": "string"}},
    "required": ["antwort"],
}

name = sys.argv[1]
als_json = "--json" in sys.argv
text = open("betriebsbuch.txt").read()
aufgaben = json.load(open("aufgaben.json"))
falsch = []
format_ok = 0

for nummer, aufgabe in enumerate(aufgaben, start=1):
    anfrage = {
        "model": "qwen3-0.6b",
        "temperature": 0,
        "max_tokens": 48,
        "messages": [{"role": "user", "content": text + "\n" + aufgabe["frage"]}],
    }
    if als_json:
        anfrage["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": "antwort", "schema": SCHEMA},
        }
    daten = json.dumps(anfrage).encode()
    kopf = {"Content-Type": "application/json"}
    with urllib.request.urlopen(urllib.request.Request(URL, daten, kopf)) as antwort:
        ist = json.load(antwort)["choices"][0]["message"]["content"]
    if als_json:
        try:
            ist = json.loads(ist)["antwort"]
        except ValueError:
            pass
    ist = ist.strip()
    soll = aufgabe["soll"]
    if ist == soll:
        format_ok += 1
    # Steht die Loesung als eigene Zahl oder als Wort in der Antwort?
    if not re.search(rf"(?<![\d:]){re.escape(soll)}(?![\d:])", ist):
        falsch.append(nummer)
        print(f"{nummer:2} soll {soll!r}, ist {ist[:60]!r}")

print(f"{name}: Inhalt {len(aufgaben) - len(falsch)} von {len(aufgaben)}, "
      f"Format {format_ok} von {len(aufgaben)}, falsch: {falsch}")
