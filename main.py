"""Airbnb API 示例（Airbnb API in Python）。

  python main.py search London --out listings.csv         # 搜房源 / search listings
  python main.py listing "<房源链接>" --out listing.json  # 房源详情 / listing detail
  python main.py reviews "<房源链接>" --out reviews.csv   # 房客评价 / reviews
  python main.py calendar "<房源链接>" --out calendar.csv # 可订日历 / calendar
"""
import argparse

from everyinfra import fetch, report

CURRENCYS = ["aed", "aud", "bgn", "brl", "cad", "chf", "clp", "cny", "cop", "crc", "czk", "dkk", "egp", "eur", "gbp", "ghs", "hkd", "hrk", "huf", "idr", "ils", "inr", "jpy", "kes", "krw", "kzt", "mad", "mxn", "myr", "nok", "nzd", "pen", "php", "pln", "qar", "ron", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "ugx", "usd", "uyu", "vnd", "zar"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按城市搜房源 / search listings by city")
    s.add_argument("keyword")
    s.add_argument("--currency", choices=CURRENCYS, help="房价币种，默认 USD / currency of prices")
    l = sub.add_parser("listing", help="房源详情 / one listing")
    l.add_argument("url")
    r = sub.add_parser("reviews", help="房客评价 / guest reviews")
    r.add_argument("url")
    c = sub.add_parser("calendar", help="可订日历 / availability calendar")
    c.add_argument("url")
    for x in (s, l, r, c):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"currency": a.currency} if a.currency else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "listing":
        rows, charged = fetch("property_detail", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("reviews", {"url": a.url})
    else:
        rows, charged = fetch("calendar", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
