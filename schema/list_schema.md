# Master list schema (list/master.csv)

Scope
- Australian data centre facilities (states, mainland territories and external territories), >= 5 MW IT capacity (design/ultimate for that building or phase).
- One row per building or phase (e.g. NextDC S1, S2, S3 are separate rows).
- Status in scope:
  - `operational` — completed/commissioned, any year (the 2016-01-01 cutoff was dropped on 2026-12-23; the 5 MW floor stays)
    - 75% rule (2026-12-23): operational only if at least 75% of the row's MW is ready for chips. Otherwise `under_construction`, or split into a completed row and an expansion row. Kept operational by owner decision: Equinix SY5 and the Microsoft sites. A completed row may fall below 5 MW if it was split from a larger site.
  - `under_construction`
  - `approved` — planning approval (DA/SSD/permit) granted, construction not started
- Also listed but not in scope:
  - `lodged` — planning application (or SEARs request / IDA endorsement) lodged, not determined. Pipeline; excluded from in-scope counts.
  - `announced` — publicly announced or land acquired, no planning application found. Pipeline; excluded from in-scope counts.
  - `withdrawn` — application withdrawn (or approval surrendered) before construction; kept so the record and its sources are not lost. Exclude from in-scope counts.
- Sites under 5 MW are not listed. The site adds one group estimate for them to the operational total (`list/small_sites.json`, method in `research/small_sites.md`). Recalculate it if small rows change.
- Out of scope: sub-5 MW sites (and sites where 5 MW cannot be established), other exclusions (record these in `list/excluded.csv` with a reason). Lodged and announced projects moved from excluded.csv to master.csv on 2026-09-28.

Columns (candidate files use the same columns)
| column | notes |
|---|---|
| id | slug: `operator-sitecode`, lowercase, hyphens, e.g. `nextdc-s3`, `airtrunk-syd1-phase2` |
| name | public facility name |
| operator | owner/operator brand |
| state | NSW, VIC, QLD, WA, SA, TAS, ACT, NT, or EXT for external territories (Christmas Island, Cocos (Keeling) Islands, Norfolk Island; in scope from 2026-12-15) |
| suburb | |
| address | street address if public |
| status | operational / under_construction / approved / lodged / announced / withdrawn |
| mw_it | planned IT capacity for this building/phase, MW (number, blank if unknown). Includes estimates: always read with mw_basis |
| mw_basis | what mw_it is (added 2026-12-15): `it` published IT load; `headline` published figure, source does not say IT or total; `total` published total power (not IT); `derived` arithmetic from published figures (e.g. campus minus other phases); `assumed` project decision, no source; `estimate` this register's estimate (method in mw_est_method) |
| mw_est_low, mw_est_high | range for derived/estimate rows, if computed |
| mw_est_method | how an estimate was made: `total power / 1.43`, `headline MW, basis unstated`, `cost / A$13.2m per MW`, `floor area / 540 m2 per MW`, `campus figure split`, or a short description |
| year_complete | year completed or expected |
| planning_ref | DA / SSD / permit number if known |
| confidence | high / medium / low that it belongs on the list |
| sources | semicolon-separated URLs |
| notes | anything useful (campus, phase, parent project, ambiguity) |
| paused | blank, or `YYYY-MM-DD: reason` when the operator or government has put the project on hold (added 2026-12-15). The status keeps the planning stage; the site shows paused projects as their own category |

# Cancellations (list/cancellations.csv)

Added 2026-12-15. One row per project that stopped before construction: application withdrawn, refused, approval lapsed or surrendered, or an announced project publicly dropped. It feeds the "Cancellations" section of the site.

| column | notes |
|---|---|
| id | master.csv id if the project has a master row (status `withdrawn`), else blank (the project is in excluded.csv or appears only here) |
| name, operator, state, suburb | as in master.csv |
| mw_it | design IT MW (published or estimated), else blank |
| mw_basis | as in master.csv |
| stage_reached | `announced` / `SEARs issued` / `lodged` / `approved`: furthest stage before it stopped |
| outcome | `withdrawn` / `refused` / `lapsed` / `dropped` |
| date | date of the withdrawal, refusal or announcement (YYYY, YYYY-MM or YYYY-MM-DD); blank if unknown |
| reason | short explanation with the evidence |
| sources | semicolon-separated URLs |

Rule: a row goes here only on evidence (a planning portal status, an operator statement, or a news report naming the project). Paused or delayed projects stay in master.csv with their current status and a note.

# MW estimates (added 2026-12-15)

Where no IT figure is published, mw_it holds an estimate and mw_basis says so. Estimates are used everywhere (sorting, totals, charts, dot sizes); the site marks them `~X est.` and every total says how much is estimated. Methods, in order of preference:

1. Campus split: a published campus IT figure divided across its buildings (by data halls or floor area).
2. Total power: published total power / maximum demand / MVA divided by 1.43, the median total-to-IT ratio of the 23 projects in this register that publish both (quartiles 1.22-1.46; range uses these).
3. Headline with unstated basis: headline / 1.2 (middle case); range headline / 1.46 to headline.
4. Cost: full development cost (planning CIV/EDC) divided by A$13.2m per IT MW, the median of 23 recent builds here (quartiles A$10.0-14.1m).
5. Floor area: GFA / ~540 m2 per IT MW (range 421-690, from CDC Maddington and DigiCo SYD1 East). Low confidence.

Projects with no indicator at all stay blank.
