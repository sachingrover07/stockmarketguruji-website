"""Builds the price data for the paper trading terminal (paper-trading.html).

Runs every weekday evening on GitHub Actions (see .github/workflows/paper-data.yml).
Source: NSE's public daily files: shares (sec_bhavdata_full), indices (ind_close_all) and F&O (UDiFF bhavcopy).
SEBI rule (from 1 July 2026): price data used for education must be at least 30 days old.
This script never stores a day newer than LAG days, so the page cannot show newer prices.

Usage:  python paper_data.py <data_folder>
The folder keeps raw.json.gz (what was read from NSE) and gets stocks.json and fo.json (what the page reads).
Only the Python standard library is used.
"""
import csv, datetime as dt, gzip, io, json, os, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

LAG = 31                              # days; keep above 30
FO_START = dt.date(2026, 5, 11)       # first F&O day; share prices start earlier so charts have some history
EQ_START = dt.date(2025, 12, 24)
KEEP_FO, KEEP_EQ = 190, 280           # trading days kept
INDICES = {"NIFTY": 3, "BANKNIFTY": 2, "FINNIFTY": 2, "MIDCPNIFTY": 2}   # index: expiries shown on the page
RATIOS = [1/10, 1/5, 1/4, 1/3, 2/5, 1/2, 3/5, 2/3, 3/4]   # usual split and bonus ratios
AROUND = 12                           # strikes on each side of the money
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
EQ = "https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{:%d%m%Y}.csv"
FO = "https://nsearchives.nseindia.com/content/fo/BhavCopy_NSE_FO_0_0_0_{:%Y%m%d}_F_0000.csv.zip"
IX = "https://nsearchives.nseindia.com/content/indices/ind_close_all_{:%d%m%Y}.csv"
IX_NAMES = {"nifty 50": "NIFTY", "nifty bank": "BANKNIFTY", "nifty financial services": "FINNIFTY", "nifty midcap select": "MIDCPNIFTY"}
NIFTY50 = "https://nsearchives.nseindia.com/content/indices/ind_nifty50list.csv"
CACHE = os.environ.get("PAPER_CACHE")  # optional folder of already downloaded files, for local tests


def get(url, cached=None):
    if CACHE and cached and os.path.exists(os.path.join(CACHE, cached)):
        with open(os.path.join(CACHE, cached), "rb") as f:
            return f.read()
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.nseindia.com/", "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None           # holiday
            time.sleep(2 + 3 * i)
        except Exception:
            time.sleep(2 + 3 * i)
    raise RuntimeError("could not download " + url)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def tidy(x):
    x = round(x, 2)
    return int(x) if x == int(x) else x


def read_eq(day, names):
    """{symbol: [open, high, low, close, volume]}, or None on a holiday."""
    raw = get(EQ.format(day), f"eq/{day}.csv")
    if raw is None:
        return None
    out = {}
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8", "replace")), skipinitialspace=True):
        r = {k.strip(): (v or "").strip() for k, v in r.items() if k}
        if r["DATE1"].lower() != f"{day:%d-%b-%Y}".lower():
            return None               # on holidays NSE serves the previous day's file again
        if r["SERIES"] in ("EQ", "BE") and r["SYMBOL"] in names:
            out[r["SYMBOL"]] = [num(r[k]) for k in ("OPEN_PRICE", "HIGH_PRICE", "LOW_PRICE", "CLOSE_PRICE", "TTL_TRD_QNTY")]
    return out


def read_fo(day):
    """{index: {"u": spot, "lot": {expiry: lot}, "c": {"expiry|strike|CE": [o, h, l, c, open interest, volume]}}}"""
    raw = get(FO.format(day), f"fo/{day:%Y%m%d}.zip")
    if raw is None:
        return None
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        text = z.read(next(n for n in z.namelist() if n.lower().endswith(".csv"))).decode("utf-8", "replace")
    lines = text.splitlines()
    col = {k.strip(): i for i, k in enumerate(lines[0].split(","))}
    pick = [col[k] for k in ("TradDt", "TckrSymb", "XpryDt", "StrkPric", "OptnTp", "OpnPric", "HghPric", "LwPric", "ClsPric",
                             "OpnIntrst", "TtlTradgVol", "NewBrdLotQty", "UndrlygPric")]
    out = {}
    for line in lines[1:]:
        if ",IDO," not in line:
            continue
        f = line.split(",")
        date, sym, exp, k, side, *v = (f[i].strip() for i in pick)
        if sym not in INDICES or side not in ("CE", "PE"):
            continue
        if date != day.isoformat():
            return None
        o, h, l, c, oi, vol, lot, u = map(num, v)
        k = tidy(num(k))
        x = out.setdefault(sym, {"u": u, "lot": {}, "c": {}})
        x["lot"][exp] = int(lot)
        if u and abs(k - u) <= u * 0.15:
            x["c"][f"{exp}|{k}|{side}"] = [tidy(o), tidy(h), tidy(l), tidy(c), int(oi), int(vol)]
    for sym, x in out.items():        # far expiries are not shown, so they are not stored
        near = set(sorted(x["lot"])[:INDICES[sym] + 3])
        x["lot"] = {e: v for e, v in x["lot"].items() if e in near}
        x["c"] = {k: v for k, v in x["c"].items() if k.split("|")[0] in near}
    if set(out) != set(INDICES):
        raise RuntimeError(f"F&O file for {day} has only {sorted(out)}")
    return out


def read_ix(day):
    """{index: [open, high, low, close]}"""
    raw = get(IX.format(day), f"ix/{day}.csv")
    if raw is None:
        raise RuntimeError(f"index file missing for {day}")
    out = {}
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8-sig", "replace"))):
        s = IX_NAMES.get(r["Index Name"].strip().lower())
        if s:
            if r["Index Date"].strip() != f"{day:%d-%m-%Y}":
                raise RuntimeError(f"index file for {day} is dated {r['Index Date']}")
            o, h, l, c = (num(r[k]) for k in ("Open Index Value", "High Index Value", "Low Index Value", "Closing Index Value"))
            if min(o, h, l, c) <= 0:
                raise RuntimeError(f"index prices missing: {s} {day}")
            out[s] = [tidy(o), tidy(max(o, h, l, c)), tidy(min(o, h, l, c)), tidy(c)]
    if set(out) != set(INDICES):
        raise RuntimeError(f"index file for {day} has only {sorted(out)}")
    return out


def read_day(job):
    day, names = job
    eq = read_eq(day, names)
    if not eq:
        return day, None, None
    fo = read_fo(day) if day >= FO_START else None
    if day >= FO_START and fo is None:
        raise RuntimeError(f"shares file exists for {day} but the F&O file does not")
    return day, eq, fo


def build_stocks(raw):
    days, S = sorted(raw["eq"]), {}
    for s, name in raw["names"].items():
        rows = [raw["eq"][d].get(s) for d in days]
        if rows[0] is None or sum(r is None for r in rows) > 5 or rows[-1] is None:
            print("left out, prices incomplete:", s)
            continue
        bars = []
        for d, r in zip(days, rows):
            if r is None:
                bars.append([bars[-1][3]] * 4 + [0])
                continue
            o, h, l, c, vol = r
            f = o / bars[-1][3] if bars and o else 1
            if not 0.78 < f < 1.3:            # split, bonus or demerger: NSE's own previous close is not adjusted
                near = min(RATIOS, key=lambda x: abs(x / f - 1))
                f = near if abs(near / f - 1) < 0.04 else f
                print(f"older prices adjusted for a split, bonus or demerger: {s} {d} x{f:.4f}")
                bars = [[tidy(x * f) for x in b[:4]] + [int(b[4] / f)] for b in bars]
            bars.append([tidy(o), tidy(max(h, o, c)), tidy(min(l, o, c)), tidy(c), int(vol)])
        S[s] = {"n": name.replace(" Limited", "").replace(" Ltd.", ""), "b": bars}
    if len(S) < 40:
        raise RuntimeError(f"only {len(S)} shares have complete prices")
    return {"asof": days[-1], "source": "Past NSE end-of-day prices, at least 30 days old. For education only.",
            "start": min(raw["fo"]), "dates": days, "s": S,
            "ix": {s: [raw["ix"][d][s] for d in days] for s in INDICES}}


def build_fo(raw):
    days = sorted(raw["fo"])
    out = {"asof": days[-1], "dates": days, "x": {}}
    for sym, shown in INDICES.items():
        P = [raw["fo"][d][sym] for d in days]
        want = set()
        for d, p in zip(days, P):
            for e in sorted(e for e in p["lot"] if e > d)[:shown]:
                ks = sorted({num(c.split("|")[1]) for c in p["c"] if c.startswith(e)})
                if not ks:
                    continue
                at = min(range(len(ks)), key=lambda j: abs(ks[j] - p["u"]))
                want |= {f"{e}|{tidy(k)}|{t}" for k in ks[max(0, at - AROUND):at + AROUND + 1] for t in ("CE", "PE")}
        E = {}
        for c in sorted(want):
            e, k, t = c.split("|")
            lot = next(p["lot"][e] for p in reversed(P) if e in p["lot"])
            first, flat, last = None, [], 0
            for i, d in enumerate(days):
                if d > e:
                    break
                v = P[i]["c"].get(c)
                if v is None and first is None:
                    continue
                o, h, l, cl, oi, vol = v or [last, last, last, last, 0, 0]
                if vol <= 0 or not h:         # not traded that day: only the closing value is known
                    o = h = l = cl
                    vol = 0
                if first is None:
                    first = i
                last = cl
                flat += [o, max(h, o, cl), min(l, o, cl), cl, round(oi / lot), vol]
            if first is not None:
                E.setdefault(e, {"lot": lot, "k": {}})["k"].setdefault(k, {})[t] = [first, flat]
        out["x"][sym] = {"u": [p["u"] for p in P], "e": E}
    return out


def main(folder):
    path = os.path.join(folder, "raw.json.gz")
    raw = {"eq": {}, "fo": {}}
    if os.path.exists(path):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            raw = json.load(f)
    if not raw.get("names"):
        rows = csv.DictReader(io.StringIO(get(NIFTY50, "nifty50.csv").decode("utf-8-sig")))
        raw["names"] = {r["Symbol"].strip(): r["Company Name"].strip() for r in rows}
    end = dt.date.today() - dt.timedelta(days=LAG)
    day = dt.date.fromisoformat(max(raw["eq"])) + dt.timedelta(days=1) if raw["eq"] else EQ_START
    jobs = []
    while day <= end:
        jobs.append((day, set(raw["names"])))
        day += dt.timedelta(days=1)
    if len(jobs) > 8:
        with ProcessPoolExecutor(4) as pool:
            got = list(pool.map(read_day, jobs, chunksize=4))
    else:
        got = [read_day(j) for j in jobs]
    added = 0
    for d, eq, fo in got:
        if eq:
            raw["eq"][d.isoformat()] = eq
            added += 1
        if fo:
            raw["fo"][d.isoformat()] = fo
    raw["eq"] = {d: raw["eq"][d] for d in sorted(raw["eq"])[-KEEP_EQ:]}
    raw["fo"] = {d: raw["fo"][d] for d in sorted(raw["fo"])[-KEEP_FO:]}
    ix = raw.get("ix", {})
    need = [d for d in raw["eq"] if d not in ix]
    with ThreadPoolExecutor(4) as pool:
        ix.update(zip(need, pool.map(read_ix, map(dt.date.fromisoformat, need))))
    raw["ix"] = {d: ix[d] for d in raw["eq"]}
    stocks, fo = build_stocks(raw), build_fo(raw)
    n = len(fo["dates"])
    if stocks["dates"][-n:] != fo["dates"]:
        raise RuntimeError("share days and F&O days do not match")
    if stocks["asof"] > end.isoformat():
        raise RuntimeError("data is newer than allowed")
    os.makedirs(folder, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(raw, f, separators=(",", ":"))
    for name, data in (("stocks.json", stocks), ("fo.json", fo)):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"added {added} day(s); {len(stocks['s'])} shares, {len(stocks['dates'])} days, F&O {n} days, up to {stocks['asof']}")


if __name__ == "__main__":
    main(sys.argv[1])
