# Tableau Build Guide — Airline Flight Delay & Performance Dashboard

Data source: `data/flight_delays.csv` (6,000 flights, 6 airlines, 10 Indian airports,
one year). Connect this file in Tableau Desktop / Tableau Public as your first step.

## Calculated fields to create

| Field name | Formula |
|---|---|
| Is Delayed | `[DelayMinutes] > 15` |
| On-Time Performance | `IIF([Cancelled] = "No" AND [DelayMinutes] <= 15, 1, 0)` |
| Delay Severity | `IF [DelayMinutes] = 0 THEN "On Time" ELSEIF [DelayMinutes] <= 15 THEN "Minor (<=15m)" ELSEIF [DelayMinutes] <= 60 THEN "Moderate (15-60m)" ELSE "Severe (>60m)" END` |
| Route | `[Origin] + " → " + [Destination]` |
| Avg Delay (Delayed Flights Only) | `{ FIXED : AVG(IF [DelayMinutes] > 15 THEN [DelayMinutes] END) }` |

## Dashboard layout (3 sheets → 1 dashboard)

1. **KPI strip** — Number of Flights, % On-Time Performance, Avg Delay (min),
   % Cancelled — as text/BAN tiles across the top.
2. **Airline Performance** — bar chart of On-Time Performance % by Airline,
   sorted descending; color by performance (red-yellow-green diverging palette).
3. **Delay Reasons** — stacked bar or treemap of DelayReason counts, filtered to
   `[Is Delayed] = True`.
4. **Route Map** — symbol map or heat map using Origin/Destination pairs (you'll
   need a lat/long lookup table for the 10 airport codes, or use Tableau's
   built-in geocoding on airport names) sized by flight volume, colored by
   average delay.
5. **Time trend** — line chart of Avg Delay by month/week, with a filter action
   from the Airline Performance bar chart.

## Interactivity to add

- Dashboard filter: Airline (multi-select), Month (date range slider).
- Dashboard action: clicking a bar in "Airline Performance" filters the Route
  Map and Time Trend sheets.
- Tooltip: show Route, Airline, Avg Delay, and Cancellation Rate on hover.

## Publishing for your resume

Publish to **Tableau Public**, then link the published viz URL from your
GitHub README/portfolio site — recruiters can interact with it directly in
the browser without installing anything.
