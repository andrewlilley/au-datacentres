# Operating sites under 5 MW (group estimate)

Added 2026-12-23. The register lists sites of 5 MW and above. The operational
total also includes one group estimate for smaller sites: about 95 sites and
about 100 MW (range 65-140 MW). The values are in `list/small_sites.json`.

## Published input
DC Byte / Data Centres Australia, Forecast Report Issue 2 (30 Oct 2026), operating
data centres at 30 Sep 2026. No minimum size is stated.

| Region | Total | <1 MW | 1-100 MW | >100 MW |
|---|---|---|---|---|
| National | 163 | 60 | 99 | 4 |
| NSW | 61 | 14 | 44 | 3 |
| VIC | 30 | 7 | 22 | 1 |
| Elsewhere (remainder) | 72 | 39 | 33 | 0 |

## Steps
1. Join register phases into buildings: about 61 operating data centres above
   5 MW (NSW 30, VIC 17, elsewhere 14).
2. Subtract from DC Byte's count: about 102 sites of 5 MW or less
   (NSW 31, VIC 13, elsewhere 58).
3. Average size: 0.4 MW for sites under 1 MW (assumption, no source) and 2.5 MW
   for 1-5 MW (from known small sites: NEXTDC C1 4.4 and B1 2.25, Equinix SY1 and
   SY2 about 3, ex-Fujitsu sites 1-2.8). About 125 MW in all.
4. Remove the 6 small sites already listed (CDC MP1, NEXTDC S6 and A1, Equinix ME1
   and PE3, Pulse; about 25 MW). Left, rounded: NSW 30 sites and
   40 MW, VIC 10 and 10, elsewhere 55 and 50. In all about 95 sites and 100 MW.

## Limits
- DC Byte may split campuses differently, so the count could be out by 5-10.
- The average is weak. At 0.2/2 MW the unlisted total is about 65 MW, at 0.6/3 about 140.
- Recalculate if rows of 5 MW or less are added to or removed from `master.csv`.
