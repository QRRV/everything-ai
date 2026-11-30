# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/dutch-municipalities-2025.csv: the 32 Dutch municipalities with more than 100,000 inhabitants on
1 January 2025, with their number of inhabitants from Statistics Netherlands (CBS) and four yes-or-no cues. The lesson
cog-fast-frugal uses it to ask which of two municipalities has more inhabitants, as Gigerenzer and Goldstein (1996)
asked it of the German cities.

The numbers come from the CBS StatLine table 03759ned, "Bevolking op 1 januari en gemiddeld; geslacht, leeftijd en
regio", through its OData API, downloaded on 30 November 2026 (the table was last changed on 23 June 2026). CBS
publishes its content under CC BY 4.0, with CBS named as the source. Save the answers of these two requests in a folder,
as data2025.json and regios.json:

    https://opendata.cbs.nl/ODataApi/odata/03759ned/TypedDataSet?$filter=Geslacht eq 'T001038' and Leeftijd eq '10000'
        and BurgerlijkeStaat eq 'T001019' and Perioden eq '2025JJ00'&$select=RegioS,BevolkingOp1Januari_1
    https://opendata.cbs.nl/ODataApi/odata/03759ned/RegioS?$select=Key,Title

(all sexes, all ages, every marital status, 1 January 2025) and run, from the course folder:

    uv run python data/tools/make_dutch_municipalities.py <folder>

The cues are the course's own, each 1 for yes and 0 for no:
- national_capital: Amsterdam, the capital of the Netherlands;
- eredivisie: the municipality of a club of the Eredivisie in the season 2024-25, by the locations in the table of
  clubs of the English Wikipedia article "2024–25 Eredivisie" (read on 30 November 2026); Sittard, Heerenveen, Almelo
  and Waalwijk are below 100,000;
- university: the seat of one of the 14 universities of Universiteiten van Nederland (UNL); the seats of Wageningen
  University & Research and the Open Universiteit, Wageningen and Heerlen, are below 100,000;
- provincial_capital: the capital of a province; Assen, Lelystad and Middelburg are below 100,000, and Amsterdam is
  not one (Haarlem is the capital of Noord-Holland).
The columns: municipality (the name CBS gives, without "(gemeente)"), code (the CBS code), population, and the four
cues, in the order of their validity; the rows go from the most inhabitants to the fewest.
"""
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

from everything_ai import paths

SHA256 = {"data2025.json": "5270e3ca8396f7e49df2614e914b47a6157293ed276c9b344b71f00f03fcf9a0",
          "regios.json": "7dffc9c06e0ca1ba14b334b4a436f806bb184510756cfcd3d3dcebf0a3234a60"}
CUES = {
    "national_capital": {"GM0363"},
    "eredivisie": {"GM0363", "GM0599", "GM0344", "GM0772", "GM0014", "GM0855", "GM0034", "GM0268", "GM0758",
                   "GM0153", "GM0193", "GM0361", "GM0150"},
    "university": {"GM0363", "GM0599", "GM0344", "GM0772", "GM0014", "GM0855", "GM0268", "GM0153", "GM0546",
                   "GM0935", "GM0503"},
    "provincial_capital": {"GM0518", "GM0344", "GM0014", "GM0202", "GM0392", "GM0796", "GM0193", "GM0080",
                           "GM0935"},
}


def main(folder: str) -> None:
    files = {}
    for name, sha in SHA256.items():
        data = (Path(folder) / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == sha, name
        files[name] = json.loads(data)["value"]
    names = {r["Key"].strip(): r["Title"] for r in files["regios.json"]}
    rows = []
    for r in files["data2025.json"]:
        code, people = r["RegioS"].strip(), r["BevolkingOp1Januari_1"]
        if code.startswith("GM") and people is not None and people > 100_000:
            rows.append([names[code].removesuffix(" (gemeente)"), code, people]
                        + [int(code in s) for s in CUES.values()])
    rows.sort(key=lambda row: -row[2])
    assert len(rows) == 32 and all(c in {row[1] for row in rows} for s in CUES.values() for c in s)
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(["municipality", "code", "population", *CUES])
    writer.writerows(rows)
    out = paths.ROOT / "data" / "dutch-municipalities-2025.csv"
    out.write_text(text.getvalue(), encoding="utf-8")
    print(len(rows), "municipalities,", sum(row[2] for row in rows), "inhabitants")
    print(out, out.stat().st_size, "bytes", hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
