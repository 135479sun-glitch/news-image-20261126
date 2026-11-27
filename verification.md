# Verification — news-image-20261126 ("POSTCARDS FROM THE DAY")

All 40 stories come from the verified deduped pool in `../pool.md` via
`../build-spec.md` (53-story pool, 10 genuinely independent ranking
passes, see `../tally.md`). No story from outside the pool. The top 6
from the tally are the three leads plus S1/S2/S3 in the build spec:
Ebola 12,021 (10/10), Kyiv mall (10/10), Gaza nine killed (10/10),
US storm 836,000 (9/10), Kuwait drone (9/10), six days over 2°C (7/10).

## 1. Date audit — every story's 26 Nov 2026 UTC basis

All 40 stories happened or were first reported on Thu 26 Nov 2026 UTC,
per build-spec.md. There are no date-flagged items in this edition
(no story is carried on an announcement date or a neighbouring day).
Excluded stories are named in the DATE CHECK with their true dates
(see §6), including the 25 Nov items whose follow-ups landed on
26 Nov (Cairo tanker fire toll rising to 31; US tariff backlash).

## 2. Region tally (story by story, sums to 40)

| # | Story | Region |
|---|-------|--------|
| 1 | Ebola passes 12,000 | Africa |
| 2 | Missiles hit Kyiv mall | Europe |
| 3 | Gaza: nine killed, third night | Middle East |
| 4 | Thanksgiving in the dark (US storm) | North America |
| 5 | Drone kills two in Kuwait | Middle East |
| 6 | Six days over 2°C | Global |
| 7 | Spain's De Cos to lead ECB | Europe |
| 8 | Korea hikes to 3.25% | East Asia |
| 9 | Houthis hit Saudi refinery | Middle East |
| 10 | Bangkok refinery blaze | Southeast Asia |
| 11 | Elections pushed to 2028 (Guinea-Bissau) | Africa |
| 12 | Thanksgiving thrillers (NFL) | North America |
| 13 | Venezuela reopens politics | Latin America |
| 14 | Mine 'hits' tanker off Khasab | Middle East |
| 15 | Baghdad takes Kurdish oil | Middle East |
| 16 | EU fails to agree budget | Europe |
| 17 | UK net migration 77,000 | Europe |
| 18 | 430 CV90 vehicles ordered | Europe |
| 19 | Depardieu to stand trial | Europe |
| 20 | Trump calls 4.3% growth 'fake' | North America |
| 21 | Kushner: Putin a 'grandmaster' | North America |
| 22 | Judge blocks FCC review of ABC | North America |
| 23 | Birthright curb blocked | North America |
| 24 | Kim tours nuclear plants | East Asia |
| 25 | Golden Dragon 2026 begins | Southeast Asia |
| 26 | Myanmar rejects ICJ ruling | Southeast Asia |
| 27 | Garment wage protests | Southeast Asia |
| 28 | Nepal declares flood dead | South Asia |
| 29 | Kenya halts Ebola quarantine | Africa |
| 30 | Dangote refinery to list | Africa |
| 31 | CAS gives Africa Cup to Senegal | Africa |
| 32 | WFP: Sudan food crisis | Africa |
| 33 | WHO: 4.9m in Haiti need care | Latin America |
| 34 | Mexico slams DEA tip lines | Latin America |
| 35 | Flinders Island ablaze | Oceania |
| 36 | UNCTAD: trade stagnates | Global |
| 37 | HIV jab reaches Africa | Global |
| 38 | Most distant quasar found | Global |
| 39 | Space baby: Kutryk's girl | Global |
| 40 | Stoxx +2.04%, FTSE +1.75% | Global |

Totals: **Middle East 5, Europe 6, North America 6, East Asia 2,
Southeast Asia 4, South Asia 1, Africa 6, Latin America 3, Oceania 1,
Global 6 = 40.** Verified by script from news.json (computed tally
matches the printed chips exactly). Register headlines are terse
one-liners (see §9, mistake 1) — the full story text is in
build-spec.md; nothing was dropped, only shortened to fit one line.

## 3. Coordinate verification (map pins 1–13)

Coordinates are taken from build-spec.md and checked against the real
place — never a neighbour's. The map is a schematic equirectangular
locator, not to scale; pins are placed by lat/lon and offset only
where two pins share a neighbourhood, with a red leader line back to
the true point:

| Pin | Story | Lat, Lon | Check |
|-----|-------|----------|-------|
| 1 | Ebola | 1.57, 30.25 | Bunia, Ituri, DR Congo ✓ |
| 2 | Kyiv mall | 50.45, 30.52 | Kyiv, Ukraine ✓ |
| 3 | Gaza | 31.42, 34.35 | Deir al-Balah, Gaza ✓ (offset −10, −8) |
| 4 | US storm | 38.93, −74.91 | Cape May, NJ, USA ✓ (offset +10, +6) |
| 5 | Kuwait drone | 29.38, 47.98 | Kuwait City, Kuwait ✓ |
| 6 | Six days over 2°C | 51.45, −0.97 | Reading, UK (Copernicus/ECMWF HQ) ✓ (offset −8, −10) |
| 7 | ECB | 50.85, 4.35 | Brussels, Belgium ✓ (offset +8, +8) |
| 8 | Korea rate | 37.57, 126.98 | Seoul, South Korea ✓ |
| 9 | Jazan refinery | 16.89, 42.55 | Jazan, Saudi Arabia ✓ (offset +8, +6) |
| 10 | Bangkok blaze | 13.76, 100.50 | Bangkok, Thailand ✓ |
| 11 | Guinea-Bissau | 11.86, −15.60 | Bissau, Guinea-Bissau ✓ |
| 12 | NFL | 42.33, −83.05 | Detroit, MI, USA ✓ (offset −10, −8) |
| 13 | Venezuela | 10.48, −66.88 | Caracas, Venezuela ✓ |

Pin 6 is Reading (Copernicus/ECMWF HQ), not London — the pin is the
institution's place, as the build spec states. Pin 3's offset keeps
it clear of pin 9 (Jazan); pins 4/12 (Cape May/Detroit) and 6/7
(Reading/Brussels) are separated the same way.

## 4. Timeline — 6 markers, all exact HH:MM, zero "~"

| Time (UTC) | Event | Source basis (build-spec.md) |
|------------|-------|------------------------------|
| 01:01 | Bank of Korea raises rate to 3.25% | Bank of Korea decision time |
| 09:56 | UK net migration 77,000 published | ONS release time |
| 17:00 | ECB picks De Cos | Eurozone leaders' decision |
| 17:30 | Thanksgiving football kicks off in Detroit | NFL kickoff |
| 19:00 | Mexico's president blasts DEA | Presidential remarks |
| 21:06 | 836,000 without power | US storm outage count |

Labels are numbered by time order (left to right 01:01 → 21:06).
The 17:00 / 17:30 pair is staggered across two rows and nudged
±34 px apart with leader lines; checked on the render at 4× zoom:
no label collision, and the 01:01 label clears the POSTMARKED header
by 6 px (verified by pixel scan, not by eye).

## 5. Numbers band — 6 hard figures

| Figure | Story | Source |
|--------|-------|--------|
| 12,021 | Ebola cases, DR Congo | UN News / CBC News |
| 836,000 | Without power, US storm | Reuters / UPI |
| 77,000 | UK net migration | ONS |
| 3.25% | Bank of Korea rate | Bank of Korea / CNBC |
| 430 | CV90 vehicles ordered | Fox News |
| 6 | Days over 2°C | Copernicus / TalkTime |

No estimates in the band: "1,000+ flights cancelled" and "2M+
barrels aboard" stay in story text as "1,000+" / "2M+", not in the
band. The 5,904 Ebola deaths are in the lead summary, not the band.

## 6. DATE CHECK text (1,091 chars, 11px, 7 lines)

> DATE CHECK — Not 26 Nov: US tariff proposals (announced 25 Nov;
> the backlash is in); Cairo tanker fire (25 Nov; toll rose to 31 on
> 26 Nov); Russia's 490,334 toll leak (reported 25 Nov); Macy's
> parade postponement (announced 25 Nov); Andy Taylor died 23 Nov,
> announced 25 Nov; FCC's SpaceX Starmind approval (25 Nov); Hera
> asteroid-crater images (released 25 Nov); Huawei guilty verdict
> (24 Nov); Shanghai party chief Chen probe (24 Nov); Nasdaq
> sell-off (25 Nov); Shenzhou-24 / first Pakistani astronaut
> (25 Nov); Hong Kong fire anniversary (25 Nov); Lukoil assets deal
> (25 Nov); Ábrego García reaches Spain (25 Nov); Iowa lead-azide
> detonation (25 Nov); Poundland administration (25 Nov); Netanyahu
> Case 4000 recommendation (reported 25 Nov); Brazil withdraws
> ambassador to Argentina (25 Nov); Australia–Solomon Islands treaty
> (signed 25 Nov); Indonesia gold-mine flood (flooded 23 Nov);
> Cartagena supermarket rescue (25 Nov); Champions League Wednesday
> ties (25 Nov). Not yet: final Ebola toll; Gaza ceasefire response;
> Hormuz tanker verification; Guinea-Bissau election-date
> confirmation.

All exclusions are from build-spec.md with their true dates. The
box is red-bordered, 11px, and is NOT the smallest text on the page
(register is 10px, card sources are 8px).

## 7. Sources — footer completeness

Every source cited on the page appears in the footer, expanded to its
full name where a fuller form is verifiable:

- AP → Associated Press; AFP → Agence France-Presse; ONS → Office
  for National Statistics; SCMP → South China Morning Post; BBC →
  BBC News; DW → Deutsche Welle.
- Announcing bodies named inside story text are expanded in the
  footer: KCNA → Korean Central News Agency; WFP → World Food
  Programme; CAS → Court of Arbitration for Sport; ICJ →
  International Court of Justice; DEA → Drug Enforcement
  Administration; FCC → Federal Communications Commission.
- Added to the footer beyond the build spec's list, because the spec
  cites them on cards but omitted them from its footer list (see §9,
  mistake 5): CBC News (lead 1 second source), Sky Sports (card 12
  second source).
- Kept as reported (no fuller form invented): Reuters, Al Jazeera,
  France 24, The Guardian, CNN, CBS News, CNBC, NPR, UPI, UN News,
  UNCTAD, The Straits Times, Middle East Eye, The Hindu, La Nación,
  Folha de S.Paulo, Africanews, AllAfrica, Asharq Al-Awsat, Fox News,
  Phys.org, ScienceDaily, Le Monde, TalkTime, One Turn, Copernicus
  Climate Change Service, Bank of Korea.

Two outlets are cited on every illustrated card (13/13). The Gaza
card's second source is printed "BBC" (short form, to fit the
postmark line — see §9, mistake 6); the footer carries "BBC News".

## 8. Labels and claims

Only OFFICIAL / REPORTED / CLAIM are used; the legend is on the page.
Illustrated tags: OFFICIAL 8, REPORTED 4, CLAIM 1 (Kuwait — "Kuwait
blames Iran; Tehran denies", the claim is attributed inside the
text). Register tags: OFFICIAL 10, REPORTED 16, CLAIM 1 (Hormuz
tanker — "IRGC claims"). Claims are attributed inside the text:
"Kuwait blames Iran", "Tehran denies", "the Houthis also claim",
"IRGC claims" (register), "Kushner calls Putin…".

## 9. Mistakes found and fixed while building

1. **First render overflowed by 137 px (final y 1161).** The register
   band was measured at 389 px: all 27 items wrapped to 2 lines
   (53 lines + 10 headers). Fix: shortened register headlines to
   terse one-liners, added the [LABEL] tag each register item
   requires (the first draft had omitted labels), narrowed the map
   360→320 px to widen the register columns. Final y 1007.
2. **Ebola scene blew out of its panel.** Virus-circle radii were
   scaled by panel width (301 px lead) — 96 px circles in a 60 px
   panel, overlapping the timeline strip. Fix: radii scale to
   min(w, h); same hardening applied to the 2°C globe.
3. **Map key overflowed the map box.** The two key lines measured
   358 px and 388 px against 300 px available and ran into the
   register column. Fix: split into three shorter lines (≤275 px)
   plus the pins line; map area height adjusted to fit.
4. **Timeline header vs 01:01 (false alarm).** At small scale the red
   01:01 looked printed over the POSTMARKED header. Fix: none
   needed — a pixel scan shows the header glyphs end at row 161
   and the 01:01 glyphs start at row 167 (6 px clear); confirmed
   with a 4× crop.
5. **Footer gaps (audit catch).** CBC News and Sky Sports were cited
   on cards but missing from the build spec's footer list; KCNA,
   WFP, CAS, ICJ, DEA, FCC are named inside register text. Fix:
   added all seven to the footer with full names (§7).
6. **Lead-3 postmark overflow.** "Deir al-Balah · 26 NOV 2026 ·
   France 24 · BBC News" measured 234 px against 226 px available
   in the column. Fix: short form "France 24 · BBC" on the card;
   "BBC News" is in the footer.

## 10. Determinism

`MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 -P -s main.py` run twice
produces byte-identical output (sha256
`4fb29ac5f00e8983b5e6d79ca08eed3a73518fb160f33b5ae059fa75a72a3f22`,
202,428 bytes). No timestamps, no randomness, no network. Output
goes ONLY to $MAKEFUN_OUTPUT_DIR (default /output); nothing is
written beside the script.

Map fix 2026-11-27 16:28 AWST (fresh-eyes review): the Europe /
Middle-East pin cluster overlapped (pin 3 hidden behind pin 7,
centres 7.3 px apart; pins 2/7 numbers touching) and the
true-location dots for Detroit / Cape May read as two stray red
dots on the US east coast. Fix in main.py only: pins 2, 3, 6, 7, 9
re-spread (min centre distance now 17.5 px, verified numerically),
leader lines drawn in a separate first pass, true-location dots
removed (the 1 px leader line still anchors each pin to its true
lat/lon). All 13 pins verified readable on a 3× zoom of the render;
sandbox re-test (read-only repo copy, empty output dir) exit 0 with
the same sha256 as above.

Note: the environment runs Python 3.12.3; the code uses only
Python 3.12/3.13-compatible stdlib + Pillow, with no
version-specific features. Fonts are DejaVu only, every truetype
load wrapped in try/except falling back to ImageFont.load_default().
