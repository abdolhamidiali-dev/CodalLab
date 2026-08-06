\# ARCHITECTURE



\## CodalLab Architecture Specification



Version: 1.1



\---



\# Purpose



This document defines the official software architecture of CodalLab.



It describes how the project is organized, how data flows through the system, and how every component interacts with the others.



This document is the architectural reference of the project.



If any implementation conflicts with this document, the implementation must be reviewed before acceptance.



This document works together with:



\- DEVELOPMENT\_CONTRACT.md

\- PROJECT\_STATE.md



Priority:



1\. DEVELOPMENT\_CONTRACT.md

2\. ARCHITECTURE.md

3\. PROJECT\_STATE.md



\---



\# 1. Architectural Philosophy



CodalLab is designed as a long-term fundamental analysis platform.



The architecture emphasizes:



\- High Cohesion

\- Low Coupling

\- Independent Analytical Modules

\- Stable Evolution

\- Maintainability

\- Testability



The architecture evolves.



It is never redesigned.



\---



\# 2. Core Design Principles



\## Single Responsibility Principle



Every component has one responsibility.



Every change should affect only one reason.



\---



\## Separation of Concerns



Parsing



Normalization



Storage



Loading



Analysis



Reporting



must remain completely separated.



\---



\## Dependency Inversion



High-level analytical modules never depend on implementation details.



They only depend on normalized business data.



\---



\## Single Source of Truth



Every analytical engine consumes exactly the same normalized financial data.



No engine creates its own financial dataset.



\---



\## No Engine Dependency



Engines are completely independent.



Engine-to-Engine communication is forbidden.



\---



\## Stateless Engines



Engines contain no internal state.



Same input



↓



Same output



\---



\## Evidence-Based Architecture



Architecture documents describe the real implementation.



They never describe hypothetical implementations.



Future ideas belong to the Future Evolution section.



\---



\# 3. Layered Architecture



External Sources



↓



Parser



↓



Normalizer



↓



Normalized Data



↓



Repository



↓



Loader



↓



Normalized Data Package



↓



Analytical Engines



↓



Report Engine



\---



\# 4. Layer Responsibilities



\## Parser



Responsibility



Read external resources.



Examples:



\- HTML

\- Excel

\- JSON

\- PDF



Output



Parsed Raw Data



Parser never performs:



\- business analysis

\- normalization

\- storage



\---



\## Normalizer



Responsibility



Convert Parsed Raw Data into standardized financial data.



Output



Normalized Data



Normalizer never performs:



\- calculations

\- scoring

\- storage



\---



\## Repository



Responsibility



Persistent storage.



Repository saves and loads data.



Repository never performs:



\- business logic

\- calculations

\- analysis



Current implementation



Repository Layer currently consists of multiple specialized repositories.



Example:



\- CompanyRepository

\- HistoryRepository

\- FundamentalRepository



Repository.py currently contains no shared base implementation.



This is intentional until a real abstraction becomes necessary.



\---



\## Loader



Responsibility



Build one complete analytical snapshot.



Loader reads normalized information from repositories.



Loader never performs analysis.



Loader never calculates indicators.



Loader is a Data Provider.



\---



\## Market Provider



Responsibility



Provide market information independently from financial statements.



Possible sources



\- TSETMC

\- Exchange API

\- Database

\- Cache



Analytical engines never know where market data originates.



\---



\# 5. Normalized Data



Normalized Data is the central business object of CodalLab.



Every engine consumes the same structure.



Typical contents:



\- Monthly Reports

\- Quarterly Reports

\- Balance Sheet

\- Income Statement

\- Cash Flow

\- Historical Reports

\- Company Metadata

\- Market Data



Normalized Data is the Single Source of Truth.



\---



\# 6. Analytical Engines



Every engine is independent.



Every engine consumes only Normalized Data.



No engine calls another engine.



\---



\## MonthlyEngine



Monthly report analysis.



\---



\## QuarterlyEngine



Quarterly report analysis.



\---



\## BalanceSheetEngine



Financial position analysis.



Examples



\- Liquidity

\- Debt

\- Assets

\- Equity



\---



\## IncomeStatementEngine



Profitability analysis.



Examples



\- Margins

\- Operating Profit

\- Net Profit



\---



\## CashFlowEngine



Cash generation analysis.



Examples



\- Operating Cash Flow

\- Free Cash Flow



\---



\## HistoricalEngine



Historical financial trend analysis.



Examples



\- Growth

\- Stability

\- Consistency



\---



\## FundamentalEngine



Role



Application-level Orchestrator.



Responsibilities



\- Execute the complete financial analysis pipeline.

\- Invoke independent analytical engines.

\- Aggregate their outputs.

\- Build the final analysis package.



FundamentalEngine contains no financial calculations.



Financial calculations remain inside the specialized engines.



\---



\# 7. Report Engine



ReportEngine is not an analytical engine.



Responsibilities



\- Collect outputs

\- Format outputs

\- Produce reports



Possible outputs



\- Console

\- Excel

\- PDF

\- API

\- AI Prompt



Only ReportEngine is allowed to combine outputs from multiple engines.



\# Dashboard Layer



Dashboard is a presentation layer.



Responsibilities



\- Format report data

\- Organize sections

\- Apply themes

\- Build layouts



Dashboard never performs:



\- Financial calculations

\- Scoring

\- Investment decisions

\- Ratio calculations



Dashboard receives only prepared data from ReportEngine.



\---



\# 8. Current Implementation Status



The architecture describes the intended stable structure.



Some layers are fully implemented.



Some are partially implemented.



Implementation progress is tracked only in:



PROJECT\_STATE.md



Architecture should never become a progress report.



\---



\# 9. Allowed Dependencies



Parser



↓



Normalizer



↓



Repository



↓



Loader



↓



Normalized Data Package



↓



Analytical Engines



↓



Report Engine



\---



\# 10. Forbidden Dependencies



Engine → Engine



Forbidden



Repository → Engine



Forbidden



Parser → Engine



Forbidden



Parser → Repository



Forbidden



Report Engine → Repository



Forbidden



\---



\# 11. Future Evolution



Possible future additions include:



\- Domain Models

\- Valuation Engine

\- Risk Engine

\- Strategy Engine

\- AI Analysis Layer

\- Portfolio Layer



Future additions must integrate into the existing architecture.



They must never redesign it.



\---



\# Stable Modules Rule



If a stable module already exists, it must be extended.



Creating another module with the same responsibility is forbidden.



Examples:



\- DashboardFormatter

\- DashboardLayout

\- DashboardSchema

\- RatioEngine

\- FundamentalEngine

\- FinancialStatementPipeline



Duplicate responsibilities are not allowed.



\# Module Reuse Rule



Before creating any new file:



1\. Search the existing project modules.

2\. Find the closest matching responsibility.

3\. Extend the existing module.

4\. Create a new module ONLY if no existing module matches the responsibility.

5\. Duplicating responsibilities is strictly forbidden.

6\. If there is any doubt, extending the existing module is mandatory.



\# Stable Module Protection



The following modules are protected.



They must never be replaced or duplicated.



They may only be extended.



Examples:



\- DashboardFormatter

\- DashboardLayout

\- DashboardSchema

\- DashboardTheme

\- DashboardEngine

\- ScoreCardBuilder



\- FinancialStatementPipeline

\- FinancialStatementPipelineAdapter

\- FundamentalAnalysisPipeline

\- FundamentalAnalysisEngine



\- RatioEngine

\- FundamentalReportEngine

\- FundamentalScoringEngine





\# 12. Architecture Stability Rule



CodalLab follows an Evolutionary Architecture.



The architecture grows.



It does not restart.



Every new feature must integrate into the current architecture.



Architectural modifications require explicit approval.



\---



End of Document

