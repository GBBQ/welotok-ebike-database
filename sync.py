"""Build the Welotok snapshot. Python 3.10+, standard library only."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

HERE = Path(__file__).resolve().parent
SITE = "https://welotok.ru/"
INPUT = ("catalog.json", "llms.txt", "sitemap.xml")
HISTORY = ("id", "price_date", "price_rub", "price_source", "note", "url")
SPECS = ("Напряжение", "Ёмкость", "Энергия¹", "Колёса", "Тормоза", "Масса",
         "Штатная зарядка", "Заявленный пробег")
FIELDS = ("name", "url", "image", "source", "maxLoadKg", "specifications",
          "removableBattery", "priceRUB", "priceSource", "priceDate", "note")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n"


def tagged(url, group):
    a = urlsplit(url)
    return urlunsplit(a._replace(query="utm_source=github&utm_medium=referral"
                                "&utm_campaign=ebike_database&utm_content=" + group))


def table(rows, fields=None):
    f = io.StringIO(newline="")
    writer = csv.DictWriter(f, fieldnames=fields or list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        require(not any(isinstance(v, str) and v.lstrip().startswith(("=", "+", "-", "@"))
                        for v in row.values()), "Unsafe spreadsheet value")
        writer.writerow({k: str(v).lower() if isinstance(v, bool) else v for k, v in row.items()})
    return f.getvalue()


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def clean(value):
    require(isinstance(value, str) and 0 < len(value) <= 500 and
            not re.search(r"[\x00-\x1f<>|{}\[\]\x60\\]", value), "Unexpected text")
    return value


def day(value):
    today = datetime.now(timezone(timedelta(hours=3))).date()
    parsed = date.fromisoformat(value)
    require(parsed.isoformat() == value and parsed <= today, "Invalid or future ISO date")
    return value


def link(value):
    require(re.fullmatch(r"(?:(?:page|v)=\d{1,6})?", urlsplit(value).query),
            "Review URL parameters before publication")
    require(re.fullmatch(r"https://[A-Za-z0-9.-]+/[^\s<>\x22\[\]()\\\x60]*", value),
            "Only public HTTPS links without credentials are supported")
    return value


def local(url):
    require(re.fullmatch(r"https://welotok\.ru/(?:[a-z0-9_-]+/)*", url), "Unexpected site URL")
    return url


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise ValueError("Unexpected redirect, check site before updating")


def get(name, source):
    if source:
        buf = (source / name).read_bytes()
    else:
        request = urllib.request.Request(SITE + name, headers={"User-Agent": "Welotok-Database/1.0"})
        with urllib.request.build_opener(NoRedirect).open(request, timeout=30) as response:
            require(response.status == 200, "Unexpected response")
            buf = response.read(5000001)
    require(0 < len(buf) <= 5000000, "Invalid input size")
    return buf.decode("utf-8-sig").strip()


def pages(index, xml):
    require("<!" not in xml, "Unsupported XML")
    root = ET.fromstring(xml)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    entries = root.findall(ns + "url")
    urls = {local(el.findtext(ns+"loc")): day(el.findtext(ns+"lastmod")) for el in entries}
    require(urls and len(entries) == len(urls), "Empty or duplicate sitemap")
    group, result = "", {}
    for line in index.splitlines():
        if line.startswith("## "):
            group = clean(line[3:])
        if line.startswith("- ["):
            match = re.fullmatch(r"- \[([^\]]+)\]\(([^)]+)\)", line)
            require(match, "Unknown link format in llms.txt")
            title, url = match.groups()
            if url in (SITE + "catalog.json", SITE + "novosti/rss.xml"):
                continue
            require(url in urls and url not in result and group, "Index mismatch: " + url)
            result[url] = dict(section=group, title=clean(title), url=url, lastmod=urls[url])
    require(urls.keys() == result.keys(), "Update llms.txt and sitemap.xml together")
    return result


def numeric(value, unit):
    m = re.fullmatch(r"(\d+(?:[.,]\d+)?)"+re.escape(unit), "".join(value.split()))
    require(m, "Review units: " + value)
    return Decimal(m[1].replace(",", "."))


def normalize(catalog, docs):
    require(catalog["name"] == "Велоток" and
            set(catalog) == {"name", "asOf", "description", "models"}, "Unknown catalog")
    asof = day(catalog["asOf"])
    clean(catalog["description"])
    out = {}
    for m in catalog["models"]:
        require(set(m) == set(FIELDS) and set(m["specifications"]) == set(SPECS),
                "Unknown fields. Review the schema before updating.")
        s = m["specifications"]
        for value in s.values():
            clean(value)
        url = link(m["url"])
        path, key = url.split("#")
        require(path in docs and path.startswith(SITE + "modeli/") and key not in out
                and re.fullmatch(r"[a-z0-9_-]+", key), "Unknown or duplicate variant: " + key)
        if m["image"]:
            require(link(m["image"]).startswith(SITE+"assets/"), "External image")
        name, price = clean(m["name"]), m["priceRUB"]
        if price is not None:
            require(type(price) is int and price > 0 and day(m["priceDate"]) <= asof, "Price or date")
            link(m["priceSource"])
        else:
            require(m["priceSource"] is None and m["priceDate"] is None, "Partial price")
        load = m["maxLoadKg"]
        require(load is None or (type(load) in (float, int) and 0 < load < 2000), "Payload")
        require(type(m["removableBattery"]) in (type(None), bool), "Battery status")
        if m["note"]:
            clean(m["note"])
        v = numeric(s["Напряжение"], "В")
        ah = numeric(s["Ёмкость"], "А·ч")
        wh = numeric(s["Энергия¹"], "Вт·ч")
        require(0 < v <= 150 and 0 < ah <= 500 and wh == v*ah, "Check V x Ah: " + key)
        kg = re.fullmatch(r"(\d+(?:[.,]\d+)?)\s*кг", s["Масса"])
        out[key] = dict(id=key, name=name, brand="GREEN CITY" if name.startswith("GREEN CITY ")
                        else name.split()[0], voltage_v=float(v), capacity_ah=float(ah), energy_wh=float(wh),
                        mass_kg=float(kg[1].replace(",", ".")) if kg else None,
                        mass_text=s["Масса"], max_load_kg=load, removable=m["removableBattery"],
                        wheels=s["Колёса"], brakes=s["Тормоза"], charger=s["Штатная зарядка"],
                        range_claim=s["Заявленный пробег"], price_rub=price, price_date=m["priceDate"],
                        note=m["note"] or None, price_source=m["priceSource"], spec_source=link(m["source"]),
                        url=url, catalog_date=asof)
    require(out, "Empty catalog")
    return sorted(out.values(), key=lambda x: (x["brand"].lower(), x["name"], x["id"]))


def history(rows, path):
    old = read_csv(path) if path.exists() else []
    ids = set()
    for item in old:
        require(tuple(item) == HISTORY, "History schema")
        day(item["price_date"])
        require(int(item["price_rub"]) > 0 and link(item["price_source"]) and link(item["url"]),
                "Invalid historical price")
        ids.add(tuple(item.values()))
    require(len(old) == len(ids), "Duplicate historical price")
    for x in rows:
        if x["price_rub"] is None:
            continue
        record = {k: str(x[k]) if x[k] is not None else "" for k in HISTORY}
        if tuple(record.values()) not in ids:
            require(not any(all(v[k] == record[k] for k in ("id","price_date","price_source"))
                            for v in old), "Review same-day correction: "+record["id"])
            old.append(record)
    return sorted(old, key=lambda x: (x["price_date"], x["id"], x["price_source"]))


def show(x):
    return f"{x:,.2f}".rstrip("0").rstrip(".").replace(",", " ").replace(".", ",")


def markdown(rows):
    parts = ["# Электровелосипеды по комплектациям", "",
             "[Велоток](https://welotok.ru/) · [Таблица CSV](bikes.csv) · [Машинные данные](bikes.json) · [Как читать поля](data-guide.md)",
             "", "Дата каталога " + rows[0]["catalog_date"] +
             ". Все цены в рублях на указанную дату. Пробег заявлен поставщиком. Энергия рассчитана по номиналам. Прочерк означает отсутствие данных.",
             "", " | ".join(f"[{brand}](#{brand.lower().replace(' ', '-')})" for brand in
                            dict.fromkeys(x["brand"] for x in rows))]
    prev = ""
    for x in rows:
        if prev != x["brand"]:
            prev = x["brand"]
            parts += ["", "## "+prev]
        price = (f"[{show(x['price_rub'])} ₽]({x['price_source']}) на {x['price_date']}"
                 if x["price_rub"] else "—")
        if x["note"]:
            price += " · " + x["note"]
        removable = {True: "съёмная", False: "несъёмная", None: "съёмность не указана"}[x["removable"]]
        parts += ["", "### " + x["name"], "",
                  f"[Обзор на Велотоке]({tagged(x['url'],'catalog')}) · [Источник характеристик]({x['spec_source']}) · ID \x60{x['id']}\x60",
                  "", "| Параметр | Данные |", "| --- | --- |",
                  f"| Батарея | {show(x['voltage_v'])} В × {show(x['capacity_ah'])} А·ч = **{show(x['energy_wh'])} Вт·ч** · {removable} |",
                  f"| Пробег по источнику | {x['range_claim']} |",
                  f"| Масса велосипеда | {x['mass_text']} |",
                  f"| Допустимая нагрузка | {str(x['max_load_kg'])+' кг' if x['max_load_kg'] else '—'} |",
                  f"| Колёса | {x['wheels']} |", f"| Тормоза | {x['brakes']} |",
                  f"| Штатная зарядка | {x['charger']} |", f"| Цена и условия | {price} |"]
    return "\n".join(parts)+"\n"


def directory(docs):
    parts = ["# Путеводитель по Велотоку", "",
             "[welotok.ru](https://welotok.ru/) · [Карта сайта](https://welotok.ru/sitemap.xml) · [Лента новостей](https://welotok.ru/novosti/rss.xml) · [Данные CSV](pages.csv)", "",
             "Дата из карты сайта обозначает изменение страницы. Цены проверяйте по датам конкретных предложений в [каталоге](catalog.md)."]
    prev = ""
    for x in docs.values():
        if prev != x["section"]:
            prev = x["section"]
            parts += ["", "## "+prev, ""]
        parts += [f"- [{x['title']}]({tagged(x['url'],'directory')}) · {x['lastmod']}"]
    return "\n".join(parts)+"\n"


def build(source, root=HERE):
    raw, index, xml = (get(k, source) for k in INPUT)
    catalog = json.loads(raw)
    docs = pages(index, xml)
    rows = normalize(catalog, docs)
    if (root/"bikes.json").exists():
        old = json.loads((root/"bikes.json").read_text(encoding="utf-8"))
        require(catalog["asOf"] >= old[0]["catalog_date"], "Refusing an older snapshot")
        by_id = {x["id"]: x for x in rows}
        lost = [x["id"] for x in old if x["price_rub"] and not by_id.get(x["id"],{}).get("price_rub")]
        require(len(lost) <= max(1, len(old)//10), "Review missing prices before publishing")
        for item in old:
            key = item["id"]
            require(key in by_id and by_id[key]["url"] == item["url"], "Review removed or moved ID: "+key)
            require((by_id[key]["price_date"] or "9999") >= (item["price_date"] or ""), "Price date regression")
    if (root/"pages.csv").exists():
        require(all(x["url"] in docs and docs[x["url"]]["lastmod"] >= x["lastmod"]
                    for x in read_csv(root/"pages.csv")), "Review removed pages or date regression")
    prices = history(rows, root/"prices.csv")
    counts = Counter(x["brand"] for x in rows)
    stats = dict(catalog_date=catalog["asOf"], latest_page_change=max(x["lastmod"] for x in docs.values()),
                 variants=len(rows), review_pages=len({x["url"].split("#")[0] for x in rows}),
                 branded_groups=dict(counts), pages=len(docs), price_observations=len(prices),
                 missing={k: sum(x[k] is None for x in rows)
                          for k in ("price_rub","mass_kg","max_load_kg","removable")})
    data = {"bikes.csv": table(rows), "bikes.json": dump(rows), "catalog.md": markdown(rows),
            "prices.csv": table(prices, HISTORY), "pages.csv": table(list(docs.values())),
            "pages.json": dump(list(docs.values())), "directory.md": directory(docs),
            "snapshot.js": "window.WELOTOK = " + json.dumps(catalog, ensure_ascii=False,
                           separators=(",", ":"), allow_nan=False).replace("<", "\\u003c") + ";\n",
            "summary.json": dump(stats)}
    for filename in ("diagnostics", "fitment"):
        data[filename+".json"] = dump(read_csv(root/(filename+".csv")))
    data["SHA256SUMS"] = "".join(hashlib.sha256(data[f].encode()).hexdigest()+"  "+f+"\n"
                                 for f in sorted(data))
    facts = (f"**Срез каталога от {catalog['asOf']}**\n\n"
             "| Комплектации | С ценой | Страницы сайта | Расшифровки кодов | Пары «суппорт и колодки» |\n"
             "| ---: | ---: | ---: | ---: | ---: |\n"
             f"| {len(rows)} | {len(rows)-stats['missing']['price_rub']} | {len(docs)} | "
             f"{len(read_csv(root/'diagnostics.csv'))} | {len(read_csv(root/'fitment.csv'))} |")
    intro = (root/"README.md").read_text(encoding="utf-8")
    data["README.md"], n = re.subn(r"<!-- facts -->.*?<!-- /facts -->",
        "<!-- facts -->\n"+facts+"\n<!-- /facts -->", intro, flags=re.S)
    require(n == 1, "Missing or duplicate README facts block")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Local mirror containing the three public input files")
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    args = parser.parse_args()
    outputs = build(args.source)
    changed = [name for name, value in outputs.items()
               if not (HERE/name).exists() or (HERE/name).read_bytes() != value.encode()]
    if not changed:
        print("Snapshot is current.")
        return
    print("Changed:", ", ".join(changed))
    if args.check:
        sys.exit(1)
    staged = {}
    try:
        for name in changed:
            with tempfile.NamedTemporaryFile(dir=HERE, delete=False) as f:
                staged[name] = Path(f.name)
                f.write(outputs[name].encode())
        for name, tmp in staged.items():
            tmp.replace(HERE/name)
    finally:
        for tmp in staged.values():
            tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
