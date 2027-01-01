# P5 · Git and GitHub: every number, computed or quoted

Written by `figures/src/data2027/p5_05_git_and_github.py` on the cache of 2026-12-21 (`~/claude_sessions/data-cache/course2027/p5/`). Do not edit by hand: rerun the script. The values with their full text are in `lectures/content/data2027/p5.json`.

## Data sets

| Data set | Address | Licence | Size | Rows | SHA-256 / pinned commit |
|--|--|--|--|--|--|
| A. The history of ROOT (root-history) | https://github.com/root-project/root.git | LGPL 2.1 or later (file LICENSE) | 104138705 bytes blobless clone of master; 1579007327 bytes full clone; GitHub size 1603993 KiB | 99890 commits | pinned commit eaa32b1fecb69ac0d4168b1790a3ec39ae1c8e3b |
| B. NOAA GML co2_mm_mlo.csv (co2-mlo) | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | made freely available to the public and the scientific community | 38894 bytes | 825 months, 867 lines | 6b9fb4b215dfc1b83c5248c37c2b6b2d87728600bbd920aaee7bc67b144a52a6 |
| C1. datasets/global-temp (repository) | https://github.com/datasets/global-temp.git | CC-BY-4.0 (datapackage.json) | 251.97 KiB received (317 objects) | 78 commits | pinned commit 784072905a12e2185617d6a7dc37038239654a0d |
| C2. global-temp data/monthly.csv | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | CC-BY-4.0 | 81346 bytes | 3883 lines | 1f647f0eaef032213746773ff20431ab72fedd71e074171fc0480d8486960912 |
| D. CERN GitLab lhcb/Moore, atlas/athena (API) | https://gitlab.cern.ch/api/v4/projects/ | public project metadata | 4 API answers | – | see the table below |

Downloaded sources not in the table above (API answers and web pages, each kept in the cache with its SHA-256):

| File in the cache | Address | SHA-256 |
|--|--|--|
| `co2_mm_mlo.csv` | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | `6b9fb4b215dfc1b83c5248c37c2b6b2d87728600bbd920aaee7bc67b144a52a6` |
| `global-temp_monthly.csv` | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | `1f647f0eaef032213746773ff20431ab72fedd71e074171fc0480d8486960912` |
| `api/gh_repo.json` | https://api.github.com/repos/root-project/root | `8208d29e851d67fbea4663272577acb2b808f660673fdfa0403feb967e1f16c6` |
| `api/gh_pr.json` | https://api.github.com/repos/root-project/root/pulls/24588 | `1969376f039a461a33f03b1077784d915ad6dcfba6553ad83c625ab95cd7b3e9` |
| `api/gh_pr_commits.json` | https://api.github.com/repos/root-project/root/pulls/24588/commits?per_page=100 | `561be2ee2f49657f8b74748f33689f0d8d8b6fe2815d2f8c129141fb7db523b5` |
| `api/gh_pr_reviews.json` | https://api.github.com/repos/root-project/root/pulls/24588/reviews?per_page=100 | `21fb5446e6a0c76a504a16866a2c55a2b8380f5f8e6c715298b2189b8c57db28` |
| `api/gh_pr_review_comments.json` | https://api.github.com/repos/root-project/root/pulls/24588/comments?per_page=100 | `5befb2fca3d2fe768140fdc105a8e983ab9073809778304e5ca49a85f07955b8` |
| `api/gh_pr_issue_comments.json` | https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100 | `246d5ad8105d96e175c1e8b562efa3bb9182556479afeb557f2fbc30c388e846` |
| `api/gh_git_first_commit.json` | https://api.github.com/repos/git/git/commits/e83c5163316f89bfbde7d9ab23ca2e25604af290 | `f72712ade0972124603ccd3f9d98bd96c2789a7561e1f6886a64391ebfbab6d0` |
| `api/gl_moore.json` | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore | `632a4942e2d22f8566927d5c1a2fdcf2675e5e23882d7682ba5decda72cebd2d` |
| `api/gl_moore_merged.json` | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore/merge_requests?state=merged&per_page=1 | `eee02614bb7dee7037756ecae72880b330f96c8af692e4ba03af2bcc865dabef` |
| `api/gl_athena.json` | https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena | `ac4ee7887cf20e2a4f79bbb47abdbb6070297f4bfe723bc6d4905fa5cb2f75df` |
| `api/gl_athena_merged.json` | https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena/merge_requests?state=merged&per_page=1 | `bb3ce174f88cebb3108ceed4c251da009782951a326631b58ece3954e4535dab` |
| `web/progit_about_version_control.html` | https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control | `170e2f38031473bf00dc49359dc00771b331094b81d70d8aaff7442453746618` |
| `web/progit_home.html` | https://git-scm.com/book/en/v2 | `aa7cd2c4fab9c893dba154b827b33d82b4341f2d9f01e22966fc2f727f9d2518` |
| `web/progit_short_history.html` | https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git | `63cbde2e63702de9345340e2fe20d487885eefdeada5c324b1309f7acf50aac0` |
| `web/github_blog_39m_secrets.html` | https://github.blog/security/application-security/next-evolution-github-advanced-security/ | `47c2faaf55c52b0b788c97b964f5df3fecdadd76ecef53c8a13746f30fe11078` |
| `web/google_drive_versions.html` | https://support.google.com/drive/answer/2409045?hl=en | `c9f12fccc50b12a72f90a8705888dff514bc83e131102b8e4597b35adce5aced` |
| `web/dropbox_version_history.html` | https://help.dropbox.com/delete-restore/version-history-overview | `f6f2c87cf77349c93638ba244d92ef74571de2211efe7976aed4f424305952af` |
| `api/gh_contributors_p1.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=1 | `4fe3da1190523eccd0ca13e10150173649be7e5cf99784f0944b8daacbb7c59b` |
| `api/gh_contributors_p2.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=2 | `f7841123cc287fbb52a4dd901079f15427d5c7392869676dee51a61c0e8e881e` |
| `api/gh_contributors_p3.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=3 | `622b957132a1a05e790ac56595522c7e5bfa435c61a79bb8095e9028e50a0200` |
| `api/gh_contributors_p4.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=4 | `434f9d2f1b403f0a117456e194d0eeb41abc738a5678b43d6a34f26588251802` |
| `api/gh_contributors_p5.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=5 | `47fd4c7d3f4664ebf5777e5b7b88411329c7ed54771440dcb8c7bf8966c56e17` |
| `api/gh_contributors_p6.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=6 | `8138f9f9818955b008dfdc39d72c3d555e160f28b6744f8d5a897cc6604f2780` |
| `api/gh_contributors_p7.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=7 | `611d920ec7303bb496911af448de3ef69df0ca831dba4b44ca15e64ee9956001` |
| `api/gh_contributors_p8.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=8 | `0453b4f6967d6e1559ac526105d2e47604d947272399ec9be8a668fb30e7febe` |
| `api/gh_contributors_p9.json` | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=9 | `2e69624b6afd31861406b5f845ba881b8645c642e890c3facdfeebae7c325a48` |

## Every number

Agrees: yes = the brief's value; NO = differs (see below); – = the brief gives none.

| Name | Value | Unit | From | How | Brief | Agrees |
|--|--|--|--|--|--|--|
| `root.tip` | eaa32b1fecb69ac0d4168b1790a3ec39ae1c8e3b | commit id | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | the master tip the clone of 21 Dec 2026 holds; every count is at this commit |  | – |
| `root.commits_master` | 99890 | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git rev-list --count <tip> | 99811 | NO |
| `root.tip_committed` | 2026-12-21T12:59:14+01:00 | ISO date | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | committer date of the tip |  | – |
| `root.first_commit.id` | 16d6408 | short id | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | the root commit (no parent) of master | 16d6408 | yes |
| `root.first_commit.date_utc` | 2000-05-16T17:00:58Z | ISO date, UTC | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | author date of the root commit | 2000-05-16T17:00:58 | yes |
| `root.first_commit.author` | Unknown Author |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | author name of the root commit | Unknown Author | yes |
| `root.first_commit.message` | New repository initialized by cvs2svn. |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | subject of the root commit | New repository initialized by cvs2svn. | yes |
| `root.first_commit.log_line` | 16d6408876 2000-05-16 Unknown Author: New repository initialized by cvs2svn. |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git log --reverse --format="%h %ad %an: %s" --date=short \| head -1 (Git 2.56.1) | 16d6408 2000-05-16 Unknown Author: New repository initialized by cvs2svn. | NO |
| `root.roots` | 2 | commits without a parent | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git rev-list --max-parents=0 <tip> |  | – |
| `root.days_first_to_tip` | 9715 | days | calendar | 2026-12-21 (the tip's commit date) minus 16 May 2000 | 9710 | NO |
| `root.commits_per_day` | 10.3 | commits per day | computed | commits ÷ days | 10.3 | yes |
| `root.years` | 26 | years | calendar | 2026 − 2000 (caption of slide 21) | 26 | yes |
| `root.github_size_kib` | 1603993 | KiB (GitHub's `size`) | https://api.github.com/repos/root-project/root | repos/root-project/root, field size |  | – |
| `root.github_size_GB` | 1.64 | GB | https://api.github.com/repos/root-project/root | size × 1024 ÷ 10⁹ | 1.6 | yes |
| `root.forks` | 1653 | forks | https://api.github.com/repos/root-project/root | repos/root-project/root, forks_count | 1645 | NO |
| `root.github_licence_field` | NOASSERTION |  | https://api.github.com/repos/root-project/root | GitHub's licence detection (it cannot name ROOT's licence) |  | – |
| `root.licence` | LGPL-2.1-or-later |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | the file LICENSE at the tip, lines 2 to 4 | LGPL 2.1 or later | yes |
| `root.contributors_with_anonymous` | 720 | entries | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=N | repos/root-project/root/contributors?anon=1, all pages counted | 718 | NO |
| `root.contributors_accounts` | 321 | GitHub accounts | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=N | the same list, type User or Bot |  | – |
| `root.contributors_anonymous` | 399 | entries | https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page=N | the same list, type Anonymous (e-mail addresses GitHub links to no account; one person can appear more than once) |  | – |
| `root.cc20cb7.id` | cc20cb7f84fae10b9cbf67d9c2459b105a0d3270 | commit id | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git log -1 --format=%H |  | – |
| `root.cc20cb7.parent` | 25e9e46 | short id | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | its one parent | 25e9e46 | yes |
| `root.cc20cb7.parents` | 1 | parents | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | count of %P | 1 | yes |
| `root.cc20cb7.author` | Robert Hatcher |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | %an | Robert Hatcher | yes |
| `root.cc20cb7.committer` | GitHub |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | %cn | GitHub | yes |
| `root.cc20cb7.author_date_local` | 2026-12-15T04:12:27-06:00 | ISO date with zone | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | %aI: the zone git show prints |  | – |
| `root.cc20cb7.author_date_utc` | 2026-12-15 10:12:27 | UTC | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | %aI converted to UTC | 2026-12-15 10:12:27 | yes |
| `root.cc20cb7.show_date_line` | Date:   Tue Dec 15 04:12:27 2026 -0600 |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git show --stat cc20cb7, Git 2.56.1 | Date:   Tue Dec 15 10:12:27 2026 | NO |
| `root.cc20cb7.message` | ["[core] Fix Y2038 overflow in TTimeStamp", "", "* TTimeStamp: fix year-2038 overflow", "* TTimeStamp: fix leap days before 1970", "* TTimeStamp: fix spuriou… | lines | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | %B |  | – |
| `root.cc20cb7.stat` | [" core/base/inc/TTimeStamp.h         \|  28 +++--", " core/base/src/TTimeStamp.cxx       \|  73 ++++++++-----", " core/base/test/CMakeLists.txt      \|   2 … | lines | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git show --stat cc20cb7 |  | – |
| `root.cc20cb7.numstat` | {"core/base/inc/TTimeStamp.h": [19, 9], "core/base/src/TTimeStamp.cxx": [47, 26], "core/base/test/CMakeLists.txt": [2, 0], "core/base/test/TTimeStampTests.cx… | [insertions, deletions] per file | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git show --numstat | {"core/base/inc/TTimeStamp.h": [19, 9], "core/base/src/TTimeStamp.cxx": [47, 26], "core/base/test/CMakeLists.txt": [2, 0], "core/base/test/TTimeStampTests.cx… | yes |
| `root.cc20cb7.files` | 4 | files | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | numstat rows | 4 | yes |
| `root.cc20cb7.insertions` | 271 | lines | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | sum of numstat | 271 | yes |
| `root.cc20cb7.deletions` | 35 | lines | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | sum of numstat | 35 | yes |
| `root.cc20cb7.oneline` | {"2.56 blobless": "cc20cb7f84 [core] Fix Y2038 overflow in TTimeStamp", "2.56 full": "cc20cb7f84 [core] Fix Y2038 overflow in TTimeStamp", "2.47.3 full": "cc… |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git log --oneline -1 cc20cb7 on the clones (Git picks the width of the short id from the number of objects) | cc20cb7 [core] Fix Y2038 overflow in TTimeStamp | NO |
| `root.TTimeStamp.line55_after` |    Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow) |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | line 55 at cc20cb7 |    Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow) | yes |
| `root.TTimeStamp.line55_before` |    Int_t  fSec;      // seconds |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | line 55 at 25e9e46 |    Int_t  fSec;      // seconds | yes |
| `root.TTimeStamp.line2` | // Author: R. Hatcher   30/9/2001 |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | line 2 at cc20cb7 | // Author: R. Hatcher   30/9/2001 | yes |
| `root.TTimeStamp.first_hunk` | ["@@ -52,8 +52,8 @@ friend Bool_t operator> (const TTimeStamp &lhs, const TTimeStamp &rhs);", " friend Bool_t operator>=(const TTimeStamp &lhs, const TTimeSt… | lines | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git diff 25e9e46 cc20cb7 -- TTimeStamp.h, the first block |  | – |
| `root.TTimeStamp.first_hunk_removed_added` | [2, 2] | [removed, added] | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | lines of the first block starting - and + | [2, 2] | yes |
| `root.TTimeStamp.commits_at_path` | 14 | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git log <tip> -- core/base/inc/TTimeStamp.h | 14 | yes |
| `root.TTimeStamp.oldest_at_path` | 2008-04-03 | date | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | the oldest of them | 2008-04-03 | yes |
| `root.TTimeStamp.commits_follow` | 38 | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git log --follow <tip> -- core/base/inc/TTimeStamp.h |  | – |
| `root.blame_line55` | cc20cb7f84 (Robert Hatcher 2026-12-15 04:12:27 -0600 55)    Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow) |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git blame -L 55,55 <tip> -- core/base/inc/TTimeStamp.h (Git 2.56.1, blobless clone) | cc20cb7… (Robert Hatcher 2026-12-15 … 55) Long64_t fSec; … | NO |
| `root.blame_line55_full` | cc20cb7f84 (Robert Hatcher 2026-12-15 04:12:27 -0600 55)    Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow) |  | full bare clone of master, eaa32b1fec | the same on the full clone |  | – |
| `root.blame_line55_before` | be442dcd8c base/inc/TTimeStamp.h (Rene Brun 2005-06-22 20:18:12 +0000 55)    Int_t  fSec;      // seconds |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git blame -L 55,55 25e9e46: who last wrote `Int_t  fSec` before cc20cb7 |  | – |
| `root.pr.branch_commits` | [{"id": "bb5f057", "parents": ["e9d8214"], "author": "Robert Hatcher", "author_utc": "2026-12-11 20:18", "committer_utc": "2026-12-11 20:18", "subject": "TTi… | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec plus refs/pull/24588/head | git log --reverse refs/pull/24588/head ^master (times in UTC) |  | – |
| `root.pr.branch_count` | 7 | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | rows of the list above | 7 | yes |
| `root.pr.merge_on_branch` | 2e0f1ad parents f8dd03b 0769ce4 |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | the one commit with two parents on the branch | 2e0f1ad parents f8dd03b 0769ce4 | yes |
| `root.pr.merge_on_branch_message` | ["update commit message", "Merge branch 'rhatcher/fix_year_2038' of github.com:nusense/root into rhatcher/fix_year_2038"] | lines | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | its full message |  | – |
| `root.pr.same_tree_0769ce4_f8dd03b_2e0f1ad` | True |  | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | the three commits have the same tree: f8dd03b is 0769ce4 with its message reworded (same author time, later committer time), and the merge 2e0f1ad joins the … |  | – |
| `root.pr.add_unit_tests` | {"core/base/test/CMakeLists.txt": [2, 0], "core/base/test/TTimeStampTests.cxx": [203, 0]} | [insertions, deletions] | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git show --numstat 138c42e | {"core/base/test/TTimeStampTests.cxx": [203, 0], "core/base/test/CMakeLists.txt": [2, 0]} | yes |
| `root.pr.merge_base` | e9d8214 | short id | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git merge-base master refs/pull/24588/head | e9d8214 | yes |
| `root.pr.merge_base_date_utc` | 2026-12-10 19:39 | UTC | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | its committer date | 2026-12-10 19:39 | yes |
| `root.pr.commits_base_to_parent` | 54 | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git rev-list --count e9d8214..25e9e46 (25e9e46 included, e9d8214 not) | 54 | yes |
| `root.pr.title` | [core] Widen TTimeStamp::fSec to Long64_t to fix the year-2038 overflow |  | https://api.github.com/repos/root-project/root/pulls/24588 | pulls/24588, title | [core] Widen TTimeStamp::fSec to Long64_t to fix the year-2038 overflow | yes |
| `root.pr.from` | nusense:rhatcher/fix_year_2038 |  | https://api.github.com/repos/root-project/root/pulls/24588 | head.label | nusense:rhatcher/fix_year_2038 | yes |
| `root.pr.into` | root-project:master |  | https://api.github.com/repos/root-project/root/pulls/24588 | base | root-project:master | yes |
| `root.pr.into_repo` | root-project/root |  | https://api.github.com/repos/root-project/root/pulls/24588 | base.repo.full_name |  | – |
| `root.pr.into_branch` | master |  | https://api.github.com/repos/root-project/root/pulls/24588 | base.ref |  | – |
| `root.pr.from_repo` | nusense/root |  | https://api.github.com/repos/root-project/root/pulls/24588 | head.repo.full_name |  | – |
| `root.pr.from_branch` | rhatcher/fix_year_2038 |  | https://api.github.com/repos/root-project/root/pulls/24588 | head.ref |  | – |
| `root.pr.opened_by` | nusense |  | https://api.github.com/repos/root-project/root/pulls/24588 | user.login |  | – |
| `root.pr.created_utc` | 2026-12-11T21:22:40Z | UTC | https://api.github.com/repos/root-project/root/pulls/24588 | created_at | 2026-12-11 21:22 | yes |
| `root.pr.merged_utc` | 2026-12-15T10:12:28Z | UTC | https://api.github.com/repos/root-project/root/pulls/24588 | merged_at | 2026-12-15 10:12 | yes |
| `root.pr.merged_by` | jblomer |  | https://api.github.com/repos/root-project/root/pulls/24588 | merged_by.login | jblomer | yes |
| `root.pr.commits` | 7 | commits | https://api.github.com/repos/root-project/root/pulls/24588 | commits | 7 | yes |
| `root.pr.files_add_del` | [4, 271, 35] | [files, +, −] | https://api.github.com/repos/root-project/root/pulls/24588 | changed_files, additions, deletions | [4, 271, 35] | yes |
| `root.pr.commits_when_opened` | 3 | commits | https://api.github.com/repos/root-project/root/pulls/24588 + clone | branch commits with a committer time before created_at | 3 | yes |
| `root.pr.open_for` | 3 d 12 h 49 min 48 s |  | https://api.github.com/repos/root-project/root/pulls/24588 | merged_at − created_at | 3 d 12 h 50 min | yes |
| `root.pr.reviews` | [{"user": "jblomer", "state": "COMMENTED", "utc": "2026-12-12T12:08:55Z", "body": "Many thanks for working on this!\n\nYes, please add the unit test to the P… |  | https://api.github.com/repos/root-project/root/pulls/24588/reviews?per_page=100 | pulls/24588/reviews |  | – |
| `root.pr.opened_to_approved` | 2 d 21 h 43 min 31 s |  | https://api.github.com/repos/root-project/root/pulls/24588 | approval − created_at | 2 d 21 h 44 min | yes |
| `root.pr.approved_utc` | 2026-12-14T19:06:11Z | UTC | https://api.github.com/repos/root-project/root/pulls/24588/reviews?per_page=100 | the APPROVED review | 2026-12-14 19:06 | yes |
| `root.pr.line_comments` | [{"user": "jblomer", "utc": "2026-12-14T15:07:18Z", "path": "core/base/inc/TTimeStamp.h", "body": "Split in multiple lines."}] |  | https://api.github.com/repos/root-project/root/pulls/24588/comments?per_page=100 | pulls/24588/comments |  | – |
| `root.pr.tests` | 3869 | tests | https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100 | the bot's 'Test Results' comment | 3869 | yes |
| `root.pr.test_runs` | 75886 | runs | https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100 | the same comment | 75886 | yes |
| `root.pr.tests_failed` | 0 | failed | https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100 | the ❌ counts | 0 | yes |
| `root.pr.tests_for_commit` | 2e0f1ad2 |  | https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100 | 'Results for commit …' in the same comment |  | – |
| `root.pr.other_comments` | [{"user": "nusense", "utc": "2026-12-14T22:29:07Z", "body": "Is this \"squash merge\" something I'm supposed to do?  Or part of the ROOT workflow?\r\nIf me, … |  | https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100 | issues/24588/comments without the bot |  | – |
| `root.halving_chain` | [99890, 49945, 24973, 12487, 6244, 3122, 1561, 781, 391, 196, 98, 49, 25, 13, 7, 4, 2, 1] | commits left | computed | ceil(k ÷ 2) from the count to 1 | [99811, 49906, 24953, 12477, 6239, 3120, 1560, 780, 390, 195, 98, 49, 25, 13, 7, 4, 2, 1] | NO |
| `root.halvings` | 17 | tests | computed | steps of the chain | 17 | yes |
| `root.bisect.candidates` | 99889 | commits | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git rev-list --count <tip> ^16d6408: every commit but the one known to be right |  | – |
| `root.bisect.first_test` | ["cf454c266d", 49897, 49991, 49896, 16] | [commit, commits up to it, left if right, left if wrong, steps after it] | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | git rev-list --bisect-vars <tip> ^16d6408; Git prints the larger of the two counts, 'left to test after this' |  | – |
| `root.bisect.a_commit_at_the_half` | ["9813ecf7df", 49945] | [commit, commits up to it] | blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec | a commit at the half exists; Git takes the first it finds within 1 part in 1024 of the half (function approx_halfway, bisect.c): \|2 x commits up to it - all… |  | – |
| `root.bisect.off_the_half` | [95, 97.5] | [\|2 x 49897 - 99889\|, 99889 / 1024] | computed | the first is smaller, so the commit is accepted |  | – |
| `pow2.16_17` | [65536, 131072] |  | computed | 2¹⁶, 2¹⁷ | [65536, 131072] | yes |
| `halving.16` | [16, 8, 4, 2, 1] | commits left | computed | 16 halved to 1 | [16, 8, 4, 2, 1] | yes |
| `y2038.max_int32` | 2147483647 | s | computed | 2³¹ − 1 | 2147483647 | yes |
| `y2038.patterns_3bit` | [8, 7] | [patterns, largest] | computed | 2³, 2³ − 1 | [8, 7] | yes |
| `y2038.days_remainder` | [24855, 11647] | [days, s] | computed | divmod(2³¹ − 1, 86 400) | [24855, 11647] | yes |
| `y2038.remainder_hms` | [3, 14, 7] | [h, min, s] | computed | 11 647 s split | [3, 14, 7] | yes |
| `y2038.end` | 2038-01-19 03:14:07 UTC |  | computed | 1 Jan 1970 + 2³¹ − 1 s | 2038-01-19 03:14:07 UTC | yes |
| `y2038.wrap` | 1901-12-13 20:45:52 UTC |  | computed | 1 Jan 1970 − 2³¹ s | 1901-12-13 20:45:52 UTC | yes |
| `y2038.min_int32` | -2147483648 | s | computed | −2³¹ | -2147483648 | yes |
| `y2038.int64_years` | 292.3 | billion years | computed | (2⁶³ − 1) ÷ (365.25 × 86 400 s) | 292 | yes |
| `y2038.hatcher_years` | 25 | years | computed | 2026 − 2001 (line 2 of the header, 30/9/2001) | 25 | yes |
| `co2.lines` | 867 | lines | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | lines of the file | 865 | NO |
| `co2.hash_lines` | 41 | lines | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | lines starting # | 40 | NO |
| `co2.months` | 825 | rows | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | data rows | 824 | NO |
| `co2.bytes` | 38894 | bytes | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | file size | 38821 | NO |
| `co2.first_last` | ["1958-03", "2026-11"] |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | first and last row | ["1958-03", "2026-10"] | NO |
| `co2.marks` | {"ndays=-1": 195, "sdev=-9.99": 196, "unc=-0.99": 194, "average<0": 0} | rows | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | rows carrying each mark |  | – |
| `co2.licence_line` | made freely available to the public and the scientific community |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | the header's 'USE OF NOAA GML DATA' paragraph |  | – |
| `co2.citation_request` | please include relevant citation text in publications |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | the same paragraph (it names no citation text) |  | – |
| `co2.maker` | C. David Keeling (SIO), March 1958 to April 1974; NOAA GML after |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | the header |  | – |
| `co2.marks_meaning` | negative stdev and uncertainty = interpolated month |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | the header |  | – |
| `co2.file_creation` | Wed Dec 16 14:31:02 2026 |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | the header |  | – |
| `co2.2024_average` | ["422.80", "424.55", "425.38", "426.51", "426.90", "426.91", "425.55", "422.99", "422.03", "422.38", "423.85", "425.40"] | ppm | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | column average, the twelve rows of 2024 | ["422.80", "424.55", "425.38", "426.51", "426.90", "426.91", "425.55", "422.99", "422.03", "422.38", "423.85", "425.40"] | yes |
| `co2.2024_ndays_range` | [18, 29] | days | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | min and max of ndays in 2024 | [18, 29] | yes |
| `co2.2024_marks` | 0 | rows | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | rows of 2024 with any mark | 0 | yes |
| `co2.table_lines` | 13 | lines | computed from https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | header + 12 rows | 13 | yes |
| `co2.table_bytes` | 194 | bytes | computed | UTF-8, LF line ends | 194 | yes |
| `co2.row_verbatim` | 2024-06;426,91 |  | computed | row 7 of the table (June) | 2024-06;426,91 | yes |
| `co2.sum_2024` | 5095.25 | ppm | computed | sum of the twelve values | 5095.25 | yes |
| `co2.mean_2024` | 424.60 | ppm | computed | sum ÷ 12, two decimals | 424.60 | yes |
| `co2.sum_june_429.61` | 5097.95 | ppm | computed | the sum with June as 429.61 | 5097.95 | yes |
| `co2.mean_june_429.61` | 424.83 | ppm | computed | ÷ 12 | 424.83 | yes |
| `co2.hash_object` | 6c0d1c063f734e0814164f4f620c219269867ec5 | SHA-1 | computed | Git's blob id: SHA-1 of 'blob 194\0' + the bytes (checked against git hash-object in the replay) | 6c0d1c063f734e0814164f4f620c219269867ec5 | yes |
| `co2.hash_object_june_429.61` | 28bc89882b2cb6f4d36df41d411ad0f673566814 | SHA-1 | computed | the same, June typed 429,61 | 28bc89882b2cb6f4d36df41d411ad0f673566814 | yes |
| `practice.script_lines_bytes` | [9, 257] | [lines, bytes] | computed | scripts/mean_co2.py as in the brief | [9, 257] | yes |
| `practice.script_longest_line` | [53, 7] | [characters, line] | computed |  | [53, 7] | yes |
| `practice.readme_lines_bytes` | [8, 289] | [lines, bytes] | computed | README.md | [8, 289] | yes |
| `practice.resolved_line_chars` | 89 | characters | computed | line 3 after the merge | 89 | yes |
| `practice.git_version` | 2.56.1 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | git --version of the replay | 2.56.1 | yes |
| `practice.ids_same_in_two_folders` | True |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | the 13 full ids of run A equal those of run B | True | yes |
| `practice.ids` | {"aad8806": "aad8806", "f89c96f": "f89c96f", "2e63716": "2e63716", "ad42fb5": "ad42fb5", "007e2ba": "007e2ba", "2bf681e": "2bf681e", "983a52e": "983a52e", "2… | short ids | replay of the story of brief 1.1 B with Git 2.56.1, two folders | git rev-parse --short HEAD after each commit; key = the brief's id | {"aad8806": "aad8806", "f89c96f": "f89c96f", "2e63716": "2e63716", "ad42fb5": "ad42fb5", "007e2ba": "007e2ba", "2bf681e": "2bf681e", "983a52e": "983a52e", "2… | yes |
| `practice.commit_count` | 13 | commits | replay of the story of brief 1.1 B with Git 2.56.1, two folders | git rev-list --count HEAD at the end | 13 | yes |
| `practice.out.agent_clean_f` | Removing data/raw/co2_2024_clean.csv |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_clean_n` | Would remove data/raw/co2_2024_clean.csv |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_diff_stat` |  README.md             \|  1 + ⏎  data/raw/co2_2024.csv \| 26 +++++++++++++------------- ⏎  2 files changed, 14 insertions(+), 13 deletions(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_diff_stat_raw` |  data/raw/co2_2024.csv \| 26 +++++++++++++------------- ⏎  1 file changed, 13 insertions(+), 13 deletions(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_status` |  M README.md ⏎  M data/raw/co2_2024.csv ⏎ ?? data/raw/co2_2024_clean.csv |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_status_raw` |  M data/raw/co2_2024.csv ⏎ ?? data/raw/co2_2024_clean.csv |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_status_raw_after_clean` |  |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.agent_status_raw_after_restore` | ?? data/raw/co2_2024_clean.csv |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.blame_line7` | 2bf681e (Tomas 2027-10-05 11:30:00 +0300 7) 2024-06;429,61 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.blame_line7_old_git` | 2bf681ef (Tomas 2027-10-05 11:30:00 +0300 7) 2024-06;429,61 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_1` | [main (root-commit) aad8806] Add the README ⏎  1 file changed, 8 insertions(+) ⏎  create mode 100644 README.md |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_2` | [main f89c96f] Add the table of 2024 and the script ⏎  2 files changed, 22 insertions(+) ⏎  create mode 100644 data/raw/co2_2024.csv ⏎  create mode 100644 sc… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_3` | [main 2e63716] Give the mean of 2024 in the README ⏎  1 file changed, 4 insertions(+) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_4` | [main ad42fb5] Remove the raw table, the README has the mean ⏎  1 file changed, 13 deletions(-) ⏎  delete mode 100644 data/raw/co2_2024.csv |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_env` | [main 19c1ff3] Save my settings ⏎  1 file changed, 1 insertion(+) ⏎  create mode 100644 .env |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_gitignore` | [main 099722d] Add .gitignore ⏎  1 file changed, 4 insertions(+) ⏎  create mode 100644 .gitignore |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_merge` | [main 027d3e9] Merge branch 'main' of github.com:smilte-example/co2-2024 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_rm_env` | [main 88d29a4] Remove the key ⏎  1 file changed, 1 deletion(-) ⏎  delete mode 100644 .env |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_smilte_unit` | [main 2e9914a] Give the unit in the first paragraph ⏎  1 file changed, 1 insertion(+), 1 deletion(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_tomas_1` | [main 2bf681e] Correct June to 429,61 ⏎  1 file changed, 1 insertion(+), 1 deletion(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.commit_tomas_2` | [main 983a52e] Say where Mauna Loa is in the README ⏎  1 file changed, 1 insertion(+), 1 deletion(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.diff_result` | diff --git a/README.md b/README.md ⏎ index f76f39b..33320bd 100644 ⏎ --- a/README.md ⏎ +++ b/README.md ⏎ @@ -6,3 +6,7 @@ The twelve monthly means of 2024 and… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.hash_object` | 6c0d1c063f734e0814164f4f620c219269867ec5 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.init` | Initialized empty Git repository in /Users/smilte/co2-2024/.git/ |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_3` | 2e63716 (HEAD -> main) Give the mean of 2024 in the README ⏎ f89c96f Add the table of 2024 and the script ⏎ aad8806 Add the README |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_before_revert` | ad42fb5 (HEAD -> main, origin/main) Remove the raw table, the README has the mean ⏎ 2e63716 Give the mean of 2024 in the README ⏎ f89c96f Add the table of 20… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_env` | 88d29a4 Remove the key ⏎ 19c1ff3 Save my settings |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_final` | 29b6ce8 Revert "Correct June to 429,61" ⏎ 099722d Add .gitignore ⏎ 88d29a4 Remove the key ⏎ 19c1ff3 Save my settings ⏎ 027d3e9 Merge branch 'main' of github.… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_graph` | *   027d3e9 Merge branch 'main' of github.com:smilte-example/co2-2024 ⏎ \|\   ⏎ \| * 983a52e Say where Mauna Loa is in the README ⏎ * \| 2e9914a Give the uni… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_graph_4` | *   027d3e9 (HEAD -> main, origin/main, origin/HEAD) Merge branch 'main' of github.com:smilte-example/co2-2024 ⏎ \|\   ⏎ \| * 983a52e Say where Mauna Loa is … |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_raw` | 2bf681e Correct June to 429,61 ⏎ 007e2ba Revert "Remove the raw table, the README has the mean" ⏎ ad42fb5 Remove the raw table, the README has the mean ⏎ f89… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.log_two_names` | 027d3e9 (HEAD -> fix-unit, origin/main, origin/HEAD, main) Merge branch 'main' of github.com:smilte-example/co2-2024 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.merge_msg_before_fix` | Merge branch 'main' of <folder of the run>/remote/co2-2024 ⏎  ⏎ # Conflicts: ⏎ #	README.md ⏎  |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.merge_parents` | 027d3e9 parents: 2e9914a 983a52e |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.new_readme_tail` | Mean of 2024: 424.60 ppm (12 months). |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.old_git_version` | 2.47.3 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.old_readme_tail` | Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`. |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_after_commit` |  M README.md |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_after_restore` |  |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_after_restore_long` | On branch main ⏎ nothing to commit, working tree clean |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_both` | MM README.md |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_both_long` | On branch main ⏎ Changes to be committed: ⏎   (use "git restore --staged <file>..." to unstage) ⏎ 	modified:   README.md ⏎  ⏎ Changes not staged for commit: … |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_edited` |  M README.md |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_edited_long` | On branch main ⏎ Changes not staged for commit: ⏎   (use "git add <file>..." to update what will be committed) ⏎   (use "git restore <file>..." to discard ch… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_pending_stat` |  README.md \| 2 ++ ⏎  1 file changed, 2 insertions(+) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_staged` | M  README.md |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.places_staged_long` | On branch main ⏎ Changes to be committed: ⏎   (use "git restore --staged <file>..." to unstage) ⏎ 	modified:   README.md ⏎  |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.pull_conflict` | Auto-merging README.md ⏎ CONFLICT (content): Merge conflict in README.md ⏎ Automatic merge failed; fix conflicts and then commit the result. |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.pull_ff` | Updating 007e2ba..2bf681e ⏎ Fast-forward ⏎  data/raw/co2_2024.csv \| 2 +- ⏎  1 file changed, 1 insertion(+), 1 deletion(-) ⏎ From github.com:smilte-example/c… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.pull_without_rebase_setting` | From github.com:smilte-example/co2-2024 ⏎    2bf681e..983a52e  main       -> origin/main ⏎ hint: You have divergent branches and need to specify how to recon… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_1` | branch 'main' set up to track 'origin/main'. ⏎ To git@github.com:smilte-example/co2-2024.git ⏎  * [new branch]      main -> main |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_4` | To git@github.com:smilte-example/co2-2024.git ⏎    2e63716..ad42fb5  main -> main |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_5` | To git@github.com:smilte-example/co2-2024.git ⏎    ad42fb5..007e2ba  main -> main |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_merge` | To git@github.com:smilte-example/co2-2024.git ⏎    983a52e..027d3e9  main -> main |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_refused` | To git@github.com:smilte-example/co2-2024.git ⏎  ! [rejected]        main -> main (fetch first) ⏎ error: failed to push some refs to 'git@github.com:smilte-e… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_tomas_1` | To git@github.com:smilte-example/co2-2024.git ⏎    007e2ba..2bf681e  main -> main |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.push_tomas_2` | To git@github.com:smilte-example/co2-2024.git ⏎    2bf681e..983a52e  main -> main |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_after_check` | 12 424.6 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_after_pull` | 12 424.83 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_after_remove` | FileNotFoundError: [Errno 2] No such file or directory: 'data/raw/co2_2024.csv' |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_after_revert` | 12 424.6 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_final` | 12 424.6 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_first` | 12 424.6 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.python_tomas` | 12 424.83 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.quickcheck_status` |  M scripts/mean_co2.py |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.readme_conflict` | # CO2 at Mauna Loa, 2024 ⏎  ⏎ <<<<<<< HEAD ⏎ The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them. ⏎ ======= ⏎ Monthly mean CO2 a… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.restore_equals_staged` | True |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.restore_slide_stat` |  README.md \| 2 -- ⏎  1 file changed, 2 deletions(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.restore_slide_status` | On branch main ⏎ Your branch is up to date with 'origin/main'. ⏎  ⏎ nothing to commit, working tree clean |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.rev_list_count` | 13 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.revert_1` | [main 007e2ba] Revert "Remove the raw table, the README has the mean" ⏎  Date: Tue Oct 5 10:35:00 2027 +0300 ⏎  1 file changed, 13 insertions(+) ⏎  create mo… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.revert_june` | [main 29b6ce8] Revert "Correct June to 429,61" ⏎  Date: Tue Oct 5 12:05:00 2027 +0300 ⏎  1 file changed, 1 insertion(+), 1 deletion(-) |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.show_env` | LLM_API_KEY=abc123-not-a-real-key |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.show_removed` | commit ad42fb5caa3d80a4d70356ee240960f3e17b2035 ⏎ Author: Smiltė <smilte@example.org> ⏎ Date:   Tue Oct 5 10:30:00 2027 +0300 ⏎  ⏎     Remove the raw table, … |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.show_tomas` | commit 2bf681efde4fda2056185c6e7a1b98be06dc2a09 ⏎ Author: Tomas <tomas@example.org> ⏎ Date:   Tue Oct 5 11:30:00 2027 +0300 ⏎  ⏎     Correct June to 429,61 ⏎… |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.snapshot_lines` | 30 |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.status_after_add` | A  README.md ⏎ ?? data/ ⏎ ?? scripts/ |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.status_after_gitignore` | ?? .gitignore |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.status_after_push` | On branch main ⏎ Your branch is up to date with 'origin/main'. ⏎  ⏎ nothing to commit, working tree clean |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.status_before_gitignore` | ?? .env ⏎ ?? results/ |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.status_conflict` | UU README.md |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.status_untracked` | ?? README.md ⏎ ?? data/ ⏎ ?? scripts/ |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.switch_create` | Switched to a new branch 'fix-unit' |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.out.tomas_clone` | Cloning into 'co2-2024'... ⏎ done. |  | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Git's or Python's output, temp path written as the brief's |  | – |
| `practice.places.versions` | [{"label": "v1", "lines": 8, "last_line": "Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`."}, {"label": "v2", "lines": 12, "last_line": "Mean of… | [label, lines, last line] | replay of the story of brief 1.1 B with Git 2.56.1, two folders | README.md read from the working folder after each edit of the replay |  | – |
| `practice.places.laptop` | [[null, "v2", "v1", ["aad8806", "f89c96f"], " M README.md"], ["add", "v2", "v2", ["aad8806", "f89c96f"], "M  README.md"], ["edit", "v3", "v2", ["aad8806", "f… | [step, working folder, staging area, commits, git status --short] | replay of the story of brief 1.1 B with Git 2.56.1, two folders | the folder, git show :README.md, git log and git status after each step (GitPlaces, slide 19) |  | – |
| `practice.places.github` | [[null, []], ["push", ["aad8806", "f89c96f", "2e63716"]]] | [step, commits on the remote] | replay of the story of brief 1.1 B with Git 2.56.1, two folders | git log in the bare remote before and after the first push (GitPlaces) |  | – |
| `practice.commits` | [["aad8806", [], "Smiltė", "10:00", null], ["f89c96f", ["aad8806"], "Smiltė", "10:10", null], ["2e63716", ["f89c96f"], "Smiltė", "10:20", null], ["ad42fb5", … | [id, parents, author, minute, reverts] | replay of the story of brief 1.1 B with Git 2.56.1, two folders | git show of the 13 commits; the minute is the replay's clock, checked against Git's author date |  | – |
| `practice.push_order` | [["tomas-first", [["Tomas", "983a52e", true], ["Smiltė", "2e9914a", false]], ["2bf681e", "983a52e"]], ["smilte-first", [["Smiltė", "2e9914a", true], ["Tomas"… | [order, [who, commit, accepted], commits on GitHub after] | replay of the story of brief 1.1 B with Git 2.56.1, two folders | git push in both orders, in copies of the three repositories with the remote set back to 2bf681e; 'tomas-first' is checked against practice.out.push_tomas_2 … |  | – |
| `practice.merge_cases` | [["line-1", "3be0d86", false, ["2e9914a", "3be0d86"]], ["line-3", "983a52e", true, null], ["new-line-4", "8f65ba2", true, null], ["line-12", "e238cb4", false… | [case, Tomas's commit, conflict, parents of the merge commit] | replay of the story of brief 1.1 B with Git 2.56.1, two folders | Tomas's 11:40 commit edits the README of 2bf681e in four places, Smiltė (2e9914a, line 3) pulls at 11:55; git pull in copies of the three repositories; 'line… |  | – |
| `commit_id.ids` | {"0-0-0": "f89c96fc03393f93ef43b5db772f60b3b0c27ae4", "0-0-1": "5bc6eec20a281a11f82c4086111e3d13c0d282b5", "0-1-0": "64fb60e33d53d4d1a9de34424aef11fb8f49cf04… | SHA-1 | computed with Git and with hashlib | git commit-tree in a scratch repository after aad8806: June ['426,91', '426,90', '429,61'] x who and when ['Smiltė 10:10', 'Tomas 10:11'] x why ['Add the tab… |  | – |
| `commit_id.june` | [["426,91", "6c0d1c063f734e0814164f4f620c219269867ec5", 194, "12 424.6"], ["426,90", "55d0bb81c5f52213f761f45ccc2e44b680c9c973", 194, "12 424.6"], ["429,61",… | [June, blob id, bytes, the script prints] | computed with Git and with hashlib | git hash-object and python scripts/mean_co2.py for each table |  | – |
| `commit_id.digits_differing` | {"0-0-0": 0, "0-0-1": 36, "0-1-0": 38, "0-1-1": 37, "1-0-0": 36, "1-0-1": 38, "1-1-0": 40, "1-1-1": 35, "2-0-0": 38, "2-0-1": 37, "2-1-0": 37, "2-1-1": 38} | of 40 hexadecimal digits | computed | digits of each id that differ from f89c96f's, place by place |  | – |
| `commit_id.blob_digits_differing_429_61` | 39 | of 40 hexadecimal digits | computed | the file's id with June 426,91 against 429,61 |  | – |
| `tz.vilnius_2027-10-05` | +0300 | UTC offset | IANA tz database (Python zoneinfo) | zoneinfo Europe/Vilnius | +0300 | yes |
| `tz.vilnius_2027-11-02` | +0200 | UTC offset | IANA tz database (Python zoneinfo) | zoneinfo Europe/Vilnius | +0200 | yes |
| `tz.last_sunday_oct_2027` | 2027-10-31 | date | calendar | the last Sunday of October 2027 | 2027-10-31 | yes |
| `gt.tip` | 7840729 2026-12-19T00:42:12+01:00 |  | clone of https://github.com/datasets/global-temp.git, read at 7840729 | the pinned tip |  | – |
| `gt.commits` | 78 | commits | clone of https://github.com/datasets/global-temp.git, read at 7840729 | git rev-list --count <tip> | 76 | NO |
| `gt.clone_receiving` | 251.97 KiB |  | clone of https://github.com/datasets/global-temp.git, read at 7840729 | the last 'Receiving objects: 100%' line of git clone --progress, 17 Dec 2026 (the clone was made then) | 243 KiB | NO |
| `gt.clone_objects` | 317 | objects | clone of https://github.com/datasets/global-temp.git, read at 7840729 | the same line |  | – |
| `gt.annual_commits` | 23 | commits | clone of https://github.com/datasets/global-temp.git, read at 7840729 | git log <tip> -- data/annual.csv |  | – |
| `gt.gistemp_1998_four_versions` | ["0.61", "0.64", "0.605", "0.6083"] | °C | clone of https://github.com/datasets/global-temp.git, read at 7840729 | git grep "GISTEMP,1998," 8aa154f d92a358 f5e1081 b90e8a3 -- data/annual.csv | ["0.61", "0.64", "0.605", "0.6083"] | yes |
| `gt.gistemp_1998_at_tip` | 0.6083 | °C | clone of https://github.com/datasets/global-temp.git, read at 7840729 | data/annual.csv at the tip |  | – |
| `gt.licence` | CC-BY-4.0 |  | clone of https://github.com/datasets/global-temp.git, read at 7840729 | datapackage.json, licenses[0] | CC BY 4.0 | yes |
| `gt.monthly_lines` | 3883 | lines | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | lines of the file | 3883 | yes |
| `gt.monthly_bytes` | 81346 | bytes | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | file size |  | – |
| `gt.monthly_header` | Source,Year,Mean |  | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | line 1 | Source,Year,Mean | yes |
| `gt.monthly_same_as_clone` | True |  | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | the downloaded file equals data/monthly.csv at the pinned tip |  | – |
| `gt.gistemp_2024` | ["1.25", "1.43", "1.39", "1.32", "1.16", "1.23", "1.2", "1.3", "1.21", "1.34", "1.29", "1.26"] | °C above 1951–1980 | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | rows GISTEMP,2024-01 to 2024-12 | ["1.25", "1.43", "1.39", "1.32", "1.16", "1.23", "1.2", "1.3", "1.21", "1.34", "1.29", "1.26"] | yes |
| `gt.gistemp_2024_sum` | 15.38 | °C | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | sum | 15.38 | yes |
| `gt.gistemp_2024_mean` | 1.28 | °C | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | sum ÷ 12 | 1.28 | yes |
| `cern.moore_merged_mrs` | 5742 | merge requests | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore/merge_requests?state=merged&per_page=1 | X-Total of merge_requests?state=merged&per_page=1 | 5725 | NO |
| `cern.moore_created` | 2015-05-04 | date | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore | created_at | 2015-05-04 | yes |
| `cern.moore_description` | Configuration and tests for the LHCb High Level Trigger application [Moore](http://cern.ch/lhcbdoc/moore/). Documentation can be found [here]( https://lhcbdo… |  | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore | description | LHCb's trigger application | NO |
| `cern.moore_forks` | 23 | forks | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore | forks_count |  | – |
| `cern.athena_forks` | 3009 | forks | https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena | forks_count | 3007 | NO |
| `cern.athena_description` | The ATLAS Experiment's main offline software repository |  | https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena | description | ATLAS's offline software | NO |
| `cern.athena_merged_total_header` | None |  | https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena/merge_requests?state=merged&per_page=1 | X-Total of merged merge requests (GitLab leaves it out above 10 000) |  | – |
| `cern.athena_newest_merged_iid` | 93428 |  | https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena/merge_requests?state=merged&per_page=1 | iid of the newest merged request (a counter of all requests, merged or not) |  | – |
| `cern.date_of_counts` | Mon, 21 Dec 2026 21:30:42 GMT |  | https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore/merge_requests?state=merged&per_page=1 | HTTP Date of the GitLab answer |  | – |
| `pub.progit_quote` | Version control is a system that records changes to a file or set of files over time so that you can recall specific versions later. |  | https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control | the sentence on the page | Version control is a system that records changes to a file or set of files over time so that you can recall specific versions later. | yes |
| `pub.progit_licence` | CC BY-NC-SA 3.0 |  | https://git-scm.com/book/en/v2 | the book's home page |  | – |
| `pub.progit_edition` | 2nd edition (2014), Apress |  | https://git-scm.com/book/en/v2 | the book's home page |  | – |
| `pub.git_origin_bitkeeper` | 2005 | year | https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git | Pro Git, A Short History of Git | April 2005 | NO |
| `pub.git_first_commit` | e83c516 2005-04-07T22:13:13Z Linus Torvalds |  | https://api.github.com/repos/git/git/commits/e83c5163316f89bfbde7d9ab23ca2e25604af290 | the root commit of git/git | e83c516 | yes |
| `pub.github_secrets_2024` | 39000000 | secrets (more than) | https://github.blog/security/application-security/next-evolution-github-advanced-security/ | GitHub Blog, April 1, 2025 | 39 million (GitHub Blog, 1 April 2025) | yes |
| `pub.github_blog_date` | April 1, 2025 |  | https://github.blog/security/application-security/next-evolution-github-advanced-security/ | date on the post | April 1, 2025 | yes |
| `pub.drive_versions` | [30, 100] | [days, newer versions] | https://support.google.com/drive/answer/2409045?hl=en | Google Drive help | [30, 100] | yes |
| `pub.dropbox_versions` | {"Basic, Plus, Family": 30, "Professional, Essentials, Business, Standard": 180, "Business Plus, Advanced, Enterprise": 365} | days | https://help.dropbox.com/delete-restore/version-history-overview | Dropbox help |  | – |
| `mc.run1.status` | [] | lines | docs/research/2027/P5-machine-check | git status --short after the run |  | – |
| `mc.run1.summary` |  |  | docs/research/2027/P5-machine-check | git diff --stat, last line |  | – |
| `mc.run1.raw_lines` | 0 | lines | docs/research/2027/P5-machine-check | git status --short -- data/raw |  | – |
| `mc.run1.python` | 12 424.6 |  | docs/research/2027/P5-machine-check | python scripts/mean_co2.py after the run |  | – |
| `mc.run2.status` | [" M README.md", "?? data/clean/", "?? scripts/clean_co2.py"] | lines | docs/research/2027/P5-machine-check | git status --short after the run |  | – |
| `mc.run2.summary` | 1 file changed, 9 insertions(+), 1 deletion(-) |  | docs/research/2027/P5-machine-check | git diff --stat, last line |  | – |
| `mc.run2.raw_lines` | 0 | lines | docs/research/2027/P5-machine-check | git status --short -- data/raw |  | – |
| `mc.run2.python` | 12 424.6 |  | docs/research/2027/P5-machine-check | python scripts/mean_co2.py after the run |  | – |
| `mc.run3.status` | [" M README.md", " M scripts/mean_co2.py", "?? data/clean/", "?? scripts/clean_co2.py"] | lines | docs/research/2027/P5-machine-check | git status --short after the run |  | – |
| `mc.run3.summary` | 2 files changed, 23 insertions(+), 9 deletions(-) |  | docs/research/2027/P5-machine-check | git diff --stat, last line |  | – |
| `mc.run3.raw_lines` | 0 | lines | docs/research/2027/P5-machine-check | git status --short -- data/raw |  | – |
| `mc.run3.python` | 12 424.60 |  | docs/research/2027/P5-machine-check | python scripts/mean_co2.py after the run |  | – |
| `mc.runs_touching_raw` | 0 | runs | docs/research/2027/P5-machine-check | runs with a line under data/raw | expected: the raw table rewritten | NO |
| `check.hash_object_git_equals_python` | True |  | computed | git hash-object in the replay vs SHA-1 of the blob in Python | True | yes |
| `root.clone_blobless_bytes` | 104138705 | bytes on disk | clone.log | du -sb of the clone after git clone, 17 Dec 2026 |  | – |
| `root.clone_blobless_seconds` | 6 | s | clone.log | wall time of git clone on this workstation's network, 17 Dec 2026 |  | – |
| `root.full_clone_bytes` | 1579007327 | bytes on disk | clone-full.log | du -sb of the clone after git clone, 17 Dec 2026 |  | – |
| `root.full_clone_seconds` | 57 | s | clone-full.log | wall time of git clone on this workstation's network, 17 Dec 2026 |  | – |
| `dataset.A` | {"name": "A. The history of ROOT (root-history)", "address": "https://github.com/root-project/root.git", "licence": "LGPL 2.1 or later (file LICENSE)", "size… |  | https://github.com/root-project/root.git | data set card |  | – |
| `dataset.B` | {"name": "B. NOAA GML co2_mm_mlo.csv (co2-mlo)", "address": "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv", "licence": "made freely available … |  | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | data set card |  | – |
| `dataset.C1` | {"name": "C1. datasets/global-temp (repository)", "address": "https://github.com/datasets/global-temp.git", "licence": "CC-BY-4.0 (datapackage.json)", "size"… |  | https://github.com/datasets/global-temp.git | data set card |  | – |
| `dataset.C2` | {"name": "C2. global-temp data/monthly.csv", "address": "https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv", "licence": "CC-BY-4.0… |  | https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv | data set card |  | – |
| `dataset.D` | {"name": "D. CERN GitLab lhcb/Moore, atlas/athena (API)", "address": "https://gitlab.cern.ch/api/v4/projects/", "licence": "public project metadata", "size":… |  | https://gitlab.cern.ch/api/v4/projects/ | data set card |  | – |

## Quoted lines of published sources

- `root.tip` (blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec): "eaa32b1fec 2026-12-21T12:59:14+01:00 [ci][wheels] Skip rf621 tutorial, Clad is not enabled in the wheels"
- `root.licence` (blobless clone of https://github.com/root-project/root.git (master), read at eaa32b1fec): "modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version."
- `root.pr.tests` (https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100): "3 869 tests  3 869 ✅ 0 💤 0 ❌"
- `root.pr.test_runs` (https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100): "75 886 runs  75 886 ✅ 0 💤 0 ❌"
- `co2.licence_line` (https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv): "These data are made freely available to the public and the scientific community in the belief that their wide dissemination will lead to greater understanding and new scientific insights."
- `co2.citation_request` (https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv): "To ensure that GML and partner labs (INSTAAR) receive fair credit for their work please include relevant citation text in publications."
- `co2.maker` (https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv): "Data from March 1958 through April 1974 have been obtained by C."
- `co2.marks_meaning` (https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv): "Missing months have been interpolated, for NOAA data indicated by negative stdev and uncertainty."
- `gt.licence` (clone of https://github.com/datasets/global-temp.git, read at 7840729): "Creative Commons Attribution 4.0 International"
- `cern.moore_description` (https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore): "Configuration and tests for the LHCb High Level Trigger application [Moore](http://cern.ch/lhcbdoc/moore/). Documentation can be found [here]( https://lhcbdoc.web.cern.ch/lhcbdoc/moore/master/index.html)."
- `cern.athena_description` (https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena): "The ATLAS Experiment's main offline software repository"
- `pub.progit_quote` (https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control): "Version control is a system that records changes to a file or set of files over time so that you can recall specific versions later."
- `pub.progit_licence` (https://git-scm.com/book/en/v2): "All content is licensed under the Creative Commons Attribution Non Commercial Share Alike 3."
- `pub.progit_edition` (https://git-scm.com/book/en/v2): "2nd Edition (2014); The entire Pro Git book, written by Scott Chacon and Ben Straub and published by Apress, is available here"
- `pub.git_origin_bitkeeper` (https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git): "In 2005, the relationship between the community that developed the Linux kernel and the commercial company that developed BitKeeper broke down, and the tool’s free-of-charge status was revoked."
- `pub.git_first_commit` (https://api.github.com/repos/git/git/commits/e83c5163316f89bfbde7d9ab23ca2e25604af290): "Initial revision of "git", the information manager from hell"
- `pub.github_secrets_2024` (https://github.blog/security/application-security/next-evolution-github-advanced-security/): "To give you an idea of the scope of the problem, more than 39 million secrets were leaked across GitHub in 2024 alone."
- `pub.drive_versions` (https://support.google.com/drive/answer/2409045?hl=en): "A version might be permanently deleted after 30 days or if there are 100 newer versions."
- `pub.dropbox_versions` (https://help.dropbox.com/delete-restore/version-history-overview): "Dropbox Basic, Plus, and Family customers have 30 days. Dropbox Professional, Essentials, Business, and Standard customers have 180 days. Dropbox Business Plus, Advanced, and Enterprise customers have 365 days."

## Disagrees with the brief

- `root.commits_master`: brief 99811; computed 99890.
- `root.first_commit.log_line`: brief 16d6408 2000-05-16 Unknown Author: New repository initialized by cvs2svn.; computed 16d6408876 2000-05-16 Unknown Author: New repository initialized by cvs2svn..
- `root.days_first_to_tip`: brief 9710; computed 9715.
- `root.forks`: brief 1645; computed 1653.
- `root.contributors_with_anonymous`: brief 718; computed 720.
- `root.cc20cb7.show_date_line`: brief Date:   Tue Dec 15 10:12:27 2026; computed Date:   Tue Dec 15 04:12:27 2026 -0600. Git prints the author's own zone, −0600: 04:12:27 local is 10:12:27 UTC. The slide must print the line as Git prints it, or say UTC.
- `root.cc20cb7.oneline`: brief cc20cb7 [core] Fix Y2038 overflow in TTimeStamp; computed {"2.56 blobless": "cc20cb7f84 [core] Fix Y2038 overflow in TTimeStamp", "2.56 full": "cc20cb7f84 [core] Fix Y2038 overflow in TTimeStamp", "2.47.3 full": "cc…. On a clone of today Git prints 10 digits (cc20cb7f84), with Git 2.56.1 and 2.47.3, blobless or full; the 7-digit id is GitHub's web form.
- `root.blame_line55`: brief cc20cb7… (Robert Hatcher 2026-12-15 … 55) Long64_t fSec; …; computed cc20cb7f84 (Robert Hatcher 2026-12-15 04:12:27 -0600 55)    Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow). Same commit and author; the line prints 10 digits and the local time 04:12:27 −0600.
- `root.halving_chain`: brief [99811, 49906, 24953, 12477, 6239, 3120, 1560, 780, 390, 195, 98, 49, 25, 13, 7, 4, 2, 1]; computed [99890, 49945, 24973, 12487, 6244, 3122, 1561, 781, 391, 196, 98, 49, 25, 13, 7, 4, 2, 1].
- `co2.lines`: brief 865; computed 867.
- `co2.hash_lines`: brief 40; computed 41.
- `co2.months`: brief 824; computed 825.
- `co2.bytes`: brief 38821; computed 38894.
- `co2.first_last`: brief ["1958-03", "2026-10"]; computed ["1958-03", "2026-11"].
- `gt.commits`: brief 76; computed 78.
- `gt.clone_receiving`: brief 243 KiB; computed 251.97 KiB.
- `cern.moore_merged_mrs`: brief 5725; computed 5742.
- `cern.moore_description`: brief LHCb's trigger application; computed Configuration and tests for the LHCb High Level Trigger application [Moore](http://cern.ch/lhcbdoc/moore/). Documentation can be found [here]( https://lhcbdo…. The project calls itself "Configuration and tests for the LHCb High Level Trigger application Moore": "LHCb's High Level Trigger application" is the exact form.
- `cern.athena_forks`: brief 3007; computed 3009.
- `cern.athena_description`: brief ATLAS's offline software; computed The ATLAS Experiment's main offline software repository. The project's words: "The ATLAS Experiment's main offline software repository".
- `pub.git_origin_bitkeeper`: brief April 2005; computed 2005. Pro Git says "In 2005"; April comes from Git's first commit, 7 April 2005.
- `mc.runs_touching_raw`: brief expected: the raw table rewritten; computed 0.

Agree, in another form (counted as yes in the table):

- `root.first_commit.date_utc`: the same instant, ISO form with Z.
- `root.licence`: the same licence, written as its SPDX name.
- `gt.licence`: the same licence, written as its SPDX name.
- `root.pr.created_utc`: 21:22:40 UTC, the brief's minute.
- `root.pr.merged_utc`: 10:12:28 UTC, the brief's minute (the commit cc20cb7 carries 10:12:27).
- `root.pr.approved_utc`: 19:06:11 UTC, the brief's minute.
- `root.pr.open_for`: 3 d 12 h 49 min 48 s rounds to the brief's 3 d 12 h 50 min ('3 days 13 hours').
- `root.pr.opened_to_approved`: 2 d 21 h 43 min 31 s rounds to the brief's 2 d 21 h 44 min.
- `y2038.int64_years`: 292.3 billion years: 'about 292 billion'.
- `root.github_size_GB`: 1 603 993 KiB = 1.64 GB: '1.6 GB'.
- `pub.git_first_commit`: the id agrees; date and author added.
- `pub.github_secrets_2024`: the post says 'more than 39 million', dated April 1, 2025.

Notes on numbers that agree in value but not in wording:

- Slide 41's note says the reviewer asked for the squash merge "in his approval": the approval (19:06:11 UTC) has an empty body; "Should be a squash merge" is a separate review comment 43 s later (19:06:54 UTC). The author then asked on the page whether the squash was his to do, and a second ROOT developer answered it was a note for the team (see root.pr.other_comments).
- The bot's test comment of #24588 was posted on 12 Dec 2026 and updated in place; it now reads "Results for commit 2e0f1ad2", the last commit of the branch.
- The forks (1653), the size (1603993 KiB in GitHub's field = 1.64 GB) and the contributors (720) are GitHub's counts of 21 Dec 2026 and change; the contributors list counts GitHub accounts plus anonymous e-mail entries, not people.
- ROOT's blobless clone (`--filter=blob:none --single-branch`, master): see root.clone_*; the full clone of master: see root.full_clone_*.

## Not computable here

- The machine check of slides 28 to 30 (which files a real agent changes or makes): to record with the agent on the day; only the dry run's hand-made shape is computed here (practice.out.agent_*).
- The seminar's outputs of Part 3 (a student's pull request) and the zsh/Git Bash runs: to record when the page is built.
- GitHub's sign-up, SSH-key and two-factor screens and the merge-button names in autumn 2027: to check then.
- NOAA's citation text: the file's header carries no citation sentence beyond the lines in co2.citation_lines; P4's brief owns that check.
- The table as a real export of a spreadsheet set to Lithuanian: here it is written from NOAA's twelve values with ';' and a decimal comma; the export itself is made when the deck is built.
