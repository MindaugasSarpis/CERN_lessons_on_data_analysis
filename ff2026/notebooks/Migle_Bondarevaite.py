# %% [markdown]
# # Is your zodiac sign really your sign?
#
# **Miglė Bondarevaitė**, semester project, autumn 2026. Code: [`Migle_Bondarevaite/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: none downloaded. The positions of the Sun, Moon and planets are calculated with astropy's built-in solar system model; the constellation of a position comes from the official constellation borders, also built into astropy.
#
# The cells below run Miglė's own scripts: `year.py` finds the Sun's astrological sign and its real constellation at 12:00 UTC on every day of one year, and `chart.py` draws a birth chart for one moment. Set the year and the birth moment in the next cell, then **Run → Run All Cells**.

# %%
# Settings
YEAR = 2006                   # the year year.py checks day by day
BIRTH = "2006-06-19 13:45"    # the birth moment chart.py draws (local time, YYYY-MM-DD HH:MM)
TIME_ZONE = "Europe/Vilnius"  # the time zone of BIRTH

# %%
import re
import numpy, matplotlib.pyplot, astropy, erfa, tzdata   # Pyodide loads these when the cell runs (tzdata: the time zones of chart.py)
from astropy.utils import iers
from ff2026_helper import workdir, run

iers.conf.auto_download = False         # astropy's bundled Earth-rotation tables; nothing to download
root = workdir("Migle_Bondarevaite")    # a fresh copy of her folder


def setting(script, name, value):
    """Set one of the constants at the top of her script in the working copy."""
    path = root / script
    text, n = re.subn(rf"^{name} = .*$", f"{name} = {value!r}", path.read_text(encoding="utf-8"), count=1, flags=re.M)
    assert n == 1, f"{name} not found in {script}"
    path.write_text(text, encoding="utf-8")


setting("year.py", "YEAR", YEAR)
setting("chart.py", "BIRTH", BIRTH)
setting("chart.py", "TIME_ZONE", TIME_ZONE)

# %%
run("year.py")       # -> results/sun_by_day.csv, results/days_per_sign.png

# %%
run("chart.py")      # -> results/birth_chart.png
