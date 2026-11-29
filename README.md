<!-- All visuals are hosted in this repository. No external widgets or tracking. -->

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/identity-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/identity-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/identity-dark.svg">
  <img src="assets/identity-light.svg" alt="Maxime Farré — Finance, data &amp; systems" width="100%">
</picture>

Financial Engineering student at **ESILV Paris**, **Assistant Portfolio Manager intern at Acer Finance** in asset management & multi-management, and co-founder of **[Occifloc](https://occifloc.fr)**, a B2B textile customization company.

My internship focuses on fund selection, asset allocation, risk analysis, backtesting and financial process automation.

<sub>Paris, France · French (native) · English (professional) · AMF Certification</sub>

**[Portfolio ↗](https://maxime-farre.xyz)** &nbsp; / &nbsp; **[LinkedIn ↗](https://www.linkedin.com/in/maxime-farre/)** &nbsp; / &nbsp; **[Email ↗](mailto:maxime@maxime-farre.xyz)**

<br>

<sub>SELECTED WORK / 01 · FLAGSHIP · ACTIVE V2</sub>

## [Portfolio Engine ↗](https://github.com/MaximeFARRE/Portfolio-Engine)

A local quantitative research terminal. Build portfolio strategies, explore allocations and test their robustness — from backtesting to walk-forward analysis and overfitting controls.

[![Portfolio Engine V2: the real Strategy Lab interface showing a backtest calculated from synthetic test data.](assets/projects/portfolio-engine.png)](assets/projects/portfolio-engine.png)

<sub>Actual application · Synthetic test data · Not investment performance</sub>

<p><strong>Python · FastAPI · React · TypeScript</strong><br><sub>skfolio / Optuna / pandas / SQLite · Powered by Financial Data Engine</sub></p>

<details>
<summary>Research capabilities</summary>
<p>Long-only backtesting, portfolio optimization, constrained allocation and strategy-parameter search, walk-forward analysis, stress tests and bootstrap validation. A SQLite experiment registry shared by the Python API, CLI, HTTP API and React interface.</p>
</details>

<br>

<table>
<tr>
<td width="50%" valign="top">

<sub>02 / FINANCIAL DATA · ACTIVE</sub>
<h3><a href="https://github.com/MaximeFARRE/Financial-Data-Engine">Financial Data Engine ↗</a></h3>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/financial-data-dark.svg">
  <img src="assets/projects/financial-data-light.svg" alt="Architecture diagram: macro and market data providers feed local DuckDB storage, exposed through Python and a CLI." width="100%">
</picture>
<p>Macro &amp; market data infrastructure. Collect, validate and serve time series from a reusable local store.</p>
<p><strong>Python · DuckDB · pandas</strong><br><sub>Provider APIs → local storage → research tools</sub></p>
<details>
<summary>Sources &amp; capabilities</summary>
<p>Histories, metadata, available revisions, data health diagnostics and computed pandas indicators, decoupled from downstream applications.</p>
<p>FRED/ALFRED, ECB, BIS, Eurostat, World Bank, Yahoo Finance, DBnomics, INSEE and EIA.</p>
</details>

</td>
<td width="50%" valign="top">

<sub>03 / LOCAL AI · EXPERIMENTAL V0.3</sub>
<h3><a href="https://github.com/MaximeFARRE/agent-lab">Agent Lab ↗</a></h3>
<a href="assets/projects/agent-lab.png"><img src="assets/projects/agent-lab.png" alt="Actual Agent Lab interface in synthetic mode: a documentation workflow, its execution graph and event inspector." width="100%"></a>
<p>A local sandbox for AI agent workflows, with execution graphs, supervision and observability. Experimental, using synthetic tasks.</p>
<p><strong>TypeScript · Ollama · SQLite</strong><br><sub>React / Vite / Playwright</sub></p>
<details>
<summary>Scope &amp; observability</summary>
<p>Synthetic Git and documentation workflows, skills loading, SQLite run history, token metrics and local hardware monitoring. Real-project automation remains gated.</p>
</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<sub>04 / PERSONAL FINANCE</sub>
<h3><a href="https://github.com/MaximeFARRE/patrimoine-app">Patrimoine App ↗</a></h3>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/patrimoine-dark.svg">
  <img src="assets/projects/patrimoine-light.svg" alt="Concept diagram of Patrimoine App: accounts, investments and cash flows connect to a local wealth overview. No personal financial data is shown." width="100%">
</picture>
<p>Local-first wealth management for individuals &amp; families. Track assets and cash flows, import transactions and explore projections.</p>
<p><strong>Next.js · TypeScript · SQLite</strong><br><sub>React / Tailwind CSS / Recharts / Vitest</sub></p>
<details>
<summary>Capabilities &amp; lineage</summary>
<p>Accounts, investments, transactions, credits and allocation; Bankin and Trade Republic imports, deterministic projections, Monte Carlo simulations and stress tests.</p>
<p>A full rewrite of the legacy PyQt6 <a href="https://github.com/MaximeFARRE/portfolio-tracker">portfolio-tracker</a>.</p>
</details>

</td>
<td width="50%" valign="top">

<sub>05 / BUSINESS SOFTWARE · PRIVATE</sub>
<h3>Numerus</h3>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/numerus-dark.svg">
  <img src="assets/projects/numerus-light.svg" alt="Workflow diagram of Numerus: quoting, orders and production. Private internal Occifloc software; no client data or application screenshot." width="100%">
</picture>
<p>Occifloc’s internal ERP &amp; CRM. Connect quoting, orders and production with commercial pipelines and operational automation.</p>
<p><strong>ERP · CRM · Automation</strong><br><sub>Active · Private repository</sub></p>
<details>
<summary>Business workflows</summary>
<p>Commercial pipelines, quoting, orders, production tracking, client follow-ups and operational workflow automation.</p>
</details>

</td>
</tr>
</table>

<sub>Agent Lab: earlier workflow UI in synthetic mode. Other card visuals: architecture or workflow diagrams, not interface mockups.</sub>

<br>

<details>
<summary><strong>More projects</strong> · Quant finance, developer tools &amp; training</summary>

| Project | Focus |
| :--- | :--- |
| **[Options Pricing ↗](https://github.com/MaximeFARRE/options-pricing-cpp)** | C++17 · Academic pricing library: Black–Scholes, Monte Carlo & CRR trees; European, American, digital & Asian arithmetic options. |
| **[Vibe Coding Reference ↗](https://github.com/MaximeFARRE/vibe-coding-reference)** | Python · AI-assisted development, code quality, context management, audits & verification. Being simplified around skills. |
| **CFA Learning Engine** · Private | Python / SQLite / Ollama · Experimental document extraction, structured source memory & model evaluation. Study modules planned. |
| **[SportTrack ↗](https://github.com/MaximeFARRE/SportTrack)** | Next.js / TypeScript / Supabase · Athlete & coach training platform, Strava sync, load indicators, session logs & group calendars. |
| **[Bankin Extension ↗](https://github.com/MaximeFARRE/bankin-patrimoine-extension)** | TypeScript · Local Chrome extension exporting accounts, categories & transactions to normalized JSON / CSV. |

</details>

<br>

<details>
<summary><strong>Full toolkit</strong></summary>

<p><strong>Languages</strong> &nbsp; Python / TypeScript / SQL / C++<br><strong>Quant &amp; data</strong> &nbsp; DuckDB / pandas / NumPy / SciPy / scikit-learn / Plotly / skfolio / Optuna<br><strong>Web &amp; storage</strong> &nbsp; React / Next.js / FastAPI / SQLite / PostgreSQL<br><strong>Workflow</strong> &nbsp; Git / GitHub Actions / Ollama</p>
</details>
