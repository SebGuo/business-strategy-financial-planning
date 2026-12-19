SELECT scenario,
 min(CASE WHEN operating>=0 THEN year END) AS first_profit,
 min(CASE WHEN cumulative>=0 THEN year END) AS recovery,
 min(CASE WHEN closing_cash<0 THEN year END) AS first_shortfall,
 min(closing_cash) AS lowest_year_end,
 max(0,-min(closing_cash)) AS bridge_needed,
 max(CASE WHEN year=4 THEN operating END) AS y4_operating,
 max(CASE WHEN year=4 THEN revenue_gap END) AS y4_gap,
 max(CASE WHEN year=5 THEN closing_cash END) AS y5_cash
FROM forecast GROUP BY scenario ORDER BY y4_operating DESC;
