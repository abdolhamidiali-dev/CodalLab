\# CodalLab Domain Model



Version: 1.0



\---



\# Purpose



This document defines the core business entities of CodalLab

and the relationships between them.



All future development must follow this model.



\---



\# Core Entity



Company



The Company entity is the center of the entire system.



Every analysis, report and valuation belongs to one company.



\---



\# Domain Diagram



Company



├── Reports



├── Monthly Reports



├── Financial Statements



│   ├── Balance Sheet



│   ├── Income Statement



│   └── Cash Flow Statement



├── Fundamental Ratios



├── Valuation



├── Ranking



├── Industry



└── Shareholders



\---



\# Entity Description



\## Company



Represents a listed company.



Responsible for:



\- Identity

\- Market

\- Industry

\- Fiscal Year

\- General Information



\---



\## Report



Represents every Codal report.



Examples:



\- Monthly Report

\- Annual Report

\- Board Report

\- Capital Increase

\- Important Information



Each report belongs to one company.



\---



\## Monthly Report



Specialized monthly production and sales report.



Responsible for:



\- Production



\- Sales



\- Revenue



\- Inventory



\- Product Analysis



\---



\## Financial Statement



Represents official financial statements.



Contains:



\- Balance Sheet



\- Income Statement



\- Cash Flow Statement



\---



\## Fundamental Ratio



Calculated from financial statements.



Examples:



\- EPS



\- DPS



\- ROE



\- ROA



\- Margin



\- Debt Ratio



\- Current Ratio



\---



\## Valuation



Responsible for intrinsic valuation.



Methods include:



\- DCF



\- P/E



\- P/S



\- NAV



\- Replacement Value



\---



\## Ranking



Ranks companies using multiple factors.



Examples:



\- Fundamental Score



\- Growth Score



\- Profitability Score



\- Risk Score



\---



\## Industry



Represents the industry of companies.



Examples:



\- Steel



\- Petrochemical



\- Banking



\- Cement



\- Mining



Industry level analysis will be added later.



\---



\## Shareholder



Represents ownership information.



Examples:



\- Major Shareholders



\- Ownership Changes



\- Institutional Ownership



\---



\# Relationship Rules



One Company



↓



Many Reports



↓



Many Financial Statements



↓



Many Ratios



↓



One Valuation



↓



One Final Score



\---



\# Architecture Rule



No Engine may bypass the Company entity.



Every future module must start from Company.



\---



End of Document

