# Construction jobs: public estimates and trade breakdown

Research note behind the "Construction jobs" section of the site
(2026-12-15). Each source measures something different; the figures are not
interchangeable.

## 1. This register's own figures (planning documents)

18 projects publish both a peak on-site construction workforce and a design
MW (NEXTDC D1's "over 200 jobs during construction", 5 MW, counted as a peak
since 2026-12-16 on the register owner's decision). A log-log least-squares
fit gives

    peak on-site workforce ≈ 100 × MW^0.3      (n = 18; fitted a = 101.2, b = 0.26)

so workforce grows much more slowly than MW: about 150 at 5 MW, 280 at 50 MW,
425 at 250 MW. (Before D1 was added: 80 × MW^0.3, a = 79.2, b = 0.317.)
NEXTDC S4 (250 MW, 1,800 peak) is the outlier at 7.2 per MW. `site/build.py`
refits this on every build (`jobs_fit` in `site/data.json`). Applied to the
projects under construction (published peak where there is one), it gives
about 11,000 at peak. That is the figure on the summary tile.

## 2. Public benchmarks

| Source | Measure | Figure |
|---|---|---|
| SemiAnalysis, "Is the US running out of people to build datacenters?" (2026) | on-site craft labour, US AI-era multi-MW builds | ~22,400 craft hours per IT MW (5k–35k across benchmarked sites) = ~8 worker-years of labour per MW in total; over a ~15-month build that is ~6 workers on site per MW on average and ~10 at peak (headcounts at a time, not worker-years) |
| SemiAnalysis (same piece) | older rules of thumb it calls obsolete | 1.5–3.5 construction jobs per MW |
| Mandala for Data Centres Australia, "The Economic Contribution of the Data Centre Industry in Australia" (Aug 2026) | jobs supported (headcount incl. part-time, not FTE), direct + supply chain, input-output model | 9,130 jobs for the 1.6 GW built to date (4,190 direct, 4,940 indirect) ≈ 5.7 per MW (2.6 direct); 18,930 for the 2.3 GW pipeline 2026–2030 ≈ 8.2 per MW |
| This register, inferred from Mandala/DCA | direct share of the 2026–2030 pipeline jobs | ~8,600 direct of 18,930 (≈ 3.7 per MW). Method: to-date direct share of jobs, 4,190 / 9,130 = 45.9%, scaled by the pipeline's direct share of economic activity relative to to-date (8.8/19.8 = 44.4% vs 6.2/13.8 = 44.9%) → 45.4% × 18,930 ≈ 8,600. Not a Mandala figure. |
| Erilyan (contractor), quoted in the Mandala report | workforce for next Melbourne and Sydney rollouts | 3,500 workers, up to 2,000 electricians (57%) |
| Digital Infrastructure Institute, "How data centre jobs are counted" | ongoing operations, not construction | Firmus ~0.5 FTE per MW; 35–40 operators per 100 MW elsewhere |

Caveat on SemiAnalysis: it may be biased high relative to the older
benchmarks. It sells a subscription model built on the labour-shortage story,
and calls the older 1.5–3.5 jobs/MW figures obsolete. It converts spending to
hours using the average construction wage (~$51/h), although it reports data
centre crews earn about 142% above the median, which overstates hours. Its
benchmark sites are large US AI campuses (55-hour weeks, liquid cooling).
Mandala/DCA is commissioned by the industry body, so it has its own
incentive to report large job numbers.

Applying SemiAnalysis's ~6 on site per MW on average to the ~3,400 MW
under construction gives about 20,000. This register's planning-document
curve gives about 10,000. A reasonable range for the on-site construction
workforce at any one time is therefore 10,000–20,000. Projects do not all
peak at once, so 10/MW × total MW overstates it.

## 3. Where construction jobs sit in the supply chain (Mandala/DCA)

Jobs supported by building the 1.6 GW to date (direct + indirect):

| Segment | Jobs | Share |
|---|---|---|
| Build-out (shell, electrical, plumbing) | 6,670 | 73% |
| Cooling systems | 1,090 | 12% |
| IT infrastructure (excl. GPUs) | 540 | 6% |
| Planning and design | 280 | 3% |
| Energy supply (substations, backup) | 260 | 3% |
| Facilities management | 230 | 3% |
| Engineering and procurement | 60 | 1% |
| **Total** | **9,130** | |

## 4. Estimated breakdown of on-site construction jobs by trade

No Australian source publishes a trade split. This estimate combines:

- SemiAnalysis (2026): electrical trade ~40% of site hours (electricians
  ~31% of workers at peak, the rest helpers and other electrical roles);
  mechanical ~23%.
- Cortex Construct, "How many workers does it take to build a data center?"
  (Mar 2026), typical distribution of labour hours: electricians 30–40%,
  mechanical 15–25%, ironworkers/structural 10–15%, general labour 10–15%,
  concrete/civil 5–10%, low voltage/cabling 5–10%, fire protection 3–5%,
  controls/BMS 2–5%, other specialty 5–10%.

Central values are the Cortex midpoints rescaled to 100%, with electrical
and mechanical moved slightly toward SemiAnalysis. Shares are of craft labour
hours, which approximate shares of the average on-site workforce. They
exclude management and supervision, design, and off-site manufacturing.

| Trade group | Share (range) | Typical Australian occupations | Median pay (Mandala, JSA/ABS) |
|---|---|---|---|
| Electrical | 34% (30–40) | Electricians, apprentices, cable jointers | $114k |
| Mechanical and cooling | 20% (15–25) | AC and refrigeration mechanics, mechanical services plumbers, pipefitters, sheet-metal workers | $109k–$128k |
| Structural steel and precast | 11% (8–15) | Steel erectors, welders, riggers, crane operators, metal fitters | $136k (metal fitters) |
| General labour and site support | 10% (10–15) | Labourers, traffic control, hoist and plant operators | |
| Concrete and civil | 8% (5–12) | Concreters, formworkers, earthmoving operators | |
| Data cabling and low voltage | 6% (5–10) | Data cablers, electronic equipment trades, security systems | $128k |
| Finishes and other specialty | 5% (5–10) | Roofing, cladding, plasterboard, painting, glazing | |
| Fire protection | 3% (3–5) | Sprinkler fitters, gas suppression | |
| Controls, BMS and commissioning | 3% (2–5) | Building and engineering technicians, BMS integrators, commissioning agents | $154k |

Workforce over a typical ~22-month build (Cortex): months 1–3 site work and
foundations at 10–20% of peak (civil, concrete, labour); months 4–8
structure and envelope at 30–50%; months 8–16 MEP rough-in at 80–100%
(electrical and mechanical peak); months 16–22 trim and commissioning at
60–80% then tapering.

## Sources

- SemiAnalysis (2026), Is the US running out of people to build datacenters? https://newsletter.semianalysis.com/p/is-the-us-running-out-of-people-to
- Mandala for Data Centres Australia (Aug 2026), The Economic Contribution of the Data Centre Industry in Australia. https://datacentres.org.au/wp-content/uploads/2026/08/2026-08_DCA-Mandala-The-Economic-Contribution-of-the-Data-Centre-Industry-in-Australia-digital.pdf
- Cortex Construct (Mar 2026), How many workers does it take to build a data center? https://www.cortexconstruct.com/blog/how-many-workers-to-build-data-center
- Cortex Construct, Skilled trades for data center construction. https://www.cortexconstruct.com/trades
- Digital Infrastructure Institute, How data centre jobs are counted. https://digitalinfrastructureinstitute.org/how-data-centre-jobs-are-counted/
- ZRG Partners (Jul 2026), The data center talent supply chain (cost shares: electrical 40–45%, mechanical ~20%, via Dgtl Infra). https://www.zrgpartners.com/insights/the-data-center-talent-supply-chain

## 5. Hyperscale comparison line

`research/data_centre_workers.csv` (compiled by the user, 2026-12-16) lists
announced hyperscale AI campuses with construction and operational workforce
figures. A log-log fit over the seven rows with a construction workforce
(Western Downs Digital Park, IREN Bundey, Meta Hyperion, Meta El Paso, AWS New
Carlisle, Stargate Abilene, QTS Van Wert) gives workers ≈ 11.92 × MW^0.734
(R² 0.38; shown as 10 × MW^0.7), over 500–5,000 MW. US rows alone gave
45.28 × MW^0.605 (R² 0.83). The two Australian campuses sit well below the US
ones, which loosens the fit. `site/build.py` refits it on every build
(`jobs_fit_us`). The chart draws it from 500 MW only. The figures are public
statements of peak or typical on-site headcount and mix bases. Microsoft
Fairwater and Homer City are excluded (cumulative job counts); xAI Colossus
publishes no construction figure.

## 6. Potential peak workers over time (stacked area chart)

The site's "Potential peak workers over time" chart stacks every built, under-construction and approved project with a construction finish date.

- **Build window:** 12 months before the finish date for projects under 30 MW, 18 months for 30–70 MW and 24 months for 70 MW and over (assumption set by the register owner, 2026-12-16).
- **Finish date:** the facility's `construction_end`, else `year_complete` from master.csv. Where only the year is known, the projects finishing in that year are spread evenly across its twelve months in name order (rule set by the register owner, 2026-12-16), so their starts don't all land in one month. Dates for unfinished projects are planned dates; projects still under construction whose finish has passed have their finishes spread evenly over the next 12 months in name order, and where a construction start is recorded the bar runs from that real start (2026-12-16).
- **Workforce:** the published peak (`jobs_construction.basis = peak`) where there is one, else the fitted curve (currently 100 × MW^0.3). The whole peak is counted for the whole window, so the series is an upper bound ("potential peak"), not a headcount.
- **Range:** the chart runs to the start of 2028 (user request, 2026-12-16).
- **Bands:** all projects under 50 MW share one band; each project of 50 MW or more is its own band, coloured by status and stacked in order of construction start.
- **No finish date (31 projects, drawn paler):** the same build lengths are applied from the recorded construction start; otherwise from the planning approval date. Approved projects have not started (they would otherwise be under construction), so every approved project with no start date, or whose recorded or computed start has already passed, is given a start spread evenly over the 18 months after the build date, earliest planning approval first, keeping its build length (register owner's rule, 2026-12-16). An undated project under construction is assumed half built on the build date.
- **Labels:** every project of 50 MW or more is named in a row above the chart (spread so names never overlap), with a leader line to a dot in the middle of the flattest stretch of its band.
- **Left out:** projects with no MW and no published peak, and all cancelled, lodged and announced projects.
- **Planned campuses added by hand (lighter purple):** IREN Bundey (announced; 500 construction jobs; 2-year build assumed Mar 2027 – Feb 2029 (start set by the register owner, 2026-12-16; IREN says first power staged from 2028)) and Western Downs Digital Park (lodged; 1,500 direct construction jobs; four-year staged build assumed May 2027 – Apr 2031 (start set by the register owner, 2026-12-16), consistent with the application's "about four years, in four stages" and Anthropic's aim to use the first hall in 2027). Both jobs figures are stated without a basis, so they are used as given rather than the fit.
