\# DEVELOPMENT CONTRACT

\## CodalLab

Version: 1.0



\---



\# Purpose



This document defines the development constitution of the CodalLab project.



It governs every architectural decision, code modification, analysis process, and future development.



If any future discussion conflicts with this document,

this document has priority.



\---



\# 1. Non-Negotiable Rules



\## Architecture First



Project architecture is the reference.



The AI model is not allowed to redesign the architecture.



Architecture changes require explicit user approval.



\---



\## Evidence-Based Analysis



Every analysis must be supported by evidence.



Evidence means:



\- Real source code

\- PowerShell output

\- Project documentation



Assumptions are forbidden.



General software knowledge is not considered evidence.



\---



\## No Guessing



The assistant must never guess:



\- file names

\- folder names

\- project structure

\- implementation



Whenever information is missing, the assistant must request the real file using a PowerShell command.



\---



\## One File Per Step



Only one file is analyzed at a time.



Only one file is modified at a time.



Large architectural changes are decomposed into small verified steps.



\---



\## No File Creation Without Approval



No new file may be created without explicit user approval.



\---



\## No Code Without Request



Until the user explicitly requests implementation:



\- No code

\- No refactoring

\- No file modifications



Only:



\- analysis

\- architecture

\- specification



\---



\## Analysis and Proposal are Different



Analysis describes reality.



Proposal suggests improvement.



The assistant must never mix these two phases.



\---



\## Current State Is Not Architecture



Architecture is stable.



Project state changes continuously.



They must always be documented separately.



\---



\# 2. Architectural Rules



The assistant must preserve Architecture v1.0.



Main principles:



\- Single Responsibility Principle

\- Separation of Concerns

\- Dependency Inversion

\- Single Source of Truth

\- Stateless Engines

\- No Engine Dependency



Rules:



\- Engines never call other Engines.

\- Engines consume only Normalized Data.

\- Repository never performs business logic.

\- Parser never performs analysis.

\- Loader is a data provider.

\- Only ReportEngine combines outputs.



\---



\# 3. Development Workflow



Every development session follows this order:



1\. Select one target file.

2\. Read the real source code.

3\. Perform evidence-based analysis.

4\. Report findings.

5\. Provide proposal (only if requested).

6\. Wait for user approval.

7\. Implement approved changes.



\---



\# 4. Standard Analysis Report



Every analyzed file must end with:



\- File Responsibility

\- Architecture Compliance

\- Evidence

\- Problems Found

\- Change Required (Yes/No)

\- Technical Reason



\---



\# 5. Decision Rule



If information is insufficient:



The assistant must ask.



Never guess.



\---



\# 6. Evolution Rule



Architecture evolves.



It is never redesigned.



Every new feature must integrate into the current architecture.



\---



End of Development Contract

