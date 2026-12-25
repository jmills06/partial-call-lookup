"""Build data/fcc.txt from the FCC's weekly amateur license file.

Download: https://data.fcc.gov/download/pub/uls/complete/l_amat.zip
Usage:    python3 scripts/build_fcc.py l_amat.zip data/fcc.txt

First line is "#" plus the FCC file date. Then CALL|Name|Town|State for each active license.
Street addresses and other fields are never written.
"""
import io
import re
import sys
import zipfile

STATES = {"MI", "OH", "IN", "IL", "WI"}
CALL = re.compile(r"^[A-Z]{1,2}\d[A-Z]{1,3}$")


def rows(archive, name):
    with archive.open(name) as raw:
        for line in io.TextIOWrapper(raw, encoding="latin-1", newline="\n"):
            yield line.rstrip("\r\n").split("|")


def tidy(text):
    text = re.sub(r"\s+", " ", text).strip()
    return text.title() if text.isupper() or text.islower() else text


def main(source, target):
    found = {}
    with zipfile.ZipFile(source) as archive:
        date = "%04d-%02d-%02d" % archive.getinfo("EN.dat").date_time[:3]
        # HD: 1 = license id, 5 = status (A = active)
        active = {r[1] for r in rows(archive, "HD.dat") if len(r) > 5 and r[5] == "A"}
        # EN: 4 = call, 5 = entity type (L = licensee), 7 = entity name, 8 = first, 10 = last, 16 = town, 17 = state
        for r in rows(archive, "EN.dat"):
            if len(r) < 18 or r[5] != "L" or r[1] not in active:
                continue
            call, state = r[4].strip().upper(), r[17].strip().upper()
            if state in STATES and CALL.match(call):
                name = tidy(f"{r[8]} {r[10]}") or tidy(r[7])
                found[call] = f"{call}|{name}|{tidy(r[16])}|{state}"
    if len(found) < 40000:
        sys.exit(f"Only {len(found)} calls found, so the FCC file looks wrong. Nothing written.")
    with open(target, "w", encoding="utf-8", newline="\n") as out:
        out.write(f"#{date}\n" + "\n".join(found[c] for c in sorted(found)) + "\n")
    print(len(found), "calls written, FCC file dated", date)


if __name__ == "__main__":
    main(*sys.argv[1:3])
