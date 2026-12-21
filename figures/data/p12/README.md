# P12 data: the copies of 17 December 2026, and the lecture's chain

The three files every number of the week P12 (Reproducible Workflows and
Tests) was computed from, as downloaded on 17 December 2026 (step 0 of the
brief `docs/superpowers/specs/2027-briefs/P12-12-reproducible-workflows-and-tests.md`).
Both addresses are replaced in place every month and past values are
revised, so these copies cannot be downloaded again. `.gitattributes` keeps
their bytes (`-text`): Git on Windows would otherwise rewrite the line ends.

| File | Address | Bytes | sha256 |
|--|--|--|--|
| `GLB.Ts+dSST.csv` | https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv (byte-identical to the Wayback Machine's snapshot of 13 Dec 2026) | 12 890 | `013cf13e48b738c7a15e702c780d85bcc35bb16903e3ad98e88c74850d739b6a` |
| `HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv` | https://www.metoffice.gov.uk/hadobs/hadcrut5/data/HadCRUT.5.2.0.0/analysis/diagnostics/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv | 89 673 | `0374543a368f896c2d9da3ef03630aba1f3b7126fbe6d98f164128456e4ab922` |
| `HadCRUT.5.2.0.0.analysis.summary_series.global.annual.csv` | the same folder, `…global.annual.csv` | 7047 | `ef11ff5df760d5b80a80704379c055e0870e3a4d65aa1b840417ad514ead597c` |

Licences: GISTEMP's page states no licence; it asks for the citation of the
page with the date of access and of Lenssen et al. (2024). HadCRUT5: Open
Government Licence v3, "© British Crown Copyright, Met Office".

`two-teams/` is the lecture's chain (five scripts, `rebuild.sh`, seven
tests, `environment.yml`). `prepare.sh <folder>` makes the lecturer's
scratch copy for the live slides: the chain with the two raw files in
`data/raw/` and one commit.

    bash figures/data/p12/prepare.sh ~/two-teams
    cd ~/two-teams && bash rebuild.sh
