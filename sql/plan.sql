-- Annual figures are in euros. Each multiplier acts on a separate revenue stream.
CREATE VIEW drivers AS
SELECT s.*,p.year,p.registered,round(p.registered*p.active_rate) AS active_users,
       (featured_jobs+recruiter_accounts+basic_pages+premium_pages+enterprise)*employer_pct/100.0 AS employers,
       individual*subscription_pct/100.0 AS subscriptions,
       advertising*ad_pct/100.0 AS ads,opex*cost_pct/100.0 AS fixed,
       1-variable_pct/100.0 AS gross_margin
FROM plan p CROSS JOIN scenarios s;

CREATE VIEW forecast AS
WITH pnl AS (
 SELECT *, employers+subscriptions+ads AS revenue,
        (employers+subscriptions+ads)*gross_margin-fixed AS operating,
        fixed/gross_margin AS break_even FROM drivers
), runway AS (
 SELECT *,sum(operating) OVER(PARTITION BY scenario ORDER BY year
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative
 FROM pnl
)
SELECT scenario,year,registered,active_users,round(employers,2) AS employers,
 round(subscriptions,2) AS subscriptions,round(ads,2) AS ads,round(revenue,2) AS revenue,
 round(fixed,2) AS fixed,round(operating,2) AS operating,round(break_even,2) AS break_even,
 round(cumulative,2) AS cumulative,round(funding+cumulative,2) AS closing_cash,
 round(max(0,break_even-revenue),2) AS revenue_gap,
 round(max(0,break_even-subscriptions-ads),2) AS employer_target
FROM runway;
