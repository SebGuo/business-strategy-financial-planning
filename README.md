[Sebastian Guo](https://github.com/SebGuo) &nbsp; / &nbsp; **A03** &nbsp; / &nbsp; Business strategy &nbsp; / &nbsp; [Case study](https://sebguo.github.io/cases/a03/) · [Portfolio](https://sebguo.github.io/)

# Business Strategy & Financial Planning / BlockBuddy

**Sebastian Guo · A blockchain information and careers platform**

Market entry, employer monetisation and five-year funding needs.

**[Live dashboard ↗](https://sebguo.github.io/business-strategy-financial-planning/)** · [All UPF cases](https://sebguo.github.io/upf-business-analytics/) · [Financial model](sql/plan.sql) · [Scenario comparison](results/decisions.csv) · [Sensitivity analysis](results/sensitivity.csv)

Can a blockchain information and recruitment platform fund its launch if advertising arrives later than planned?

**UPF-BSM · Master’s thesis** · 120 survey responses · Seven revenue streams · Six cases · 55 sensitivity combinations · Python and SQL

![BlockBuddy five-year financial plan](preview.png)

## Executive summary

**Start with a paid employer pilot. Keep advertising out of committed spending decisions until contracts exist.** In year 4 the plan earns €94,280, but removing €100,000 of advertising eliminates €95,000 of gross profit and leaves a €720 loss.

| Evidence | Decision | What would change it |
|---|---|---|
| 113 of 120 respondents reported difficulty assessing source credibility. | Test repeat use of ratings and moderated posts among Chinese-speaking blockchain professionals. | Persistent use and a manageable moderation workload support expansion. |
| At 95% gross margin, €744,000 of year 4 operating cost requires €783,158 in revenue. | Without advertising, close the €758 revenue gap before counting on break-even. | One incremental recruiter account for four months at €200/month would cover the modelled gap at unchanged fixed cost. |
| A 20% shortfall in employer revenue causes a €23,596 year 4 loss even with advertising. | Measure paid conversion and renewals before increasing headcount. | Signed employer commitments and collected payments support the plan. |
| The combined downside first runs short in year 3. | Rephase hiring or secure up to €333,545 of additional funding in that case. | A monthly cash schedule may identify an earlier or larger need. |

## Business context and data sources

BlockBuddy connects structured employer and project ratings, moderated anonymous observations and specialist job listings. General social channels provide speed. Job boards provide listings. The initial hypothesis is that searchable reputation context improves repeat use and makes a specialised hiring audience valuable to employers.

The research and baseline come from the UPF-BSM business plan, financial plan sections 3.4–3.11 and thesis defence. The independent extension converts the assumptions into reproducible SQL, separates employer demand from advertising, and adds a cash sensitivity grid. The projections describe a proposed business. None of the revenue or funding figures are realised results.

[Survey aggregates](data/research.csv) describe a targeted sample. Multiple answers were possible. The results support an information-quality problem. They leave willingness to pay, retention, moderation costs and acquisition costs unmeasured.

## Market entry and operating controls

| Stage | What to test | Evidence needed before expansion |
|---|---|---|
| Reach active professionals | Offer ratings and moderated posts through specialist communities. | Repeat readers, useful contributions, disputes and moderation minutes per post |
| Test hiring demand | Pilot featured listings at €99–199 per post and recruiter accounts at €200 per month. | Paid trials, qualified applicants, renewal and servicing cost per employer |
| Allocate spending | Compare employer contribution with the additional cost of growth and governance. | Renewed contracts, available cash and the effect of slower advertising sales |

## Financial mechanics

[Annual inputs](data/plan.csv) separate job posts, recruiter accounts, two company-page tiers, enterprise packages, individual subscriptions and advertising. The first five form employer revenue. Registered and active users describe the target scale. They do not automatically generate payments.

- Operating result = revenue × 95% − annual operating costs.
- Year-end cash = €650,000 initial funding + cumulative operating results. The model approximates cash flow before taxes, debt service, capital investment and working-capital movements.
- Annual break-even is the first non-negative operating year. Recovery is the first year cumulative operating results are non-negative. Under the base case these occur in years 4 and 5 respectively.
- Minimum extra funding is the absolute value of the deepest negative year-end balance, floored at zero. Negative balances represent unmet needs. They assume the company can continue operating while a bridge is arranged.

## Stress tests

| Scenario | Year 4 result | Lowest year-end cash | First profitable year |
|---|---:|---:|---:|
| Base | €94,280 | €157,715 | 4 |
| No advertising | −€720 | €133,245 | 5 |
| Employer revenue −20% | −€23,596 | €61,064 | 5 |
| Operating costs +15% | −€17,320 | −€1,805 | 5 |
| Combined downside | −€245,586 | −€333,545 | 5 |
| Employer revenue +20% | €212,156 | €230,770 | 4 |

The combined downside applies −20% to employer revenue, −10% to individual subscriptions, zero advertising and +15% to fixed operating costs. These are illustrative assumptions applied across all years. The [55-cell grid](results/sensitivity.csv) varies employer and advertising revenue only. Each percentage is relative to plan. No probabilities are assigned.

## Reproduce

Open the downloaded **index.html** directly in a browser. The Stress test tab starts with zero advertising. To rebuild with Python 3.12, use a fresh virtual environment.

~~~sh
python -m pip install -r requirements.txt
python build.py
python -m unittest -v
~~~

[Annual results](results/forecast.csv) · [Scenario inputs](data/scenarios.csv) · [SQL decision logic](sql/decisions.sql). Calculations use euros before rounding. The thesis displayed rounded thousands. Figures may differ slightly at display precision.

---

Personal portfolio by Sebastian Guo · MSc in Management, Business Analytics · UPF Barcelona School of Management. The school mark identifies the academic context. This is an independent presentation of the work.
