<!-- All visuals are hosted in this repository. No external widgets or tracking. -->

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/identity-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/identity-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/identity-dark.svg">
  <img src="assets/identity-light.svg" alt="Maxime Farré — Financial Engineering, Asset Management &amp; Quantitative Systems" width="100%">
</picture>

Financial Engineering student at **ESILV Paris**, **Assistant Portfolio Manager intern at Acer Finance** (asset management & multi-management, previously Studies & Development intern at **Eurotitrisation**), and co-founder of **[Occifloc](https://occifloc.fr)**, a B2B textile customization company.

My work sits at the intersection of **investment analysis** (fund selection, asset allocation, look-through, risk & performance analytics) and **software engineering** (local financial data pipelines, backtesting engines, and process automation).

> Looking for a **final-year internship (*stage de fin d’études*) starting January 2028** in Asset Management, Multi-Management, Financial Analysis, or Quantitative Research.

<sub>Paris, France · French (native) · English (professional) · AMF Certification</sub>

**[Portfolio ↗](https://maxime-farre.xyz)** &nbsp; / &nbsp; **[LinkedIn ↗](https://www.linkedin.com/in/maxime-farre/)** &nbsp; / &nbsp; **[Email ↗](mailto:maxime@maxime-farre.xyz)**

<br>

<sub>01 / FLAGSHIP · PUBLIC · ACTIVE V2.1</sub>

## [Portfolio Engine ↗](https://github.com/MaximeFARRE/Portfolio-Engine)

A local institutional-style **Macro & Markets Terminal**, **Quantitative Strategy Lab**, and **Live Portfolio Monitor** — built on top of Financial Data Engine to analyze cross-asset regimes, optimize allocations, and stress-test strategies without cloud lock-in.

[![Portfolio Engine V2.1: Global Market & Macro Overview showing market monitor, live market regimes, global equities, and cross-asset performance.](assets/projects/portfolio-engine.png)](assets/projects/portfolio-engine.png)

<table>
<tr>
<td width="50%" valign="top">
<a href="assets/projects/portfolio-engine-fixed-income.png"><img src="assets/projects/portfolio-engine-fixed-income.png" alt="Portfolio Engine V2.1 Fixed Income view: US Treasury 1M–30Y yield curve, 1Y bootstrapped implied forwards, real TIPS curve, and yield-curve regime trajectory." width="100%"></a>
<sub><strong>Fixed Income &amp; Regimes</strong> · US Treasury curve, 1Y implied forwards, real TIPS &amp; curve deformation quadrants</sub>
</td>
<td width="50%" valign="top">
<a href="assets/projects/portfolio-engine-optimizer.png"><img src="assets/projects/portfolio-engine-optimizer.png" alt="Portfolio Engine Portfolio Optimizer view: out-of-sample comparison of 8 Skfolio optimization methods calibrated on Train and evaluated on Test." width="100%"></a>
<sub><strong>Portfolio Optimizer</strong> · 8 Skfolio methods calibrated on Train and evaluated out-of-sample on Test</sub>
</td>
</tr>
</table>

<sub>Actual V2.1 interface · Public macro &amp; market indices from local Financial Data Engine · Research use only, not investment performance · Click any screenshot for full resolution</sub>

<p><strong>Python · FastAPI · React 19 · TypeScript</strong><br><sub>skfolio · Optuna · DuckDB · SQLite · Lightweight Charts · Powered by Financial Data Engine</sub></p>

<details>
<summary>Architecture &amp; quantitative scope</summary>
<ul>
<li><strong>Macro &amp; Markets Terminal:</strong> Backend-driven <code>Overview</code>, <code>Markets</code> (Equities, Sectors, Factors, Fixed Income, Commodities, Currencies, Risk &amp; Sentiment), and <code>Economics</code> views with <code>⌘K</code> search, market-regime monitors, G4 daily yield curves, NBER recession shading, Taylor rule, and Shiller CAPE.</li>
<li><strong>Strategy Lab &amp; Validation:</strong> Long-only &amp; active backtesting, 8-method Skfolio optimization, grid/Optuna parameter search, walk-forward analysis, bootstrap validation, DSR / PBO overfitting diagnostics, and sealed out-of-sample testing.</li>
<li><strong>Live Portfolios:</strong> Daily DAG valuation, recursive look-through across underlying sleeves, multi-portfolio comparison, and signal/proposal workflows backed by a shared SQLite experiment registry (Python API, CLI, FastAPI &amp; React).</li>
</ul>
</details>

<br>

<sub>SELECTED SYSTEMS · DATA, WEALTH, AI &amp; OPERATIONS</sub>

<table>
<tr>
<td width="50%" valign="top">

<sub>02 / DATA INFRASTRUCTURE · PUBLIC · ACTIVE</sub>
<h3><a href="https://github.com/MaximeFARRE/Financial-Data-Engine">Financial Data Engine ↗</a></h3>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/financial-data-dark.svg">
  <img src="assets/projects/financial-data-light.svg" alt="Architecture diagram of Financial Data Engine: 44 macro and market data connectors feed a local versioned DuckDB store exposed through Python, CLI, and Portfolio Engine." width="100%">
</picture>
<p>Reusable local macro &amp; market data layer powering Portfolio Engine: <strong>44 connectors</strong> and <strong>1,464 active series</strong> stored in DuckDB with versioned observations, incremental sync, and health diagnostics.</p>
<p><strong>Python · DuckDB · pandas</strong><br><sub>Provider APIs → local DuckDB store → research tools</sub></p>
<details>
<summary>Connected sources &amp; capabilities</summary>
<p>Versioned time series, metadata provenance, point-in-time ALFRED vintages, automated quality checks (<code>health()</code>), and computed pandas indicators decoupled from downstream apps.</p>
<p>Central banks &amp; rates (ECB, FRED/ALFRED, NY Fed SOFR/ACM/GSCPI, Cleveland Fed, BoE, Bundesbank, Japan MoF, US Treasury), macro (BIS, Eurostat, World Bank, EIA, DBnomics, GPR), factors &amp; valuation (Kenneth French, AQR, Shiller, Damodaran, SEC EDGAR), and markets (MSCI, Amundi, SSGA, Cboe VIX/SKEW, VSTOXX, CFTC COT, Yahoo).</p>
</details>

</td>
<td width="50%" valign="top">

<sub>03 / PERSONAL WEALTH · PRIVATE · LOCAL-FIRST</sub>
<h3>Patrimoine App</h3>
<a href="assets/projects/patrimoine-app.png"><img src="assets/projects/patrimoine-app.png" alt="Actual Patrimoine App interface running on synthetic demo data: equity portfolio overview with market vs FX attribution, TWR vs MSCI World benchmark, and allocation charts." width="100%"></a>
<p>Local-first personal &amp; family wealth cockpit. Multi-account tracking, market vs FX return attribution, cashflow-adjusted TWR vs MSCI World, Bankin &amp; Trade Republic imports, and Monte Carlo projections.</p>
<p><strong>Next.js · TypeScript · SQLite</strong><br><sub>React 19 · Tailwind CSS · Recharts · Vitest · Demo seed data</sub></p>
<details>
<summary>Capabilities &amp; lineage</summary>
<p>Family/member scoping, accounts, transactions, cash-flow Sankey, portfolio look-through, private assets, deterministic constant-euro projections, Monte Carlo simulations, stress tests, and rollbackable CSV/JSON imports.</p>
<p>Full TypeScript/Next.js rewrite of the legacy PyQt6 <a href="https://github.com/MaximeFARRE/portfolio-tracker">portfolio-tracker ↗</a>.</p>
</details>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<sub>04 / LOCAL AI SYSTEMS · PRIVATE · EXPERIMENTAL V0.3</sub>
<h3>Agent Lab</h3>
<a href="assets/projects/agent-lab.png"><img src="assets/projects/agent-lab.png" alt="Actual Agent Lab V0.3 interface in synthetic mode: independent verification diff, React Flow workflow execution graph, and run inspector." width="100%"></a>
<p>Local sandbox for supervising autonomous AI agent workflows using open-weight Ollama models — with React Flow execution graphs, independent verification diffs, SQLite trace history, and token/hardware analytics.</p>
<p><strong>TypeScript · Node.js · Ollama · SQLite</strong><br><sub>React · Vite · Playwright · Synthetic mode only</sub></p>
<details>
<summary>Isolation &amp; observability</summary>
<p>File-driven workflows, explicit skill loading, sandboxed execution on synthetic Git and documentation fixtures, independent post-run verification, SQLite run history, token metrics, and macOS <code>macmon</code> hardware telemetry. Real-project automation remains gated.</p>
</details>

</td>
<td width="50%" valign="top">

<sub>05 / BUSINESS SOFTWARE · PRIVATE · PRODUCTION</sub>
<h3>Numerus</h3>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/numerus-dark.svg">
  <img src="assets/projects/numerus-light.svg" alt="Workflow diagram of Numerus: CRM & leads, margin-aware quoting, orders, production scheduling, and operational automation for Occifloc. No client data is shown." width="100%">
</picture>
<p>Internal B2B ERP &amp; CRM built in production for <strong>Occifloc</strong> — connecting CRM pipelines, margin-aware quoting, order validation, workshop scheduling, and operational automation.</p>
<p><strong>ERP · CRM · Operational Automation</strong><br><sub>Active internal system · Confidential B2B operations</sub></p>
<details>
<summary>Business workflows</summary>
<p>Commercial pipeline management, pricing &amp; margin controls, quoting, order tracking, workshop production scheduling, client follow-ups, and automated operational workflows.</p>
</details>

</td>
</tr>
</table>

<sub>Provenance: Portfolio Engine, Patrimoine App (isolated demo seed), and Agent Lab (synthetic mode) show real application captures with no personal, client, or confidential data. Financial Data Engine and Numerus show architecture/workflow diagrams.</sub>

<br>

### More Selected Work

| Project | Scope |
| :--- | :--- |
| **[Options Pricing ↗](https://github.com/MaximeFARRE/options-pricing-cpp)** | `C++17` · Academic pricing library: Black–Scholes, Monte Carlo & CRR binomial trees for European, American, digital & Asian arithmetic options. |
| **[SportTrack ↗](https://github.com/MaximeFARRE/SportTrack)** | `Next.js · Supabase` · Multi-user endurance training platform with Strava/Garmin sync, ATL/CTL/TSB & ACWR injury-risk metrics, and group coaching calendars. |
| **[Bankin Extension ↗](https://github.com/MaximeFARRE/bankin-patrimoine-extension)** | `TypeScript` · Local Chrome extension exporting Bankin accounts, categories & transactions into normalized JSON / CSV. |
| **[ML Portfolio Optimization ↗](https://github.com/MaximeFARRE/ml-portfolio-optimization)** | `Python · scikit-learn` · ESILV benchmark comparing Equal-Weight, Markowitz MVP, Random Forest & Logistic Regression allocations on the S&P 500. |
| **CFA Learning Engine** · *Private* | `Python · SQLite · Ollama` · Local study engine exploring document extraction, structured source memory, quality-gated flashcards & LLM evaluation. |

<br>

### Core Stack & Financial Tools

| Domain | Tools & Technologies |
| :--- | :--- |
| **Finance & Markets** | FactSet · Bloomberg Terminal · Excel / VBA · AMF Certification |
| **Quant & Data** | Python · DuckDB · SQL · pandas · NumPy · SciPy · scikit-learn · skfolio · Optuna · C++17 |
| **Applications & Storage** | TypeScript · React · Next.js · FastAPI · SQLite · PostgreSQL / Supabase |
| **Workflow & Quality** | Git · GitHub Actions · pytest · Vitest · Playwright · Ollama |
