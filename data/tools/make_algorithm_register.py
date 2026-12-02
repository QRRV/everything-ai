# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/algorithm-register-2026-12-02.csv: every algorithm description in the Dutch Algorithm Register
(Algoritmeregister, algoritmes.overheid.nl) on 2 December 2026, without its texts: for each description its name, its
organization, the kind of organization, its publication category, its status, the day its current version was
published, and for six fields whether the organization filled them in. The lesson law-algorithm-register counts what
is in the register, and what is missing from it.

The register's own download of all current descriptions, as CSV, from

    https://algoritmes.overheid.nl/api/downloads/NLD?filetype=csv

(the "Download" button on the page "Algoritmes"), saved on 2 December 2026 as "Algoritmebeschrijvingen 20261202.csv",
1,683 rows and 31 columns. The Ministry of the Interior (BZK) makes the data that organizations submit available under
CC0 (Handreiking Algoritmeregister, May 2025, section 6.5). Save the download in a folder as register.csv and run, from
the course folder:

    uv run python data/tools/make_algorithm_register.py <folder>

The columns:
- id: algorithm_id of the register; name and organization as the register gives them; org_id of the register;
- kind: the course's grouping by the first letters of org_id: gm a municipality, pv a province, ws a water board,
  so a joint body of other governments (such as an environmental service or a regional health service), mnre a
  ministry, zb an independent administrative body (zbo), and every other id, such as oorg or a number, other;
- category: publication_category in the course's words: "high-risk AI" (Hoog-risico AI-systeem), "impactful"
  (Impactvolle algoritmes), "other" (Overige algoritmes);
- status: "in use" (In gebruik), "in development" (In ontwikkeling), "out of use" (Buiten gebruik);
- published: the day of publication_dt, the publication of the current version;
- lawful_basis (lawful_basis or its list lawful_basis_grouping), impact_assessment (impacttoetsen or
  impacttoetsen_grouping), risks, human_oversight (human_intervention), data_sources (source_data or
  source_data_grouping) and provider: 1 when the field, or its list, holds any text, 0 when both are empty. A filled
  field can still say little, such as "n.v.t.".
The rows are sorted by organization, name and id. The texts of the descriptions, the contact addresses and the links
are left out.
"""
import csv
import hashlib
import io
import re
import sys
from pathlib import Path

from everything_ai import paths

SHA256 = "f97894821f8b5ec8506260b4ae8c93a1ec9cd0b119949140963d49afd2da747d"
KINDS = {"gm": "municipality", "pv": "province", "ws": "water board", "so": "joint body", "mnre": "ministry",
         "zb": "independent body"}
CATEGORIES = {"Hoog-risico AI-systeem": "high-risk AI", "Impactvolle algoritmes": "impactful",
              "Overige algoritmes": "other"}
STATUSES = {"In gebruik": "in use", "In ontwikkeling": "in development", "Buiten gebruik": "out of use"}
FIELDS = {"lawful_basis": ("lawful_basis", "lawful_basis_grouping"),
          "impact_assessment": ("impacttoetsen", "impacttoetsen_grouping"), "risks": ("risks",),
          "human_oversight": ("human_intervention",), "data_sources": ("source_data", "source_data_grouping"),
          "provider": ("provider",)}


def main(folder: str) -> None:
    data = (Path(folder) / "register.csv").read_bytes()
    assert hashlib.sha256(data).hexdigest() == SHA256
    rows = []
    for r in csv.DictReader(io.StringIO(data.decode("utf-8-sig"))):
        prefix = re.match(r"[a-z]*", r["org_id"]).group(0)
        rows.append([r["algorithm_id"], r["name"].strip(), r["organization"].strip(), r["org_id"],
                     KINDS.get(prefix, "other"), CATEGORIES[r["publication_category"]], STATUSES[r["status"]],
                     r["publication_dt"][:10]]
                    + [int(any(r[c].strip() for c in sources)) for sources in FIELDS.values()])
    rows.sort(key=lambda row: (row[2], row[1], row[0]))
    assert len(rows) == 1683 and len({row[0] for row in rows}) == 1683
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(["id", "name", "organization", "org_id", "kind", "category", "status", "published", *FIELDS])
    writer.writerows(rows)
    out = paths.ROOT / "data" / "algorithm-register-2026-12-02.csv"
    out.write_text(text.getvalue(), encoding="utf-8")
    print(len(rows), "descriptions,", len({row[2] for row in rows}), "organizations")
    print(out, out.stat().st_size, "bytes", hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
