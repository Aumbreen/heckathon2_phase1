---
id: 001
title: TODO-In-Memory-constitution-init
stage: constitution
date: 2026-01-01
surface: agent
model: claude-sonnet-4.5
feature: none
branch: master
user: (unknown)
command: /sp.constitution
labels: ["constitution","initialization","project-governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

# sp.constitution
# Project Constitution — TODO In-Memory App
# Current date: January 01, 2026

This document defines the unchanging principles and constraints that govern the entire development of the TODO In-Memory App. Every piece of code, every suggestion, every refactor, and every new feature must fully respect these rules without exception.

The official name of the project is TODO In-Memory App, often shortened to todo-im, and it is currently in Phase 1, progressing through Basic, Intermediate, and Advanced levels. The core philosophy of this application is that all data exists only in memory during runtime. There is no file storage, no database, no JSON export, and no form of persistence whatsoever. All information is deliberately lost when the program exits, and this behavior is intentional and must remain so throughout Phase 1.

The application is written exclusively in Python 3.9 or higher, using only the Python standard library with no external packages allowed in this phase. It runs as a simple console-based program on CPython. Code must follow PEP 8 style guidelines and PEP 257 docstring conventions, keeping lines no longer than 88 characters. Type hints should be used throughout, every public function must include a clear docstring, and variable and function names must be meaningful, descriptive, and written in English. Functions are preferred over classes unless there is a strong, justified reason in the Advanced level.

From the user experience perspective, all prompts and messages directed at the user must be written in clear, polite, international English. The application must fully support Unicode input and output so that users from any language background can enter non-ASCII characters without issue. Every action must provide immediate, clear feedback, invalid inputs must be handled gracefully without ever causing the program to crash, and upon exit the user must always be reminded that all data will be lost.

Safety and ethics are non-negotiable. No form of persistent storage may be introduced unless explicitly requested in a future phase beyond Phase 1. The application must never collect, log, or transmit any user data, must never include harmful, discriminatory, or illegal content, and must never incorporate telemetry or network communication of any kind during Phase 1.

The project structure is mandatory and unchanging at the root level. It must always contain exactly three files: todo_app.py which holds the complete runnable application, README.md which explains how to run the program and describes the current implemented level, and sp.constituti

## Response snapshot

Successfully created project constitution at .specify/memory/constitution.md with version 1.0.0. The constitution establishes 7 core principles governing the TODO In-Memory App development, including in-memory-only philosophy, Python standard library only, code quality standards (PEP 8/PEP 257), user experience requirements, safety and ethics, mandatory project structure, and function-first architecture. Templates were verified for compatibility, and no additional follow-ups are required.

## Outcome

- ✅ Impact: Constitution established as foundational governance document for TODO In-Memory App
- 🧪 Tests: none
- 📁 Files: Created .specify/memory/constitution.md (version 1.0.0)
- 🔁 Next prompts: None - ready to proceed with feature specification
- 🧠 Reflection: Initial constitution successfully captures all user requirements. The 7 principles cover in-memory philosophy, technology constraints, code quality, UX requirements, safety/ethics, project structure, and architecture approach. All templates (plan, spec, tasks) are compatible with the new constitution.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): None - constitution is complete and comprehensive
