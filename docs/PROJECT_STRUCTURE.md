\# CodalLab Project Structure



Version: 1.0



\---



\# Goal



This document defines the official project structure of CodalLab.



All future modules must follow this architecture.



\---



\# High Level Architecture



```

Presentation

&#x20;       │

&#x20;       ▼

Application

&#x20;       │

&#x20;       ▼

Domain

&#x20;       │

&#x20;       ▼

Infrastructure

```



Dependencies always point downward.



No lower layer may depend on an upper layer.



\---



\# Source Tree



```

src/



&#x20;   analyzer/



&#x20;   database/



&#x20;   models/



&#x20;   services/



&#x20;   reports/



&#x20;   financials/



&#x20;   valuation/



&#x20;   ranking/



&#x20;   history/



&#x20;   exporters/



&#x20;   dashboard/



&#x20;   api/



&#x20;   utils/



&#x20;   tests/



&#x20;   main.py

```



\---



\# Folder Responsibilities



\## models



Business entities only.



Examples



\- Company

\- Report

\- FinancialStatement

\- MonthlyReport

\- Ratio



Contains no business logic.



\---



\## database



Persistence layer.



Responsibilities



\- SQLite



\- Repository classes



\- Database connection



No analysis code.



\---



\## services



Application layer.



Coordinates workflows.



Examples



\- CompanyService



\- ReportService



\- FinancialStatementService



No calculations.



\---



\## analyzer



Business calculations.



Examples



\- MonthlyEngine



\- TrendEngine



\- RatioEngine



\- ScoringEngine



\- ValuationEngine



No database access.



\---



\## reports



Codal report models.



Examples



\- Monthly



\- Annual



\- Board



\- Disclosure



Responsible only for report parsing.



\---



\## financials



Financial statement domain.



Contains



\- Balance Sheet



\- Income Statement



\- Cash Flow



\- Notes



\---



\## valuation



Intrinsic valuation engines.



Examples



\- DCF



\- Relative Valuation



\- NAV



\---



\## ranking



Company ranking.



Responsible for



\- Scores



\- Ranking



\- Screening



\---



\## history



Historical storage.



Responsibilities



\- Archive



\- Historical analysis



\- Trend database



\---



\## exporters



Output layer.



Examples



\- Excel



\- PDF



\- JSON



\---



\## dashboard



Dashboard components.



No business logic.



\---



\## api



Future REST API.



No analysis code.



\---



\## utils



Shared utilities.



Examples



\- NumberParser



\- DateParser



\- Helpers



\---



\## tests



Project tests.



Every major module must have at least one test.



\---



\# Dependency Rules



Models



↓



Repositories



↓



Services



↓



Analyzers



↓



Exporters



Presentation must never call Database directly.



Analyzers must never access SQLite directly.



Repositories must never perform calculations.



\---



\# Development Rules



Every new feature should include



\- Model (if required)



\- Repository (if required)



\- Service



\- Test



Documentation update



\---



\# Long Term Vision



Company



↓



Reports



↓



Financial Statements



↓



Analysis



↓



Valuation



↓



Ranking



↓



Dashboard



↓



API



This is the permanent development direction of CodalLab.



\---



End of Document

