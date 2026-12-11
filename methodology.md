# VALUORA | Financial methodology
Valuation date 31 March 2026; INR lakh except INR/share; end-of-year discounting; FY2027–FY2031. Income, market and asset approaches are complementary, not interchangeable. No formal valuation opinion, market quote or investment recommendation.

## Research and application guide
| Concept | Formula / required inputs | Interpretation, advantages and practical use | Assumptions, limitations and common errors |
|---|---|---|---|
| Corporate / intrinsic valuation | EV = PV operating cash flows; equity = EV minus net debt | Estimate economic worth independently of accounting profit; supports planning | Forecast uncertainty; not a guaranteed transaction price |
| Time value / PV / FV | PV=FV/(1+r)^n; FV=PV(1+r)^n | Compare cash at different dates | Match compounding frequency, currency and nominal/real rates |
| DCF | sum FCFF_t/(1+WACC)^t + PV terminal | Explicit operating economics and reinvestment | End-year timing; do not discount FCFF at cost of equity |
| FCFF | EBIT(1−T)+D&A−capex−increase OWC | Cash available to all capital providers | Normalized operating taxes; exclude borrowing and interest; losses may not yield immediate tax shields |
| FCFE | NI+D&A−capex−increase OWC+net borrowing | Cash available to common equity before distributions | Debt schedule and cash taxes must be consistent; discount at cost of equity if valuing FCFE |
| EV / equity | Equity=EV+cash−interest-bearing debt | Distinguish operating value from shareholder claim | No duplicate cash or debt; preferred/minority claims assumed absent |
| CAPM / cost of equity | Ke=Rf+levered beta×ERP | Required equity return for systematic risk | Illustrative risk-free, ERP and beta, not live observations; no mixing currencies |
| Risk-free / ERP | Rf is default-free nominal rate; ERP=expected market return−Rf | Compensate for time and equity market risk | Use appropriate currency and horizon; realized returns not guaranteed |
| Beta / capital structure | betaL=betaU[1+(1−T)D/E]; betaU=betaL/[1+(1−T)D/E] | Adjust operating risk for financial leverage | Assumes debt beta zero; use market-value weights or documented target |
| Cost of debt | Kd after tax=Kd(1−T) | Marginal borrowing cost and tax shield | Do not equate coupon with market borrowing cost; shields conditional on tax capacity |
| WACC | Ke×E/(D+E)+Kd(1−T)×D/(D+E) | Discount operating cash flows at target financing mix | Constant target structure is a simplification; zero equity weight invalid for relevering |
| Gordon terminal | FCFF5(1+g)/(WACC−g) | Capitalizes stable recurring postforecast flows | Require WACC>g and positive sustainable FCFF; normalize reinvestment and return on capital; avoid extreme g |
| Exit multiple | FY2031 EBITDA×terminal EV/EBITDA | Market-based terminal benchmark | Positive EBITDA and multiple; multiple must reflect terminal economics, not automatically today's peers |
| Comparable companies | Subject metric×median peer multiple | Transparent market proxy; range via quartiles | Synthetic here; select comparable industry, growth, margins, capital intensity and leverage; same metric dates |
| Precedent transactions | Subject EBITDA×transaction EV/EBITDA | Benchmark control transaction value | Illustrative 8x only; control premium, synergies, dates and transaction terms may differ |
| EV/EBITDA | EV/EBITDA | Compare operating valuations across financing mixes | Ignores capex and working capital; nonpositive EBITDA N/M |
| EV/Revenue | EV/revenue | Useful when profits volatile | Ignores margin differences; nonpositive revenue N/M |
| P/E | Equity market value/net income | Shareholder earnings multiple | Nonpositive earnings N/M; distorted by leverage and exceptional items |
| P/B | Equity market value/book equity | Balance sheet comparison | Nonpositive book equity N/M; historic cost/intangibles distort |
| Asset approach | Book equity=assets−liabilities; adjusted NAV=book equity+asset uplift−additional obligations−tax on adjustments | Useful for asset-heavy or distressed cases | No independent asset appraisal; illustrative uplift 80, liabilities 30, tax 20; do not average blindly |
| Sensitivity | Recompute EV with two drivers varied | Isolate assumption risk | Hold other inputs fixed; not probabilities |
| Scenarios | Reforecast bear/base/bull independently | Coherent alternative operating assumptions | Not probability-weighted; no prediction accuracy claim |
| Reverse DCF | solve EV(margin)−target=0 | Reveal assumptions implicit in an EV | Other drivers fixed; bracket root; no economic guarantee |

## Calculation sequence
1. Import FY2024–26 historical financials. OWC=AR+inventory−AP (excludes cash and debt).
2. Revenue_t=prior revenue×(1+growth); COGS=revenue×cogs_share; cash opex=prior opex×(1+opex_growth); EBITDA=revenue−COGS−opex; D&A=revenue×da_share; EBIT=EBITDA−D&A.
3. AR=revenue×(1−cash_sales_share)×collection_days/365; inventory=COGS×inventory_days/365; AP=COGS×supplier_days/365 (COGS proxy, not measured DPO). Delta OWC=current−prior.
4. Opening debt FY27=650; closing debt=opening+proceeds−repayment. Interest uses explicit first-year input, later opening debt×cost_debt (interest=-1 sentinel). PBT=EBIT−interest; taxes=max(0,PBT)×tax_rate; NI=PBT−tax.
5. FCFF as above; FCFE as above; closing cash=opening cash+FCFE−dividends. Negative cash is an unfunded gap; reserve gap=max(0,75−cash). No automatic loan. FCFF uses normalized tax even if EBIT negative; deferred tax/NOLs not modelled.
6. Discount FCFF with year-end factors; calculate terminal values independently; bridge at valuation-date debt 650 less cash 34=616. 1,000,000 assumed shares: equity lakh×0.1=INR/share. Do not use FY31 net debt in today's bridge.
7. Relative valuation uses five synthetic peers and inclusive quartiles. EV multiples deduct net debt once; equity multiples directly estimate equity. Reverse DCF assumes uniform 6% growth and constant EBITDA margin, keeping capex, COGS-linked OWC, D&A and tax fixed. Python uses bracketed Brent root on margin [5%,30%]; Excel solves the affine relationship using endpoint interpolation. Reject out-of-bracket targets.
8. Terminal-year FCFF growth is a simplifying continuation; it implicitly assumes sustainable reinvestment. Bear terminal FCFF is negative: raw algebra retained in CSV for diagnosis only, not a meaningful perpetual-growth result. Exit EV is also nonpositive in bear case; no usable per-share value. Consider turnaround or liquidation analysis instead.

## Worked example — base FY2027
Revenue 2592; COGS 1760.4; EBITDA 322.8; D&A 86.4; EBIT 236.4; OWC 586.306849; change −3.693151; capex 100. FCFF=236.4×.75+86.4−100+3.693151=167.393151. NI=132.3; FCFE=132.3+86.4−100+3.693151−60=62.393151. Cash=34+62.393151=96.393151.
Base CAPM: betaL=.9×(1+.75×.3/.7)=1.189285714; Ke=7%+1.189285714×6%=14.135714%; after-tax Kd=9.5%×.75=7.125%; WACC=12.0325%. PV explicit FCFF=667.266412; PV terminal=1955.100415; EV=2622.366827; equity=2006.366827; share value=200.636683.
