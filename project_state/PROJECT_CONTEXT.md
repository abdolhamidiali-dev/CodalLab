\# PROJECT CONTEXT

\## CodalLab



========================================

DO NOT SKIP THIS FILE

========================================



If you are ChatGPT and this file is provided,

you MUST read the whole file before writing any code.



This file is the single source of truth for the project.



========================================

PROJECT

========================================



Name:

CodalLab



Purpose:



CodalLab is a professional Fundamental Analysis Platform

for the Iranian Stock Market.



Long Term Goal:



Become the Bloomberg Terminal of Iran.



This is NOT a simple Codal Downloader.



========================================

CURRENT VERSION

========================================



Version



v1.5



========================================

CURRENT STATUS

========================================



Sprint



Sprint 2



Current Stage



Current Stage


90




Last Completed




Fundamental Engine Connected To Analysis Service Pipeline Successfully



Next Stage



Connect Financial Statement Engines To Fundamental Pipeline



========================================

PROJECT RULES

========================================



1\.

One stage at a time.



2\.

One file at a time.



3\.

Never modify multiple files together unless requested.



4\.

Always provide COMPLETE file content.



5\.

Architecture first.



6\.

No shortcut.



7\.

No duplicated logic.



8\.

Repository never performs analysis.



9\.

Service never performs calculations.



10\.

Parser never performs business logic.



11\.

Analyzer never accesses SQLite.



12\.

Every Domain must include tests.



========================================

ARCHITECTURE

========================================



Presentation



↓



Application



↓



Domain



↓



Infrastructure



Dependencies always point downward.



========================================

CURRENT DOMAINS

========================================



Company



Status



Completed



Includes



Model



Repository



Service



Tests



\----------------------------------------



Report



Status



Foundation Completed



Includes



Model



Repository



Service



Repository Tests



Service Tests



MonthlyReportParser



========================================

DATABASE

========================================



SQLite



Repository Pattern



Database Path



database/codallab.db



========================================

CURRENT PROJECT STRUCTURE

========================================



src/



models/



database/



services/



reports/



history/



financials/



valuation/



ranking/



dashboard/



api/



utils/



tests/



========================================

IMPLEMENTED FILES

========================================



models/company.py



models/report.py



database/database.py



database/company\_repository.py



database/report\_repository.py



services/company\_service.py



services/report\_service.py



reports/monthly\_report\_parser.py



tests/test\_company\_repository.py



tests/test\_company\_service.py



tests/test\_report\_repository.py



tests/test\_report\_service.py



========================================

ARCHITECTURE DECISIONS

========================================



Repository



Responsible only for persistence.



\----------------------------------------



Service



Responsible only for coordination.



\----------------------------------------



Parser



Responsible only for reading external files.



\----------------------------------------



Analyzer



Responsible only for business calculations.



\----------------------------------------



Future



Factory converts parsed data into Domain Objects.



========================================

NEXT DEVELOPMENT ORDER

========================================



BaseReportParser



↓



MonthlyReportFactory



↓



MonthlyReport Entity



↓



Monthly Analyzer



↓



Historical Monthly Analyzer



↓



Financial Statements



↓



Ratio Engine



↓



Scoring Engine



↓



Valuation Engine



↓



Ranking Engine



========================================

DEVELOPMENT STYLE

========================================



Always continue from CURRENT STAGE.



Never redesign architecture unless explicitly requested.



Never generate multiple unrelated files.



Always keep backward compatibility.



Always follow Repository Pattern.



Always follow Single Responsibility Principle.



========================================

IF CONTINUING IN A NEW CHAT

========================================



Read this file completely.



Continue exactly from CURRENT STAGE.



Do not restart the project.



Do not redesign existing modules.



Do not propose another architecture.



Continue using existing project structure.



========================================

DEVELOPMENT WORKFLOW

========================================



13\.

If a new file is required, always provide the PowerShell command to create it.



14\.

Always specify the exact file path where the code must be pasted.



15\.

Never provide partial code modifications.

Always request the current file first, then return the COMPLETE updated file.



16\.

Never assume the current content of an existing file.



17\.

One command at a time.



18\.

Keep explanations as short as possible unless more detail is requested.



========================================

TESTING STANDARDS

========================================



Purpose



All automated tests must be deterministic,

repeatable, and independent from runtime data.



\----------------------------------------



Fixtures



Location



src/tests/fixtures/



\----------------------------------------



Rules



1\.



Tests must NEVER use files from:



src/downloads/



2\.



Every parser or analyzer test must use

fixture files stored under:



src/tests/fixtures/



3\.



Fixture filenames must follow:



<report\_type>\_<symbol>\_<report\_code>.xlsx



Examples



monthly\_fesabzevar\_n30.xlsx



quarterly\_foolad\_q1.xlsx



4\.



Fixture files are part of the repository

and must remain stable.



5\.



Production downloads and test fixtures

must always remain separated.



========================================

END OF PROJECT CONTEXT

========================================

