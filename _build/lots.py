# Index lot sizes: the ONLY place to change them. Used by the home page planner, the brokerage and the IV calculator.
# When NSE or BSE changes a lot size: 1) change LOTS and MONTH here, 2) python _build/build_site.py,
# 3) python _build/lots.py ../trading-journal   (puts the same numbers in the journal app and raises its two version numbers)
# Checked on 2 Jan 2027. NSE: nsearchives.nseindia.com/content/fo/fo_mktlots.csv. Sensex is 25 from the January 2027 expiry.
# The journal keeps its own list of stock lot sizes (STOCK_LOTS) and the old Sensex lot for 2026 trades (SENSEX_20_TILL).
LOTS = [("NIFTY", "Nifty 50", 65), ("BANKNIFTY", "Bank Nifty", 30), ("FINNIFTY", "Fin Nifty", 60), ("MIDCPNIFTY", "Midcap Nifty", 120),
        ("NIFTYNXT50", "Nifty Next 50", 25), ("SENSEX", "Sensex", 25), ("BANKEX", "Bankex", 30)]
MONTH = {"en": "Jan 2027", "hi": "जन 2027", "pa": "Jan 2027"}  # shown next to the lot size on the home page

def lot_options(other, label):
    """<option>s of the brokerage and IV calculators. other = value of the last choice."""
    return "".join(f'<option value="{n}">{k} · {n}</option>' for k, _, n in LOTS if k != "NIFTYNXT50") + f'<option value="{other}">{label}</option>'

def home_options():
    return "".join(f'<option value="{k}" data-lot="{n}">{name}</option>' for k, name, n in LOTS)

def journal(folder):
    import os, re
    p, sw = os.path.join(folder, "index.html"), os.path.join(folder, "sw.js")
    s = open(p, encoding="utf-8", newline="").read(); w = open(sw, encoding="utf-8", newline="").read()
    line = "const LOTS = { " + ", ".join(f"{k}: {n}" for k, _, n in LOTS) + ', "Stock / other": 1 };'
    old = re.search(r"const LOTS = \{.*?\};", s)[0]
    if old == line: return print("journal: lot sizes are already the same")
    s = s.replace(old, line)
    s, a = re.subn(r"const LOTS_VER = (\d+);", lambda m: f"const LOTS_VER = {int(m[1]) + 1};", s)
    w, b = re.subn(r"trade-journal-v(\d+)", lambda m: f"trade-journal-v{int(m[1]) + 1}", w)
    assert a == 1 and b == 1, "LOTS_VER or CACHE not found"
    open(p, "w", encoding="utf-8", newline="").write(s); open(sw, "w", encoding="utf-8", newline="").write(w)
    print("journal changed:", old, "->", line)

if __name__ == "__main__":
    import sys
    journal(sys.argv[1])
