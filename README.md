# Airline Flight Delay & Performance Dashboard (Tableau)

A cleaned, analysis-ready flight-delay dataset plus a full calculated-fields
and dashboard build guide for Tableau Desktop / Tableau Public.

## Files

- `data/flight_delays.csv` — 6,000 flights across 6 airlines and 10 Indian
  airports over one year, with delay minutes, cancellations, and delay reasons
- `Calculated_Fields_and_Build_Guide.md` — every calculated field formula and
  a page-by-page dashboard layout plan
- `gen_data.py` — script that generated the data

## Why no `.twbx` file

Tableau's workbook format is authored in the Tableau Desktop application,
which has no headless/scriptable authoring path — it can't be produced from
a script in this environment. This repo gives you a ready-to-connect
dataset and an exact build spec so you can put the workbook together in
Tableau Desktop or Tableau Public in under an hour.

## What it demonstrates

- Calculated fields (LOD expressions, conditional buckets)
- Geo mapping of routes
- Dashboard actions/filters linking multiple sheets
- KPI storytelling: On-Time Performance %, delay reasons, seasonal trend

## Publishing

Publish the finished workbook to **Tableau Public** and link it from your
resume/portfolio — it's the strongest way to show Tableau skill without
requiring the reviewer to install anything.
