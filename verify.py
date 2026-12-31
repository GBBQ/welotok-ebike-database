"""Offline release checks and optional SQLite export. No downloads."""
import argparse
import hashlib
import json
import re
import sqlite3
from pathlib import Path
from xml.etree import ElementTree

from sync import HERE, SITE, day, dump, link, markdown, normalize, read_csv, require, table, directory

def read(name):
    return (HERE/name).read_text(encoding="utf-8-sig")

def data(name):
    return json.loads(read(name+".json"))

def verify():
    hashes = read("SHA256SUMS").splitlines()
    expected = {"bikes.csv","bikes.json","catalog.md","prices.csv","pages.csv","pages.json",
                "directory.md","snapshot.js","summary.json","fitment.json","diagnostics.json"}
    for record in hashes:
        value, name = record.split("  ")
        expected.remove(name)
        require(hashlib.sha256((HERE/name).read_bytes()).hexdigest() == value, name)
    require(not expected, "Missing checksum")
    pages = data("pages")
    docs = {p["url"]: p for p in pages}
    require(len(docs) == len(pages) and read("pages.csv") == table(pages), "Page export mismatch")
    require(directory(docs) == read("directory.md"), "Directory mismatch")
    for p in pages:
        require(p["url"].startswith(SITE) and day(p["lastmod"]), "Page metadata")
    snapshot = read("snapshot.js")
    require(snapshot.startswith("window.WELOTOK = ") and snapshot.endswith(";\n"), "Snapshot wrapper")
    original = json.loads(snapshot.split(" = ", 1)[1][:-2])
    bikes = data("bikes")
    require(bikes == normalize(original, docs), "Model export mismatch")
    require(table(bikes) == read("bikes.csv") and markdown(bikes) == read("catalog.md"), "CSV or cards")
    schema = data("bikes.schema")["items"]
    for b in bikes:
        require(set(b) == set(schema["required"]), "Unexpected bike keys")
        for key, rule in schema["properties"].items():
            value = b[key]
            kind = {str:"string", int:"integer", bool:"boolean", float:"number", type(None):"null"}[type(value)]
            require(kind in rule["type"] or (kind=="integer" and "number" in rule["type"]), "Type: "+key)
    prices = read_csv(HERE/"prices.csv")
    require(len(set(tuple(p.values()) for p in prices)) == len(prices), "Price duplicates")
    observations = {(p["id"],day(p["price_date"]),int(p["price_rub"]),link(p["price_source"]),p["note"],p["url"])
                    for p in prices}
    for b in bikes:
        if b["price_rub"] is not None:
            require((b["id"],b["price_date"],b["price_rub"],b["price_source"],b["note"] or "",b["url"])
                    in observations, "Missing price: "+b["id"])
    stats = data("summary")
    require((len(bikes),len(pages),len(prices)) ==
            (stats["variants"],stats["pages"],stats["price_observations"]), "Summary mismatch")
    for name, keys, source in [("diagnostics", ("system_id","code"), "manual_url"),
                               ("fitment", ("manufacturer","caliper","pad"), "source_url")]:
        rows = read_csv(HERE/(name+".csv"))
        require(rows and dump(rows) == read(name+".json"), "Table mismatch: "+name)
        require(len({tuple(x[k] for k in keys) for x in rows}) == len(rows), "Duplicate keys: "+name)
        for x in rows:
            require(all(x.values()) and x["welotok_url"] in docs and day(x["checked_on"]), "Manual metadata")
            require(x[source].startswith("https://"), "Manual URL")
    for f in HERE.glob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", read(f.name)):
            base = target.split("#")[0].split("?")[0]
            if base.startswith(SITE) and base.endswith("/"):
                require(base in docs, f"{f.name} unknown route {base}")
            if base and "://" not in base:
                require((HERE/base).is_file(), f"{f.name} missing {base}")
    require((HERE/"buyer-checklist.pdf").read_bytes()[:5] == b"%PDF-", "Checklist")
    ElementTree.parse(HERE/"range.svg")
    require('src="snapshot.js"' in read("explorer.html") or "src='snapshot.js'" in read("explorer.html"),
            "Explorer snapshot")
    print("OK", len(bikes), "variants,", len(pages), "pages,", len(prices), "price observations,",
          len(data("diagnostics")), "codes,", len(data("fitment")), "fitment pairs")


def export(path):
    if path != ":memory:":
        with Path(path).open("xb"):
            pass
    db = sqlite3.connect(path)
    try:
        for name in ("bikes", "pages", "prices", "diagnostics", "fitment"):
            rows = read_csv(HERE/"prices.csv") if name == "prices" else data(name)
            fields = list(rows[0])
            require(all(re.fullmatch(r"[a-z_]+", k) for k in fields), "Unexpected database identifiers")
            def sql_type(k):
                if k in {"price_rub", "removable"}:
                    return "INTEGER"
                return "REAL" if k.endswith(("_kg", "_v", "_ah", "_wh")) else "TEXT"
            db.execute(f'CREATE TABLE {name} ('+", ".join(f'"{k}" {sql_type(k)}' for k in fields)+")")
            db.executemany(f'INSERT INTO {name} VALUES ('+",".join("?"*len(fields))+")",
                           [tuple(row[k] for k in fields) for row in rows])
            require(db.execute(f"SELECT count(*) FROM {name}").fetchone()[0] == len(rows), "Export")
        db.executescript("""
        CREATE UNIQUE INDEX bike_id ON bikes(id);
        CREATE UNIQUE INDEX page_url ON pages(url);
        CREATE UNIQUE INDEX diagnostic_key ON diagnostics(system_id,code);
        CREATE UNIQUE INDEX fitment_key ON fitment(manufacturer,caliper,pad);
        CREATE INDEX price_history ON prices(id,price_date);
        """)
        db.commit()
        require(db.execute("PRAGMA integrity_check").fetchone()[0]=="ok", "SQLite integrity")
    finally:
        db.close()

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--sqlite", default=":memory:", help="Path to a NEW database file")
    args = cli.parse_args()
    verify()
    export(args.sqlite)
    print("SQLite OK:", args.sqlite)
