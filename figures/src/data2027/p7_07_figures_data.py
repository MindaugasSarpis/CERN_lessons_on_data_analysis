"""Week P7 (07-data-visualisation), 2027 edition: the two tables that only
the static figures read (figures/src/p07_figures.py).

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p7_07_figures_data.py

p07_series.json   every day from 1 January 1900 to 24 August 2025 with its
                  unflagged daily maximum in tenths of a degC, null where
                  the field is empty or flagged (viz_p07_series).
p07_flagged.json  the 280 flagged daily maxima: date, tenths, flag
                  (viz_p07_machine: the first chat kept 278 of them).

Same file, cache and SHA-256 check as the week's script,
p7_07_data_visualisation.py, whose reader this one uses; the counts are
checked against p7.json before anything is written. Deterministic.
"""
import datetime as dt
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p7_week", HERE / "p7_07_data_visualisation.py")
week = importlib.util.module_from_spec(spec)
spec.loader.exec_module(week)


def main():
    num = json.loads((week.OUT / "p7.json").read_text())["numbers"]
    _, _, rows = week.read_record()
    tmax, flagged = {}, []
    for r in rows:
        f = week.field(r, "TMAX")
        if f is None:
            continue
        d = dt.date.fromisoformat(r["DATE"])
        if f[1]:
            flagged.append([d.isoformat(), f[0], f[1]])
        else:
            tmax[d] = f[0]
    first, last = min(tmax), max(tmax)
    days = (last - first).days + 1
    tenths = [tmax.get(first + dt.timedelta(k)) for k in range(days)]
    checks = [
        (len(tmax), num["tmax_unflagged"]["value"]),
        (len(flagged), num["tmax_flagged"]["value"]),
        (first.isoformat(), num["tmax_first_date"]["value"]),
        (last.isoformat(), num["record_last_date"]["value"]),
        (min(tmax.values()) / 10, num["lowest"]["value"][0]),
        (max(tmax.values()) / 10, num["highest"]["value"][0]),
    ]
    bad = [c for c in checks if c[0] != c[1]]
    if bad:
        sys.exit(f"p7_07_figures_data: differs from p7.json: {bad}")
    week.dump("p07_series.json", {
        "about": "Unflagged daily maximum, Vilnius, every day from `start`, tenths of a degC; "
                 "null = empty field or flagged value. NOAA NCEI GHCN-Daily LH000026730.",
        "start": first.isoformat(), "days": len(tmax), "tenths": tenths})
    week.dump("p07_flagged.json", {
        "about": "The daily maxima of Vilnius that carry a quality flag: date, tenths of a degC, flag "
                 "(second field of TMAX_ATTRIBUTES). NOAA NCEI GHCN-Daily LH000026730.",
        "rows": sorted(flagged)})
    print(f"p07_series.json: {days} days, {len(tmax)} values; p07_flagged.json: {len(flagged)} rows")


if __name__ == "__main__":
    main()
