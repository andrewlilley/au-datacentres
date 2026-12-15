# Master list schema (list/master.csv)

Scope
- Australian data centre facilities (states, mainland territories and external territories), >= 5 MW IT capacity (design/ultimate for that building or phase).
- One row per building or phase (e.g. NextDC S1, S2, S3 are separate rows).
- Status in scope:
  - `operational` — completed/commissioned on or after 2016-01-01 (cutoff moved from 2018-09-01 on 2026-09-27)
  - `under_construction`
  - `approved` — planning approval (DA/SSD/permit) granted, construction not started
- Also listed but not in scope:
  - `lodged` — planning application (or SEARs request / IDA endorsement) lodged, not determined. Pipeline; excluded from in-scope counts.
  - `announced` — publicly announced or land acquired, no planning application found. Pipeline; excluded from in-scope counts.
  - `withdrawn` — application withdrawn (or approval surrendered) before construction; kept so the record and its sources are not lost. Exclude from in-scope counts.
- Out of scope: facilities completed before 2016-01-01 (unless a new in-scope phase/building), sub-5 MW sites, other exclusions (record these in `list/excluded.csv` with a reason). Lodged and announced projects moved from excluded.csv to master.csv on 2026-09-28.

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
| mw_it | planned IT capacity for this building/phase, MW (number, blank if unknown) |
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
| mw_it | design IT MW if published, else blank |
| stage_reached | `announced` / `SEARs issued` / `lodged` / `approved`: furthest stage before it stopped |
| outcome | `withdrawn` / `refused` / `lapsed` / `dropped` |
| date | date of the withdrawal, refusal or announcement (YYYY, YYYY-MM or YYYY-MM-DD); blank if unknown |
| reason | short explanation with the evidence |
| sources | semicolon-separated URLs |

Rule: a row goes here only on evidence (a planning portal status, an operator statement, or a news report naming the project). Paused or delayed projects stay in master.csv with their current status and a note.
