"""Catch drift between the KiCad Bridge header exports and firmware pin assignments."""
import csv
import re
from pathlib import Path

board = Path("src/board.h").read_text()
with open("../Electronics/Bridge/Pins.csv") as src:
    schematic = {}
    for row in csv.DictReader(src):
        if row["Reference"] not in ("J1", "J2") or row["Net"] == "-":
            continue
        match = re.fullmatch(r"(?:IO|VP|VN)(\d+)", row["Function"])
        if match:
            schematic[row["Net"]] = int(match.group(1))
for name, nets in {
    "stepA": ["STEP_A"], "dirA": ["DIR_A"], "stepB": ["STEP_B"], "dirB": ["DIR_B"],
    "enableN": ["EN_L"], "magnet": ["MAG"], "rgb": ["RGB"], "stopNCLoop": ["SDA"],
    "limit": ["HOME_X", "HOME_Y"], "sense": ["RD_A", "RD_B", "RD_C", "RD_D"],
    "selectPin": ["S0", "S1", "S2", "S3"],
}.items():
    value = re.search(r"\b"+name+r"(?:\[\d\])?\s*=\s*(\{[^}]+\}|\d+)", board)[1]
    assert list(map(int,re.findall(r"\d+",value))) == [schematic[n] for n in nets], name
print("PASS 18 Bridge GPIO connections match KiCad Pins.csv")
