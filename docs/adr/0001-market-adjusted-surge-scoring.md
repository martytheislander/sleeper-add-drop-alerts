# 1. Market-Adjusted Surge Scoring

- Status: Accepted
- Date: 2026-12-01

## Context

A player's short-window count is not sufficient to identify unusual roster activity. Platform-wide waiver waves, Sunday morning activity, and news cycles can increase every player's add or drop count.

## Decision

Estimate the player's usual hourly rate as:

`(24-hour count - 1-hour count) / 23`

Use the 1-hour count divided by this baseline as the player's raw ratio. If at least 10 usable baselines are available, normalize that raw ratio by the median raw ratio across the market. Alert only when the market-adjusted ratio meets the configured threshold.

When a player is absent from the long-window top-N result, use the smallest long-window count as an upper bound. This produces a conservative lower-bound ratio instead of assuming a missing player has zero baseline activity.

## Consequences

- Platform-wide activity is less likely to generate false alerts.
- Players at or near the bottom of the long-window ranking receive conservative estimates.
- The market factor and baseline requirements make the displayed ratio sensitive to the contents of the top-N API response.
