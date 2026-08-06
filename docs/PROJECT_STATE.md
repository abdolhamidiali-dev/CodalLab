\# PROJECT\_STATE.md



\# CodalLab Project State



Version: 2.0



Last Update:

2026-07-22



\---



\# Vision



CodalLab is a professional fundamental analysis platform for Tehran Stock Exchange.



The long-term objective is to convert Codal reports into a complete investment intelligence platform including:



\- Report Collection

\- Report Classification

\- Parsing

\- Normalization

\- Financial Statement Analysis

\- Operational Analysis

\- Historical Analysis

\- Risk Analysis

\- Valuation

\- Composite Scoring

\- Investment Decision

\- Ranking

\- Dashboard

\- Prediction



PROJECT\_STATE.md is the single source of truth for the implementation state of the project.



Whenever implementation changes, this document must be updated.



\---



\# Purpose



PROJECT\_STATE.md describes:



\- Current implementation

\- Existing modules

\- Stable architecture

\- Current development status

\- Development rules

\- Current roadmap



It does NOT describe future ideas unless they are already approved.



Architecture decisions belong to:



ARCHITECTURE.md



Implementation reality belongs here.



\---



\# Current Stable Architecture



Current production architecture:



Codal Reports

&#x20;       │

&#x20;       ▼

Downloader

&#x20;       │

&#x20;       ▼

Archive Database

&#x20;       │

&#x20;       ▼

History Loader

&#x20;       │

&#x20;       ├───────────────┐

&#x20;       ▼               ▼

Monthly Pipeline   Financial Pipeline

&#x20;       │               │

&#x20;       ▼               ▼

Historical Engine  Financial Statement Mapper

&#x20;       │               │

&#x20;       ▼               ▼

Operational Analysis

&#x20;       │

&#x20;       ▼

Risk Engine

&#x20;       │

&#x20;       ▼

Composite Score Engine

&#x20;       │

&#x20;       ▼

Investment Decision Engine

&#x20;       │

&#x20;       ▼

Ranking Engine

&#x20;       │

&#x20;       ▼

Fundamental Report Engine

&#x20;       │

&#x20;       ▼

Dashboard Formatter

&#x20;       │

&#x20;       ▼

Dashboard Layout

&#x20;       │

&#x20;       ▼

Dashboard UI



\---



\# Design Principles



The architecture follows these principles:



\- Single Responsibility Principle

\- Separation of Concerns

\- Pipeline Architecture

\- Layer Isolation

\- Extend Existing Components

\- No Duplicate Responsibility



Business logic never exists inside:



\- Dashboard

\- Formatter

\- Models

\- Theme

\- Layout



Presentation never exists inside:



\- Engines

\- Ratio Engine

\- Financial Analysis

\- Risk Engine



\---



\# Current Project Structure



src/



├── analyzer/

│

├── codal/

│

├── command/

│

├── config/

│

├── dashboard/

│

├── database/

│

├── domain/

│

├── downloads/

│

├── models/

│

├── parsers/

│

├── reports/

│

├── services/

│

└── tests/



\---



\# Development Contract



Every future developer MUST follow these rules.



Before any implementation:



1\.

Read PROJECT\_STATE.md completely.



2\.

Inspect existing implementation.



3\.

Reuse existing modules.



4\.

Never redesign architecture without approval.



5\.

Never duplicate an existing responsibility.



6\.

Implement one development step only.



7\.

Run tests.



8\.

Wait for verification before next step.



\---



\# Response Contract



Every implementation response must include:



\- File path

\- Complete replacement code (if required)

\- Test command

\- Wait for test result



No multiple implementation steps are allowed inside one response.



\---



\# Single Source Of Truth



PROJECT\_STATE.md is authoritative.



If code assumptions conflict with PROJECT\_STATE.md:



PROJECT\_STATE.md wins.



If PROJECT\_STATE.md conflicts with ARCHITECTURE.md:



Current implementation wins until architecture migration is approved.



\# Current Stable Modules



The following modules exist and are considered stable.



They must be extended.



They must NOT be recreated.



\---



\# Models



Stable models:



```

models/

├── fundamental\_profile.py

├── financial\_data.py

├── normalized\_financial\_data.py

└── report.py

```



Responsibilities:



\- Data representation only

\- No calculations

\- No business logic



\---



\# Financial Pipeline



Stable financial pipeline:



```

analyzer/



├── financial\_statement\_pipeline.py

├── financial\_statement\_pipeline\_adapter.py

├── fundamental\_analysis\_pipeline.py

└── fundamental\_analysis\_engine.py

```



Responsibilities:



Connect financial statement processing stages.



\---



\# Financial Analysis Components



Stable modules:



```

analyzer/



├── ratio\_engine.py

├── fundamental\_report\_engine.py

└── fundamental\_scoring\_engine.py

```



Responsibilities:



\## Ratio Engine



Responsible for:



\- Financial ratio calculations

\- Liquidity ratios

\- Profitability ratios

\- Solvency ratios



No reporting responsibility.



\---



\## Fundamental Scoring Engine



Responsible for:



\- Financial scoring

\- Score aggregation

\- Grade generation



No dashboard responsibility.



\---



\## Fundamental Report Engine



Responsible for:



\- Creating final fundamental analysis report structure



No calculation.



No scoring.



\---



\# Dashboard Layer



Dashboard architecture is stable.



Current modules:



```

dashboard/



├── dashboard\_engine.py

├── dashboard\_formatter.py

├── dashboard\_layout.py

├── dashboard\_schema.py

├── dashboard\_theme.py

└── score\_card\_builder.py

```



\---



\# Dashboard Responsibilities



Dashboard layer only handles:



\- Data preparation

\- Structure creation

\- Presentation format



Dashboard does NOT:



\- Calculate ratios

\- Calculate scores

\- Analyze financial statements

\- Make investment decisions



\---



\# Dashboard Components



\## Dashboard Schema



Responsibility:



Defines standard dashboard structure.



Current sections:



\- Header

\- Score Card

\- Profitability

\- Liquidity

\- Solvency

\- Growth

\- Valuation

\- Risk

\- Historical

\- Decision

\- Charts

\- Alerts

\- Footer



\---



\## Dashboard Formatter



Responsibility:



Convert analysis output into dashboard format.



No calculations.



\---



\## Dashboard Layout



Responsibility:



Arrange dashboard sections.



No rendering.



No business logic.



\---



\## Dashboard Theme



Responsibility:



Store:



\- Colors

\- Fonts

\- Visual settings



No UI framework dependency.



\---



\## Score Card Builder



Responsibility:



Build dashboard score cards.



No scoring logic.



\---



\# Current Pipelines



\## Monthly Analysis Pipeline



Status:



Stable.



Flow:



```

Codal Monthly Report



&#x20;       ↓



MonthlyReportParser



&#x20;       ↓



MonthlySalesNormalizer



&#x20;       ↓



NumberNormalizer



&#x20;       ↓



Monthly KPI Engine



&#x20;       ↓



Growth Engine



&#x20;       ↓



Score Engine



&#x20;       ↓



Monthly Analysis Engine

```



Current outputs:



\- Production Growth

\- Sales Growth

\- Revenue Growth

\- Inventory Change

\- Average Selling Price

\- Score

\- Grade



Verified companies:



\- فسبزوار

\- فولاد

\- شپنا



\---



\# Financial Statement Pipeline



Status:



Partially completed.



Flow:



```

Codal Financial Report



&#x20;       ↓



FinancialStatementParser



&#x20;       ↓



FinancialStatementMapper



&#x20;       ↓



Normalized Financial Data



&#x20;       ↓



Income Statement Analysis



&#x20;       ↓



Balance Sheet Analysis



&#x20;       ↓



Cash Flow Analysis



&#x20;       ↓



Ratio Engine



&#x20;       ↓



Financial Score

```



Current completed:



\- Parser

\- Mapper

\- Pipeline Structure



Current incomplete:



\- Real financial calculations

\- Advanced normalization

\- Financial history connection



\---



\# Historical Analysis



Status:



Stable.



Engine:



```

HistoricalEngine

```



Input:



Historical monthly reports.



Output:



\- Revenue Trend

\- Production Trend

\- Sales Trend

\- Price Trend

\- Average Growth

\- Trend Score



Example:



```

Trend Score: 80

Grade: A

```



\---



\# Risk Analysis



Status:



Implemented.



Location:



```

analyzer/risk\_engine.py

```



Input:



\- Financial ratios

\- Operational metrics



Output:



Example:



```

risk\_score: 70



grade:

MEDIUM



warnings:

\[

"Moderate debt level",

"Average liquidity",

"Production declining"

]

```



\---



\# Composite Scoring



Status:



Implemented.



Engine:



```

CompositeScoreEngine

```



Formula:



```

Financial Score



\+



Operational Score



\+



Historical Trend Score



\+



Risk Score



=



Composite Score

```



Example:



```

Total Score: 81



Grade: A

```



\---



\# Investment Decision Engine



Status:



Implemented.



Output:



Possible decisions:



\- BUY

\- HOLD

\- WATCH

\- SELL



Example:



```

Decision:

HOLD



Confidence:

81

```



\---



\# Ranking Engine



Status:



Implemented.



Current output:



Example:



```

COMPANY RANKING



1 - فسبزوار

Score:81

Grade:A

Decision:HOLD



2 - فولاد

Score:81

Grade:A

Decision:HOLD



3 - شپنا

Score:70

Grade:B

Decision:HOLD

```



\# Database Layer



\## Database



Technology:



SQLite



Database file:



database/codallab.db



Status:



Stable



Responsibilities:



\- Connection management

\- Transaction management

\- Table creation



\---



\# Repository Layer



Current repositories:



database/



├── company\_repository.py

├── history\_repository.py

├── analysis\_result\_repository.py



Responsibilities:



\- Persist entities

\- Read historical data

\- Store analysis results



Repositories never contain:



\- Financial calculations

\- Business rules

\- Dashboard logic



\---



\# Implemented Database Tables



\## report\_history



Fields:



\- symbol

\- period

\- report\_type

\- publish\_date

\- excel\_file

\- excel\_url

\- archived



Purpose:



Store downloaded Codal reports.



\---



\## analysis\_results



Fields:



\- symbol

\- total\_score

\- grade

\- decision

\- financial\_score

\- operational\_score

\- trend\_score

\- risk\_score



Purpose:



Store final analysis results.



\# Current Test Status



Current verified status:



```

pytest

```



Latest verified result:



```

38 passed

```



\---



\# Verified Integration Tests



Stable tests:



\- test\_analysis\_pipeline.py

\- test\_financial\_statement\_pipeline.py

\- test\_codal\_mapper\_real\_data.py

\- test\_dashboard\_formatter.py

\- test\_dashboard\_layout.py

\- test\_dashboard\_schema.py

\- test\_dashboard\_sections.py



Dashboard architecture tests are currently passing.



\---



\# Stable Components



The following components have been verified through tests:



\- Monthly Analysis Pipeline

\- Financial Statement Mapper

\- Ratio Engine

\- Fundamental Analysis Pipeline

\- Dashboard Schema

\- Dashboard Formatter

\- Dashboard Layout

\- Dashboard Theme

\- Score Card Builder



\# Current Stable Milestone



CodalLab has successfully completed the following stable layers:



✓ Downloader



✓ Archive Database



✓ History Loader



✓ Monthly Analysis Pipeline



✓ Financial Statement Parser



✓ Financial Statement Mapper



✓ Financial Analysis Pipeline Structure



✓ Ratio Engine



✓ Fundamental Scoring Engine



✓ Composite Score Engine



✓ Investment Decision Engine



✓ Ranking Engine



✓ Fundamental Report Engine



✓ Dashboard Schema



✓ Dashboard Formatter



✓ Dashboard Layout



✓ Dashboard Theme



✓ Score Card Builder



\---



Current end-to-end architecture:



```

Codal Reports

&#x20;       │

&#x20;       ▼

Downloader

&#x20;       │

&#x20;       ▼

Archive

&#x20;       │

&#x20;       ▼

Parser

&#x20;       │

&#x20;       ▼

Normalization

&#x20;       │

&#x20;       ▼

Financial Analysis

&#x20;       │

&#x20;       ▼

Risk Analysis

&#x20;       │

&#x20;       ▼

Composite Score

&#x20;       │

&#x20;       ▼

Investment Decision

&#x20;       │

&#x20;       ▼

Ranking

&#x20;       │

&#x20;       ▼

Dashboard

```



Current project status:



\*\*Stable Foundation Completed\*\*



The project has moved beyond a report parser and is now a real investment analysis engine under continuous development.



\# Current Known Issues



The following issues are known and approved.



\---



\## Issue 1



Report classification is not completely reliable.



Current problem:



Some Financial Statement reports are detected as Monthly reports.



Required solution:



Improve ReportClassifier before ParserFactory dispatch.



\---



\## Issue 2



Some Codal Excel files cannot be parsed correctly.



Observed error:



```

list index out of range

```



Example:



```

شپنا\_1513235.xlsx

```



Before fixing:



\- Inspect the parser.

\- Identify the failing table.

\- Do not redesign the parser.



\---



\## Issue 3



HistoricalEngine currently analyzes only Monthly reports.



Financial Statement history is not yet connected.



The existing Monthly pipeline must remain unchanged.



\---



\## Issue 4



FinancialStatementAnalysisEngine currently prepares normalized data only.



The real calculation layer is still incomplete.



Future work should extend the current engine instead of replacing it.



\---



\## Issue 5



Dashboard currently displays the analysis correctly.



Future work should extend dashboard sections.



Dashboard must never perform:



\- Financial calculations

\- Scoring

\- Investment decisions



Those responsibilities belong to the analysis layer.

\# Current Development Priority



Development must continue in the following order.



\## Phase 1



Improve Report Classification.



Goal:



Correctly distinguish:



\- Monthly

\- Quarterly

\- Financial Statement



before ParserFactory.



\---



\## Phase 2



Complete Financial Statement Analysis.



Pipeline:



FinancialStatementMapper



↓



Normalized Financial Data



↓



IncomeStatementEngine



↓



BalanceSheetEngine



↓



CashFlowEngine



↓



RatioEngine



↓



FundamentalScoringEngine



\---



\## Phase 3



Improve Ranking Engine.



Planned features:



\- Sector comparison

\- Percentile ranking

\- Risk-adjusted ranking



\---



\## Phase 4



Expand Dashboard.



Complete the existing dashboard modules.



Possible extensions:



\- Liquidity panel

\- Solvency panel

\- Growth panel

\- Valuation panel

\- Charts

\- Alerts



No business logic may be added to Dashboard.



\---



\## Phase 5



Prediction Layer.



Future components:



\- Trend Prediction Engine

\- Revenue Forecast

\- Production Forecast

\- Financial Forecast

\- Composite Score Forecast



Prediction must be implemented as a separate pipeline.



\---



\# Existing Stable Files



The following modules already exist.



Always extend them instead of creating duplicates.



\## Models



\- models/fundamental\_profile.py

\- models/financial\_data.py

\- models/normalized\_financial\_data.py

\- models/report.py



\## Financial Pipeline



\- analyzer/financial\_statement\_pipeline.py

\- analyzer/financial\_statement\_pipeline\_adapter.py

\- analyzer/fundamental\_analysis\_pipeline.py

\- analyzer/fundamental\_analysis\_engine.py



\## Financial Analysis



\- analyzer/ratio\_engine.py

\- analyzer/fundamental\_report\_engine.py

\- analyzer/fundamental\_scoring\_engine.py



\## Dashboard



\- dashboard/dashboard\_engine.py

\- dashboard/dashboard\_schema.py

\- dashboard/dashboard\_formatter.py

\- dashboard/dashboard\_layout.py

\- dashboard/dashboard\_theme.py

\- dashboard/score\_card\_builder.py



\---



\# Forbidden Changes



Without explicit approval, the following are forbidden.



\## Architecture



\- Redesign architecture

\- Merge independent layers

\- Bypass pipelines



\## Files



\- Rename stable files

\- Move stable files

\- Duplicate existing modules



\## Business Logic



Never place calculations inside:



\- Dashboard

\- Formatter

\- Layout

\- Theme

\- Models



Never place presentation logic inside:



\- Ratio Engine

\- Financial Engines

\- Risk Engine

\- Scoring Engine



\---



\# Final Development Rules



Every implementation must follow these rules.



1\. Read PROJECT\_STATE.md completely.



2\. Inspect existing code before modifying it.



3\. Reuse existing modules whenever possible.



4\. Modify one file at a time.



5\. Provide complete replacement code.



6\. Provide the test command.



7\. Wait for test results.



8\. Preserve backward compatibility.



9\. Never create duplicate responsibilities.



10\. Update PROJECT\_STATE.md whenever the implementation changes.



\---



End of PROJECT\_STATE.md





\# Absolute Architecture Rule



The assistant is NOT allowed to redesign the architecture.



The assistant must first search for an existing module before proposing a new file.



If an existing module already satisfies the responsibility, it MUST be extended.



Creating duplicate Engines, Pipelines, Formatters, Models or Services is forbidden.



Architecture changes require explicit user approval.



\# Communication Contract



The assistant must never continue automatically.



Every response must contain exactly one implementation step.



After providing code, the assistant must stop and wait for the user's test result.



If the test fails, only the reported error may be fixed.



No unrelated refactoring is allowed.

