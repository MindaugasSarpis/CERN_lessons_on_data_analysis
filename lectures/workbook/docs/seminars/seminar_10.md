# Seminar 10 · Signal and Background

**Paired lecture:** 10 A Signal on a Background, and How a Collaboration Checks It · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** How many D⁰ decays are in the file, what is their mass, and would the procedure have found the right answer?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 6 (the cross-check); its numbers are on the lecture's slide "Cross-Checks with Another Range, Bins or Shape". Part 3 keeps its 48 minutes.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda (Python,
      NumPy, SciPy, Matplotlib and uproot: a few hundred MB, less when
      conda has them already) and for the two files. Each pair needs one
      chat tool for section 4 and Part 3, the one they use.
    - **No file is handed out.** Two open files are fetched from CERN's
      open-data portal:
        - `MasterclassData.root` (1 289 541 bytes), section 1: CERN Open
          Data record 401, LHCb, D⁰ → K⁻π⁺ candidates of 2011 (the
          portal's masterclass page; LHCb's proceedings say 2012) prepared
          for the LHCb masterclass, CC0; `get_data.py` writes its four filled
          columns to `D0_KPi.csv` (91 583 rows);
        - `Dimuon_DoubleMu.csv` (13 935 840 bytes), Part 3, fetched by the
          code itself: CERN Open Data record 545, CMS, 100 000 events of
          2011 collisions with two muons, CC0-1.0.
    - **The numbers** on this page were printed on 22 December 2026 in a
      new conda-forge environment with Python 3.14.11, NumPy 2.5.5, SciPy
      1.18.1, Matplotlib 3.11.2 and uproot 5.7.9. Both files are fixed
      records, so every number prints the same on the day; the closure
      test's random draws come from `np.random.default_rng(11)`.
    - **Before section 4:** open one chat tool that runs code.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell); the Python
      extension: [Setup, step 7](../setup.md#extensions).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis` and the D⁰ file { #start }

<!-- 0:00 · 13 min -->

An environment is a folder with its own Python and its own packages; `analysis` is the course's, made again at the start of each seminar.

1. In VS Code, **View** > **Terminal**. Make the folder and go into it.

    ```text
    $ mkdir ~/peak-s10
    $ cd ~/peak-s10
    $ pwd
    /Users/smilte/peak-s10
    ```

2. **File** > **Open Folder...** > `peak-s10` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer on the left is empty.

3. Make `analysis` with Python and today's packages, from conda-forge.
   `--yes` answers conda's questions: an older `analysis` on this laptop is
   replaced. A few minutes.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 numpy=2.5 scipy=1.18 matplotlib-base=3.11 uproot=5.7 --yes
    ...
    #     $ conda activate analysis
    ```

    SciPy is today's library: the fit (`curve_fit`) and the tail areas of
    the Gaussian (`scipy.stats.norm`). `uproot` reads ROOT files, the
    format of particle physics, and is used only in step 7. `conda: command
    not found`: install Miniforge as on the [Setup page, steps
    2–4](../setup.md#shell), then open a new terminal.

4. Switch it on, and ask SciPy for its version.

    ```text
    $ conda activate analysis
    $ python -c "import scipy; print(scipy.__version__)"
    1.18.1
    ```

5. Write the environment into a file. Click `environment.yml` in the
   Explorer, delete its last line, `prefix: ...` (a folder on this laptop),
   save (`Ctrl+S`, macOS `Cmd+S`). The packages may stand in another order.

    ```text
    $ conda env export --from-history > environment.yml
    ```

    ```yaml title="environment.yml"
    name: analysis
    channels:
      - conda-forge
    dependencies:
      - python=3.14
      - numpy=2.5
      - scipy=1.18
      - matplotlib-base=3.11
      - uproot=5.7
    ```

6. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**). It is the log of what a chat tool did for you and how you
   checked it, one entry of four lines per result, which begin
   `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

7. Fetch the LHCb file from its record, once, and write its four columns
   to a CSV file with `get_data.py`: the pair's mass `M` in MeV/c², its
   transverse momentum `PT`, its decay time `TAU` and `IPCHI2`, how far
   its path misses the collision point.

    ```text
    $ curl -LO https://opendata.cern.ch/record/401/files/MasterclassData.root
    $ wc -c MasterclassData.root
    1289541 MasterclassData.root
    ```

    ```python title="get_data.py"
    import uproot

    tree = uproot.open("MasterclassData.root")["DecayTree"]
    names = {"M": "D0_MM", "PT": "D0_PT", "TAU": "D0_TAU", "IPCHI2": "D0_MINIPCHI2"}
    cols = tree.arrays(list(names.values()), library="np")
    with open("D0_KPi.csv", "w", newline="\n") as out:
        out.write("M,PT,TAU,IPCHI2\n")
        for row in zip(*(cols[b] for b in names.values())):
            out.write(",".join(str(v) for v in row) + "\n")
    print(tree.num_entries, "rows written to D0_KPi.csv")
    ```

    ```text
    $ python get_data.py
    91583 rows written to D0_KPi.csv
    $ wc -l D0_KPi.csv
    91584 D0_KPi.csv
    $ head -3 D0_KPi.csv
    M,PT,TAU,IPCHI2
    1880.649,3000.9534,0.00041271152,1299.1675
    1860.6599,2803.4126,0.0001864154,0.34182164
    ```

    **If the portal does not answer:** the record's second address is
    `root://eospublic.cern.ch//eos/opendata/lhcb/MasterclassDatasets/D0lifetime/2014/MasterclassData.root`;
    `conda install -n analysis -c conda-forge fsspec-xrootd --yes`, the
    export line of step 5 again, and that address in place of
    `"MasterclassData.root"` in `get_data.py`.

8. Tell VS Code which Python to use: `Ctrl+Shift+P` (macOS `Cmd+Shift+P`),
   `Python: Select Interpreter`, pick the entry with `envs/analysis` in its
   path. The Status Bar shows `analysis`.

**Check:** `(analysis)` at the start of the prompt, `1.18.1` (the last digit may be higher), `91584` lines, and `environment.yml` and `AI_USE.md` in the Explorer.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five complete scripts; the room watches or types along.
For each: in the Explorer, right-click > **New File...**, the name above the
code, paste, save, run it in the terminal. A script that draws saves its
figure as an SVG file in the folder; click it in the Explorer to see it.

### 2. The procedure written down, then the background from the sidebands { #sidebands }

<!-- 0:13 · 11 min -->

First the procedure, typed into `README.md` and saved before any script looks at the window. Every number of it is fixed now.

```markdown title="README.md"
# D0 -> K pi: the procedure, written before the window is opened

- Rows: all 91 583 of D0_KPi.csv, no cut on PT, TAU or IPCHI2.
- Window 1841-1889 MeV/c2; sidebands 1816-1836 and 1894-1914 MeV/c2.
- Background: a straight line through the 20 sideband bins of 2 MeV/c2.
- Fit: a Gaussian on a line, 1820-1910 MeV/c2, 45 bins of 2 MeV/c2, each bin ± √n.
- Check 1: the line's chi2 in the sidebands at most 36 for 18 degrees of freedom.
- Check 2 (closure): 20 000 planted on the fitted line in 200 samples;
  the mean found within 100 of 20 000.
- Check 3 (cross-check): range 1830-1900, bins of 3 MeV/c2, a parabola
  for the background; each yield within 3 times its ± of the fixed one.
- A check that fails is reported with its number, and the span of the
  yields is quoted as the method's ±.
```

`np.histogram` counts the masses per bin; `curve_fit` fits a line through the 20 sideband bins, each with its ± √n. The window's bins are not drawn.

```python title="sidebands.py"
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

m = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=0)
edges = np.arange(1816, 1915, 2)                # bins of 2 MeV/c²
n, _ = np.histogram(m, bins=edges)
x = edges[:-1] + 1                              # the centre of each bin
side = (x < 1836) | (x > 1894)                  # the 20 sideband bins only
x, n = x[side], n[side]


def line(x, level, slope):                      # candidates per bin
    return level + slope * (x - 1865)


p, cov = curve_fit(line, x, n, p0=[1400, -1.5], sigma=np.sqrt(n), absolute_sigma=True)
err = np.sqrt(np.diag(cov))
chi2 = np.sum(((n - line(x, *p)) / np.sqrt(n)) ** 2)
print(f"level {p[0]:.1f} ± {err[0]:.1f} per bin at 1865, slope {p[1]:.2f} ± {err[1]:.2f}")
print(f"chi2 {chi2:.1f} for {len(n) - 2} degrees of freedom")
print(f"predicted in 1841-1889 (24 bins): {24 * p[0]:.0f} ± {24 * err[0]:.0f}")
plt.errorbar(x, n, np.sqrt(n), fmt="o", ms=3, label="sidebands")
plt.plot([1816, 1914], line(np.array([1816, 1914]), *p), label="line")
plt.axvspan(1841, 1889, color="0.85", label="window, not drawn")
plt.xlabel("mass of the pair (MeV/c²)"); plt.ylabel("candidates per 2 MeV/c²")
plt.legend(); plt.savefig("sidebands.svg")
```

```text
$ python sidebands.py
level 1390.0 ± 8.3 per bin at 1865, slope -1.53 ± 0.21
chi2 14.7 for 18 degrees of freedom
predicted in 1841-1889 (24 bins): 33359 ± 200
```

![The 20 sideband bins with their error bars and the fitted line; the window from 1841 to 1889 MeV/c² is a grey box with no points in it.](img/s11/sidebands.svg)

The line's value at the window's centre is the mean over the window, so 24 bins × 1390.0 is the background expected there. `absolute_sigma=True` keeps the ± of each bin as given.

**Notice:** the README is saved before any script looks at the window; check 1 passes (14.7 for 18). Counting the sideband rows and scaling by 48 ÷ 40 gives 33 377 ± 200, the lecture's number.

**Ask the room:** which line of the README would you be tempted to change after seeing the peak, and what count in the window would mean "no signal"?

??? note "Answer"
    The window and the range: drawn wider, a peak's foot becomes signal.
    No signal: about 33 359, give or take √33 359 = 183 from the count
    and 200 from the line, √(183² + 200²) = 271 in all.

---

### 3. The window opened: the yield, its ± and its significance { #open }

<!-- 0:24 · 6 min -->

The yield is the count in the window minus the background predicted there; `norm.sf(z)` is the area of the Gaussian beyond z.

```python title="open.py"
import numpy as np
from scipy.stats import norm

m = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=0)


def count(m):
    """Rows in the window, the background the sidebands predict there, its ±."""
    window = np.sum((m >= 1841) & (m < 1889))
    sides = np.sum((m >= 1816) & (m < 1836)) + np.sum((m >= 1894) & (m < 1914))
    return window, 1.2 * sides, 1.2 * np.sqrt(sides)


seen = count(m)[0]
pred, pred_err = 33359, 200                     # printed by sidebands.py
print(f"seen {seen}, predicted {pred} ± {pred_err}")
print(f"yield {seen - pred} ± {np.sqrt(seen + pred_err ** 2):.0f}")
print(f"tail area beyond 3: {norm.sf(3):.5f}; beyond 5: {norm.sf(5):.2e}")
seen, bkg, bkg_err = count(m[:100])             # the first 100 rows
z = (seen - bkg) / np.sqrt(bkg + bkg_err ** 2)
print(f"first 100 rows: seen {seen}, expected {bkg:.1f} ± {bkg_err:.1f}, z = {z:.1f}, tail area {norm.sf(z):.3f}")
```

```text
$ python open.py
seen 55112, predicted 33359 ± 200
yield 21753 ± 308
tail area beyond 3: 0.00135; beyond 5: 2.87e-07
first 100 rows: seen 57, expected 40.8 ± 7.0, z = 1.7, tail area 0.044
```

The ± of the yield: √55 112 from the count in the window and 200 from the line, added in squares, √(55 112 + 200²) = 308. `1.2 * sides`: the window is 48 MeV/c² wide, the two sidebands 40 together; the factor scales the ± too, 1.2 × √34 = 7.0.

**Notice:** the yield's ± (308) and the significance are two different numbers. z divides the excess by what it scatters by with background alone: √40.8 in the window and 7.0 in the expectation, in squares 9.5. 21 753 here and 21 735 in the lecture differ by the background's estimate, the line or the count: 18, a seventeenth of the ±.

**Ask the room:** what happens to both when the sidebands are made half as wide?

??? note "Answer"
    Fewer sideband rows predict the background less well, so its ± grows:
    the ± of the yield grows with it and z falls. In the first 100 rows,
    17 sideband rows instead of 34 would give 2.4 × 17 = 40.8 again, but
    ± 2.4 × √17 = 9.9 in place of 7.0, and z = 16.2 ÷ √(40.8 + 9.9²) = 1.4.

---

### 4. The fit and its pulls, and the same asked of a chat tool { #fit }

<!-- 0:30 · 12 min -->

`curve_fit` with five parameters: the yield, the centre μ and width σ of the Gaussian, and the line's slope and level. `np.sqrt(np.diag(cov))` gives their ±.

```python title="fit.py"
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

m = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=0)
edges = np.arange(1820, 1911, 2)                # 45 bins of 2 MeV/c²
n, _ = np.histogram(m, bins=edges)
x, err = edges[:-1] + 1, np.sqrt(n)


def model(x, n_sig, mu, sigma, a, b):           # candidates per bin of 2 MeV/c²
    peak = n_sig * 2 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    return peak + a * (x - 1865) + b


p, cov = curve_fit(model, x, n, p0=[20000, 1865, 8, 0, 1400], sigma=err, absolute_sigma=True)
e = np.sqrt(np.diag(cov))
pulls = (n - model(x, *p)) / err
print(f"N_sig {p[0]:.0f} ± {e[0]:.0f}, mu {p[1]:.3f} ± {e[1]:.3f}, sigma {p[2]:.3f} ± {e[2]:.3f}")
print(f"chi2 {np.sum(pulls ** 2):.1f} for {len(n) - 5}; pulls within ±2: {np.sum(abs(pulls) <= 2)} of {len(n)}")
print(f"mu against 1864.84 ± 0.04: {(p[1] - 1864.84) / np.hypot(e[1], 0.04):.1f} standard errors")
fig, (top, low) = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1])
top.errorbar(x, n, err, fmt="o", ms=3); top.plot(x, model(x, *p)); top.plot(x, p[3] * (x - 1865) + p[4], "--")
low.bar(x, pulls, width=1.6); low.axhline(2, ls=":"); low.axhline(-2, ls=":")
top.set_ylabel("candidates per 2 MeV/c²"); low.set_ylabel("pull"); low.set_xlabel("mass of the pair (MeV/c²)")
fig.savefig("fit.svg")
```

```text
$ python fit.py
N_sig 20993 ± 276, mu 1864.472 ± 0.096, sigma 7.645 ± 0.099
chi2 53.4 for 40; pulls within ±2: 42 of 45
mu against 1864.84 ± 0.04: -3.5 standard errors
```

![The 45 bins with their error bars, the fitted Gaussian on a line and the line alone dashed; under it the 45 pulls as bars, with dotted lines at plus and minus 2.](img/s11/fit.svg)

`n_sig * 2 / (sigma * √(2π))` is the Gaussian's height in candidates per bin of 2 MeV/c², so `n_sig` is its area in candidates. `np.hypot(a, b)` is √(a² + b²).

Then the same in a new chat, `D0_KPi.csv` attached, as a student types it, word for word:

```text
Fit the D0 mass peak in D0_KPi.csv.
```

And in a second new chat, as a specification:

```text
D0_KPi.csv: 91 583 rows; M is the mass of a K-pi+ pair in MeV/c2. The
selection kept about 1815-1915; two rows lie at 1766.2 and 2453.7.
Histogram M from 1820 to 1910 in 45 bins of 2 MeV/c2, each bin ± sqrt(n).
Fit a Gaussian on a straight line by least squares with those
uncertainties. Report the yield (the Gaussian's area in candidates), the
centre and the width with their ±, chi2 and the degrees of freedom, the
pulls, and the centre against 1864.84 ± 0.04 MeV/c2. Give the code.
```

On the board, beside `fit.py`'s output: the machine's range, its background, its χ² for the degrees of freedom, and its mass against 1864.84 ± 0.04.

The reference: the first prompt, run on 22 December 2026 in three new
sessions of Claude, told to answer as a chat assistant that runs Python,
the file given; run 3 a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code
and fitted a background.

| Run | Range and method | Background | Yield | Mass (MeV/c²) | χ² |
|--|--|--|--|--|--|
| 1 | 1816–1912, unbinned | a line | 21 900 ± 460, two Gaussians | 1864.46 ± 0.10 | 95 for 90, bins of 1 MeV/c² |
| 2 | 1815–1912, unbinned | an exponential | 26 740 ± 980, two Gaussians, the wider one at its limit of 30 MeV/c² | 1864.46 ± 0.10 | 108.5 for 91, bins of 1 MeV/c² |
| 3 | 1815–1914, unbinned | an exponential | 21 281 ± 275 | 1864.47 ± 0.10 | 136.6 for 94, bins of 1 MeV/c² |

**Notice:** without `sigma=` and `absolute_sigma=True`, `curve_fit` rescales the ± to make χ² equal the degrees of freedom: the same file gives 20 993 ± 318 with `sigma=` alone, and 20 849 ± 312 without it.

**Ask the room:** which of the answers do you trust, and what would you check first?

??? note "Answer"
    The one you can redo line by line: the specification fixes the range,
    the bins and the model, so `fit.py` checks it number by number. Check
    first the range and the background, then χ² against the degrees of
    freedom, then the mass in standard errors. The three runs agree on the
    mass to 0.01 and differ in the yield by 5500: run 2's second Gaussian
    grew to 30 MeV/c², the limit its code had set, and took part of the
    background as signal. Its own answer says "quote it as roughly 21 000
    to 27 000". All three put the mass about 0.4 below 1864.84: run 1 calls
    that agreement; runs 2 and 3 name a calibration offset and say they
    did not investigate it.

---

### 5. The closure test: a peak of known yield, fitted 200 times { #closure }

<!-- 0:42 · 7 min -->

`rng.poisson(truth)` draws a count for each bin around the planted model; the same fit then finds the yield in each of 200 such histograms.

```python title="closure.py"
import numpy as np
from scipy.optimize import curve_fit


def model(x, n_sig, mu, sigma, a, b):           # the same model as fit.py
    peak = n_sig * 2 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    return peak + a * (x - 1865) + b


x = np.arange(1821, 1910, 2)                    # the 45 bin centres
truth = model(x, 20000, 1864.4724, 7.6450, -1.50823, 1414.0852)   # 20 000 planted on the fitted line
rng = np.random.default_rng(11)
samples = rng.poisson(truth, size=(200, len(x)))  # 200 simulated histograms
found = []
for n in samples:
    p, cov = curve_fit(model, x, n, p0=[20000, 1865, 8, 0, n[:5].mean()],
                       sigma=np.sqrt(n), absolute_sigma=True)
    found.append((p[0], np.sqrt(cov[0, 0])))
found = np.array(found)
print(f"sample 1: {found[0, 0]:.0f} ± {found[0, 1]:.0f}")
print(f"200 samples: mean {found[:, 0].mean():.0f}, scatter {found[:, 0].std(ddof=1):.0f}")
print("within one ± of 20000:", np.sum(abs(found[:, 0] - 20000) <= found[:, 1]), "of 200")
```

```text
$ python closure.py
sample 1: 19809 ± 273
200 samples: mean 20001, scatter 259
within one ± of 20000: 139 of 200
```

The planted line is the one `fit.py` found (slope −1.508, level 1414.1 at 1865); the lecture's closure-test demo shows the same 200 runs.

**Notice:** check 2 passes: the mean is 1 from 20 000. The scatter, 259, is close to the ± of one fit, 273, and 139 of 200 (70%) lie within one ±, where a Gaussian gives 68%.

**Ask the room:** what would a mean of 19 000 have said about the 20 993 of `fit.py`?

??? note "Answer"
    That the procedure finds about 1000 too few even when the model is
    right: the 20 993 would be low by about as much, and the procedure is
    mended before any result is quoted. A closure test does not show
    that the model fits the data; χ² and the pulls do that. With a peak
    of two widths planted, as the file's peak has, the lecture's test finds
    19 442 on average: 2.8% too few.

---

### 6. The cross-check: one choice changed at a time { #crosscheck }

<!-- 0:49 · 5 min -->

The fixed fit, then the range, the bin width and the background's shape, each changed alone.

```python title="crosscheck.py"
import numpy as np
from scipy.optimize import curve_fit

m = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=0)


def fit(lo, hi, width, c_free=False):
    """The fixed fit with one choice changed: range, bin width, a parabola."""
    edges = np.arange(lo, hi + 0.1, width)
    n, _ = np.histogram(m, bins=edges)
    x, err = edges[:-1] + width / 2, np.sqrt(n)

    def model(x, n_sig, mu, sigma, a, b, c=0):
        peak = n_sig * width / (sigma * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
        return peak + a * (x - 1865) + b + c * (x - 1865) ** 2

    p0 = [20000, 1865, 8, 0, n[:5].mean()] + ([0] if c_free else [])
    p, cov = curve_fit(model, x, n, p0=p0, sigma=err, absolute_sigma=True)
    chi2 = np.sum(((n - model(x, *p)) / err) ** 2)
    print(f"{lo}-{hi}, bins of {width}, parabola {c_free}: N_sig {p[0]:.0f} ± {np.sqrt(cov[0, 0]):.0f},"
          f" mu {p[1]:.2f}, chi2 {chi2:.1f} for {len(n) - len(p)}")


for args in [(1820, 1910, 2), (1830, 1900, 2), (1820, 1910, 3), (1820, 1910, 2, True)]:
    fit(*args)
```

```text
$ python crosscheck.py
1820-1910, bins of 2, parabola False: N_sig 20993 ± 276, mu 1864.47, chi2 53.4 for 40
1830-1900, bins of 2, parabola False: N_sig 20653 ± 304, mu 1864.48, chi2 43.9 for 30
1820-1910, bins of 3, parabola False: N_sig 21017 ± 277, mu 1864.50, chi2 31.1 for 25
1820-1910, bins of 2, parabola True: N_sig 19898 ± 418, mu 1864.46, chi2 43.3 for 39
```

**Notice:** the mass moves by 0.04, half its ±; the yield by up to 1095. Check 3 fails for the parabola: 1095 is more than 3 × 276 = 828. The README says what follows: the fail is reported, and the span of the yields is quoted as the method's ±, about ± 600 here.

**Ask the room:** the parabola lowers χ² by 10.1 for one more parameter. Should it become the fixed model now?

??? note "Answer"
    Not now: changing the model after seeing which one gives the "nicer"
    yield is the choice the README was written to take away. Report both,
    and write the rule for choosing a shape (for example, a parameter is
    added when χ² falls by more than 4) into the procedure of the next
    analysis, before its window is opened.

---

### 7. Library card { #card }

<!-- 0:54 · 3 min, read again during Part 3 -->

Every call of the examples and of the solution below, one line each.

| Call | What it does |
|--|--|
| `uproot.open(path)["DecayTree"]` | a tree (a table) inside a ROOT file |
| `tree.arrays([...], library="np")` | the named columns as NumPy arrays |
| `np.loadtxt(path, delimiter=",", skiprows=1, usecols=0)` | one column of a CSV file as an array, the header skipped |
| `n, edges = np.histogram(m, bins=edges)` | the count in each bin between the given edges |
| `curve_fit(f, x, n, p0=[...], sigma=err, absolute_sigma=True)` | the parameters of `f` with the smallest χ², each point with its ± `err`, searched from `p0`; returns them and their table `cov` |
| `np.sqrt(np.diag(cov))` | the ± of each parameter |
| `norm.sf(z)` (`from scipy.stats import norm`) | the area of the Gaussian beyond z: the tail area |
| `norm.isf(p)` | the z whose tail area is p: `norm.isf(2.87e-7)` is 5.0 |
| `chi2.sf(x, dof)` (`from scipy.stats import chi2`) | the chance of a χ² of x or more for dof degrees of freedom: `chi2.sf(53.4, 40)` is 0.077 |
| `rng = np.random.default_rng(11)` | a random generator with a seed: the same draws on every laptop |
| `rng.poisson(mean, size=(200, 45))` | counts drawn around each mean, 200 times |
| `plt.errorbar(x, n, err, fmt="o")` | points with error bars |
| `plt.subplots(2, 1, sharex=True, height_ratios=[3, 1])` | a large panel over a small one on one x-axis: the fit and its pulls |
| `fig.savefig("fit.svg")` | the figure as a vector file |

??? info "The same fit with iminuit (optional)"
    `iminuit` is the minimiser written at CERN for fits like this one
    (`conda install -n analysis -c conda-forge iminuit`). With `x`, `n`,
    `err` and `model` from `fit.py`:

    ```python
    from iminuit import Minuit
    from iminuit.cost import LeastSquares

    fit = Minuit(LeastSquares(x, n, err, model), n_sig=20000, mu=1865, sigma=8, a=0, b=1400)
    fit.migrad()          # the minimum of chi2
    fit.hesse()           # the ± of each parameter
    print(fit.values["n_sig"], fit.errors["n_sig"], fit.fval)
    ```

---

## Part 3 · The problem { #part-3 }

### 8. How many J/ψ → μ⁺μ⁻ decays are in 100 000 CMS events with two muons, and what mass do they give? { #problem }

<!-- 0:57 · 48 min -->

CMS recorded these events in 2011: in each, two muons, and the mass of the
pair. The J/ψ decays into two muons and has a mass of 3096.900 ± 0.006 MeV
(Particle Data Group). The file is fetched by the code from
`https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv`: CERN Open
Data record 545, CMS, CC0-1.0; 13 935 840 bytes, 100 000 rows, 21 columns:
`Run`, `Event`, then `type`, `E`, `px`, `py`, `pz`, `pt`, `eta`, `phi`,
`Q` for each muon (ending in 1 and 2), and `M`, the pair's mass in GeV. Its
first row has `M` = 17.4922. Nobody in the room has looked at this file's
peak: the procedure written first is the blinding of the lecture.

```python
import os
import urllib.request

URL = "https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv"
if not os.path.exists("Dimuon_DoubleMu.csv"):
    urllib.request.urlretrieve(URL, "Dimuon_DoubleMu.csv")
```

Work in pairs, with any tools, an LLM too: the work is the idea and the checks, not the typing.

1. **Predict** (5 min), on paper, before any code: will the peak be wider
   or narrower than the D⁰'s 7.6 MeV, and will the yield be nearer 500,
   5000 or 50 000? One reason each.
2. **Solve** (28 min). First the procedure in `README.md`, written while
   looking only outside 3.0–3.2 GeV: the rows, the window and sidebands,
   the model and its range, and the checks with their pass marks. Then
   count and subtract; then fit a Gaussian on a line, with the pulls
   under it.
3. **Check the machine's work** (8 min). `jpsi_llm.py` below is an analysis
   of this file: Claude, told to answer as a chat assistant, wrote it on
   22 December 2026 ([how the runs were made](../checks.md#runs)), and three
   lines were then changed by hand. It has five mistakes. Find as many as the time
   allows, at least one by a check of each kind; for each, the check that
   exposes it and its number. Checks to use:
    - **Verify**, the result against its specification:
      the yield against the rows in the window; a closure test with a
      planted yield.
    - **Validate**, the specification against the question:
      the pulls at both ends of the range; χ² against the degrees of
      freedom.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (7 min). The script `jpsi.py`, `environment.yml`, one
   result line in `README.md` under the procedure written first,
   "N<sub>sig</sub> = … ± … (stat) ± … (method); m = … ± … MeV", and the
   check log in `AI_USE.md`.

```python title="jpsi_llm.py"
import os
import urllib.request
import numpy as np
from scipy.optimize import curve_fit

URL = "https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv"
if not os.path.exists("Dimuon_DoubleMu.csv"):
    urllib.request.urlretrieve(URL, "Dimuon_DoubleMu.csv")
M = np.loadtxt("Dimuon_DoubleMu.csv", delimiter=",", skiprows=1, usecols=20)  # GeV
# fit range 2.6-3.5 GeV: the psi(2S) near 3.69 is outside; a first fit failed
edges = np.arange(2.6, 3.5001, 0.01)            # bins of 10 MeV
n, _ = np.histogram(M, bins=edges)
x = edges[:-1] + 0.005


def gauss(x, top, mu, sigma):
    return top * np.exp(-0.5 * ((x - mu) / sigma) ** 2)


p, cov = curve_fit(gauss, x, n, p0=[300, 3.1, 0.03])
e = np.sqrt(np.diag(cov))
N = p[0] * abs(p[2]) * np.sqrt(2 * np.pi)       # the area of the Gaussian
print(f"J/psi decays: {N:.0f} ± {N * e[0] / p[0]:.0f}")
print(f"mass {1000 * p[1]:.1f} ± {1000 * e[1]:.1f} MeV, width {1000 * abs(p[2]):.1f} MeV")
print(f"against 3096.9 MeV: {1000 * p[1] - 3096.9:+.1f} MeV, a calibration effect")
```

```text
$ python jpsi_llm.py
J/psi decays: 70 ± 2
mass 3093.0 ± 0.8 MeV, width 31.0 MeV
against 3096.9 MeV: -3.9 MeV, a calibration effect
```

??? tip "Hint 1: the window and the sidebands"
    The peak is about 30 MeV wide. A window of 3.0–3.2 GeV holds it; two
    sidebands of 0.1 GeV each, 2.8–2.9 and 3.3–3.4 GeV, are together as
    wide as the window, so their count is the background without a factor.

??? tip "Hint 2: from a top to a yield"
    A Gaussian of area N, width σ, drawn in bins of width w, has its top at
    N × w ÷ (σ √(2π)) candidates per bin. Here w = 0.01 GeV.

??? tip "Hint 3: the five mistakes"
    Look at the pulls at 2.6 and at 3.5 GeV; at the number of rows between
    3.0 and 3.2 GeV against 70; at what `curve_fit` is told about each
    bin's ±; at the comment above the range; and at what the −3.9 MeV is
    compared with.

??? note "The five mistakes, their checks and which were planted"
    | Mistake | The check that exposes it | Its number | Made by |
    |--|--|--|--|
    | no background term | the pulls at both ends of the range | +5.7 to +7.1 in the first ten bins, +3.0 to +4.8 in the last ten; χ² 2624 for 87 | planted |
    | the yield without ÷ the bin width | the yield against the rows in the window | 70 against 7283 rows in 3.0–3.2 GeV | planted |
    | no `sigma=`: every bin weighs the same | `sigma=np.sqrt(n), absolute_sigma=True` | with it, still without background: 7149, χ² 2509 | planted |
    | the range chosen after a failed fit, left in a comment | the README written first | none: a choice made after seeing the data | the machine |
    | "a calibration effect" from the statistical ± alone | χ² against the degrees of freedom, and the mass from another shape | the fixed fit: χ² 137.8 for 55; the machine's own first script, a shape with a tail: 3093.9 ± 0.5 MeV | the machine |

    By kind: the count of rows and the closure test verify the procedure;
    the pulls, χ² and the mass from another shape validate its model; the
    README written first fixes the specification before the result is seen.

    A closure test shows the first mistake on its own: 6500 planted on
    the fitted line in 200 samples (seed 11), `jpsi_llm.py`'s procedure
    finds 70.4 on average, 7042 once multiplied by 100: 542 too many, the
    background under the peak counted as signal. The procedure of
    `jpsi.py` finds 6507 on average, scatter 87, 137 of 200 within one ±.

??? note "One solution"
    ```python title="jpsi.py"
    import os
    import urllib.request
    import numpy as np
    from scipy.optimize import curve_fit

    URL = "https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv"
    if not os.path.exists("Dimuon_DoubleMu.csv"):
        urllib.request.urlretrieve(URL, "Dimuon_DoubleMu.csv")
    M = np.loadtxt("Dimuon_DoubleMu.csv", delimiter=",", skiprows=1, usecols=20)  # GeV

    # 1. count and subtract: window 3.0-3.2, sidebands 2.8-2.9 and 3.3-3.4 GeV (README)
    seen = np.sum((M >= 3.0) & (M < 3.2))
    bkg = np.sum((M >= 2.8) & (M < 2.9)) + np.sum((M >= 3.3) & (M < 3.4))   # 0.2 GeV wide, as the window
    print(f"count: seen {seen}, background {bkg}, N_sig {seen - bkg} ± {np.sqrt(seen + bkg):.0f}")

    # 2. fit: a Gaussian on a line, 2.8-3.4 GeV, 60 bins of 10 MeV, each ± √n
    edges = np.arange(2.8, 3.4001, 0.01)
    n, _ = np.histogram(M, bins=edges)
    x, err = edges[:-1] + 0.005, np.sqrt(np.maximum(n, 1))


    def model(x, n_sig, mu, sigma, a, b):           # candidates per bin of 0.01 GeV
        peak = n_sig * 0.01 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
        return peak + a * (x - 3.1) + b


    p, cov = curve_fit(model, x, n, p0=[6000, 3.1, 0.03, 0, 10], sigma=err, absolute_sigma=True)
    e = np.sqrt(np.diag(cov))
    pulls = (n - model(x, *p)) / err
    print(f"fit: N_sig {p[0]:.0f} ± {e[0]:.0f}; mass {1000 * p[1]:.1f} ± {1000 * e[1]:.1f} MeV;"
          f" width {1000 * p[2]:.1f} MeV; chi2 {np.sum(pulls ** 2):.1f} for {len(n) - 5}")
    print(f"rows in 2.8-3.4 GeV: {len(M[(M >= 2.8) & (M < 3.4)])}; largest pulls: {np.sort(pulls)[[0, -1]].round(1)}")
    print(f"mass against 3096.900 ± 0.006 MeV: {(1000 * p[1] - 3096.9) / (1000 * e[1]):.1f} standard errors")
    ```

    ```text
    $ python jpsi.py
    count: seen 7283, background 613, N_sig 6670 ± 89
    fit: N_sig 6511 ± 86; mass 3093.1 ± 0.4 MeV; width 31.1 MeV; chi2 137.8 for 55
    rows in 2.8-3.4 GeV: 8628; largest pulls: [-4.   3.3]
    mass against 3096.900 ± 0.006 MeV: -8.8 standard errors
    ```

    A result line: N<sub>sig</sub> = 6510 ± 90 (stat) ± 160 (method: the
    count's 6670 against the fit's 6511); m = 3093.1 ± 0.4 MeV (stat),
    3.8 MeV below 3096.9. χ² is 137.8 for 55: a Gaussian does not
    describe the peak, whose low side has a tail (the muons radiate
    photons), so the shift is not shown to be the detector's calibration.
    The width, 31.1 MeV, is the detector's resolution: 1.0% of the mass
    here, against 0.4% for the D⁰ (7.6 of 1864.5 MeV).

**With your own project data:** a peak, or any excess over a smooth background. Write the procedure into the README first, then count and subtract, then fit, and run one closure test.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' results { #discuss }

<!-- 1:45 · 15 min -->

Three pairs write their yield and mass on the board, each with its ±.

**Ask the room:** the yields differ between pairs by more than each pair's ±. Why?

??? note "Answer"
    Each pair chose its own window, sidebands, range and model, and the
    ± covers only the scatter of the counts. The span across pairs is the
    method's uncertainty, as in section 6: the count and the fit of the
    solution already differ by 160, about twice the ± of 89.

**Ask the room:** which of the five mistakes took longest to find, and which check found it?

??? note "Answer"
    The pairs' logs answer. The missing background shows in the pulls at
    both ends and in a closure test (7042 found where 6500 were planted);
    the missing ÷ bin width in a comparison with the rows in the window
    (70 against 7283); the range chosen afterwards and the word
    "calibration" in no number at all, only in reading the code and the
    comment.

**Ask the room:** the mass is 8.8 standard errors below 3096.9 MeV. What would show whether that is calibration?

??? note "Answer"
    A shape that describes the peak first (χ² near the degrees of
    freedom), then the same procedure on other known peaks in the same
    file: the ϒ near 9.46 GeV and the Z near 91.19 GeV are in it. A
    calibration shifts all of them by the same fraction; a shape effect
    does not.

A yield is reported with its procedure, written down first, its closure test and its cross-checks; the ± covers only the counts.

---

## Your project (optional) { #project }

<!-- — · 15 min -->

In your project's `README.md`, before the result is looked at: the
question, the rows used, the method, and three checks with their pass
marks. Commit it, so the commit carries the date. The seminar's hand-in
does not depend on it.

---

## Aims practised

- ♻️ **Reproducibility:** both files are fetched from their CERN Open Data
  records by the scripts; the procedure is in `README.md` before the
  window is opened; the closure test's draws have a seed; `environment.yml`
  lists the packages.
- 🔧 **Tool-agnosticism:** the same yield by counting and by fitting, by
  `curve_fit` and (optionally) by `iminuit`; a chat tool's fit is checked
  against `fit.py` number by number.
- ⚙️ **Automation:** `closure.py` fits 200 generated histograms in one
  loop, and `crosscheck.py` runs every variant of the fit from one
  function.
