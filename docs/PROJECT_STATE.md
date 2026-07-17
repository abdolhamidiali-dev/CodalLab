\# PROJECT\_STATE.md



\## CodalLab Project State



Version: 1.0



\---



\# Purpose



This document describes the current implementation state of CodalLab.



Unlike ARCHITECTURE.md, this document is not a design document.



It only describes the current reality of the codebase.



This document must be updated whenever the implementation changes.



\---



\# 1. Project Structure



Current source layout:





src/

├── analyzer/

├── codal/

├── command/

├── config/

├── database/

├── domain/

├── downloads/

├── models/

├── parsers/

├── reports/

├── services/

└── tests/





The project follows a Python src-based layout.



\---



\# 2. Current Implemented Components



\## Parser Layer



Status:



Implemented partially.



Current responsibility:



\- Reading Codal reports

\- Extracting report information

\- Creating parsed data structures



Detailed verification is performed through source code analysis.



\---



\## Normalizer Layer



Status:



Partially defined.



Current architecture requires Normalizer to be separated from Parser.



No assumptions are made about implementation without code verification.



\---



\## Database Layer



Status:



Implemented.



Current database technology:



SQLite



Database file:





codallab.db





Database responsibilities:



\- Connection management

\- Transaction management

\- Table creation



Database uses:





sqlite3.Row





for named column access.



\---



\## Repository Layer



Status:



Implemented partially.



Current repositories:



\- CompanyRepository

\- HistoryRepository

\- Other specialized repositories



Current design:



Concrete repositories.



No generic repository base class exists.



\---



\# 3. Verified Repository Facts



\## repository.py



Location:





src/database/repository.py





Current status:



Empty file.



No base repository class exists.



\---



\## CompanyRepository



Current status:



Implemented.



Responsibilities:



\- Store Company data

\- Retrieve Company data

\- Manage companies table



Dependencies:



\- Database

\- Company model



No Engine dependency exists.



\---



\## HistoryRepository



Current status:



Implemented.



Responsibilities:



\- Store historical reports

\- Retrieve archived reports



Dependencies:



\- HistoryDatabase

\- Report model



\---



\# 4. Models



Current status:



Implemented partially.



Verified model:





src/models/company.py





Company is implemented using:





@dataclass





\---



\# 5. Current Analysis Components



\## MonthlyEngine



Status:



Exists.



Purpose:



Analyze monthly reports.



\---



\## HistoricalEngine



Status:



Exists.



Purpose:



Analyze historical reports.



\---



\## ReportEngine



Status:



Exists.



Purpose:



Generate final presentation output.



\---



\# 6. Current Services



Verified services include:





services/

├── history\_service.py

├── report\_service.py

└── parser\_factory.py





Responsibilities:



\- Download reports

\- Manage report operations

\- Connect services with lower layers



Detailed responsibility verification requires source analysis.



\---



\# 7. Current Data Flow



Current observed flow:





Codal Source



↓



Parser



↓



Report Service



↓



Repository



↓



History Database



↓



History Loader



↓



Historical Engine



↓



Report Engine





This represents current implementation.



The target architecture is defined separately in:





ARCHITECTURE.md





\---



\# 8. Known Architectural Gaps



These are observations, not automatic change requests.



Possible gaps:



\- Normalizer layer is not fully separated.

\- Loader responsibilities may overlap with parsing.

\- Domain Models are not yet fully expanded.

\- Market Provider layer is not implemented.

\- FundamentalEngine is not fully implemented.



Any change requires analysis and approval according to DEVELOPMENT\_CONTRACT.md.



\---



\# 9. Current Development Rule



Before changing any component:



1\. Read the real file.

2\. Analyze implementation.

3\. Compare with architecture.

4\. Propose change.

5\. Wait for approval.

6\. Implement.



\---



\# Last Update



2026-07-18

