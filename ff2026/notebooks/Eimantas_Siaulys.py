# %% [markdown]
# # How long does it take to get to VU Saulėtekis by public transport?
#
# **Eimantas Šiaulys**, semester project, autumn 2026. Code and data: [`Eimantas_Siaulys/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: the Vilnius public transport timetable in GTFS format from [stops.lt](https://www.stops.lt/vilnius/vilnius/gtfs.zip) (publisher JUDU), downloaded on 6 December 2026 and committed in his folder with its SHA-256; positions of the faculty and of the VU dormitories from `config/config.yaml`.
#
# The cells below run his scripts unchanged on the week of 7–11 December 2026: `01_prepare_week.py` (the timetable cut into stop-to-stop connections), `02_travel_time_to_campus.py` and `03_fig_map.py` (his Connection Scan Algorithm run backwards from the faculty: the minutes to allow from every stop, and the map), `05_dorm_commute.py`, `07_fig_dorm_commute.py` and `08_fig_leave_by.py` (forwards from each dorm for every departure minute 06:30–09:00: when to leave). Change the settings in the next cell, then **Run → Run All Cells**. In the browser the whole run takes about half a minute.

# %%
# Settings (his values: "09:00", 4.5 km/h, 60 s)
ARRIVE_BY = "09:00"       # start of the lecture, HH:MM
WALK_KMH = 4.5            # walking speed
MIN_CHANGE_S = 60         # minimum time to change from one vehicle to another, in seconds

# %%
import yaml
import numpy, pandas, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, run, show

root = workdir("Eimantas_Siaulys")          # a fresh copy of his folder
cfg_file = root / "config" / "config.yaml"
cfg = yaml.safe_load(cfg_file.read_text(encoding="utf-8"))
cfg["arrive_by"] = ARRIVE_BY
cfg["walking"]["speed_kmh"] = WALK_KMH
cfg["walking"]["min_transfer_s"] = MIN_CHANGE_S
cfg_file.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
figures = root / "results" / "figures"

# %%
run("scripts/01_prepare_week.py")           # data/raw/ -> data/processed/ (connections per weekday)

# %%
run("scripts/02_travel_time_to_campus.py")  # minutes to allow from every stop (numbers_map.txt)

# %%
run("scripts/03_fig_map.py")                # Figure 1, the map

# %%
show(figures / "fig1_map_travel_time.png")

# %%
run("scripts/05_dorm_commute.py")           # every departure minute from each dorm; leave-by times

# %%
run("scripts/07_fig_dorm_commute.py")
run("scripts/08_fig_leave_by.py")

# %%
show(figures / "fig3_dorm_commute_by_departure.png", figures / "fig4_leave_by.png")
