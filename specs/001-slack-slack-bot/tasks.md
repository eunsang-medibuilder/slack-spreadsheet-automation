# Tasks: Slack 댓글을 Google Spreadsheet에 자동 입력

**Input**: Design documents from `/specs/001-slack-slack-bot/`
**Prerequisites**: plan.md (required), research.md, data-model.md, quickstart.md

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → If not found: ERROR "No implementation plan found"
   → Extract: tech stack, libraries, structure
2. Load optional design documents:
   → data-model.md: Extract entities → model tasks
   → contracts/: Each file → contract test task
   → research.md: Extract decisions → setup tasks
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: contract tests, integration tests
   → Core: models, services, CLI commands
   → Integration: DB, middleware, logging
   → Polish: unit tests, performance, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness:
   → All contracts have tests?
   → All entities have models?
   → All endpoints implemented?
9. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 3.1: Setup
- [x] T001 Create project structure (`src/`, `tests/`)
- [x] T002 Research and select programming language and core dependencies (from research.md)
- [x] T003 Initialize project with selected language/dependencies (e.g., `pip install` for Python)
- [x] T004 [P] Configure linting and formatting tools (e.g., `flake8`, `black` for Python)
- [x] T005 Implement environment variable loading for credentials and sheet name (e.g., `dotenv` library)

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**
- [x] T006 [P] Integration test for successful comment processing (Scenario 1) in `tests/integration/test_successful_processing.py`
- [x] T007 [P] Integration test for Google Spreadsheet access failure (Scenario 2) in `tests/integration/test_spreadsheet_failure.py`

## Phase 3.3: Core Implementation (ONLY after tests are failing)
- [x] T008 Create `SlackComment` data model in `src/models/slack_comment.py` (from data-model.md)
- [x] T009 Create `SpreadsheetRow` data model in `src/models/spreadsheet_row.py` (from data-model.md)
- [x] T010 Implement Slack API interaction service (`src/services/slack_service.py`) to detect comments and extract information (FR-001, FR-002)
- [x] T011 Implement Google Sheets API interaction service (`src/services/google_sheets_service.py`) to find empty row and write data (FR-003, FR-004)
- [x] T012 Implement main application logic (`src/main.py`) to orchestrate Slack and Google Sheets services (FR-002.5)

## Phase 3.4: Integration
- [x] T013 Integrate Slack service with actual Slack API using environment variables
- [x] T014 Integrate Google Sheets service with actual Google Sheets API using environment variables
- [x] T015 Implement error handling and logging for Google Spreadsheet access failure (FR-005)
- [x] T016 Implement logic to handle empty/deleted comments (Edge Case)

## Phase 3.5: Polish
- [x] T017 [P] Unit tests for data extraction logic (FR-002.1, FR-002.2, FR-002.3, FR-002.4) in `tests/unit/test_data_extraction.py`
- [x] T018 Conduct performance testing and optimize if necessary (from research.md)
- [x] T019 Update `quickstart.md` with final setup and running instructions
- [x] T020 Update `README.md` with project overview and usage

## Dependencies
- T001-T005 before T006-T007
- T006-T007 before T008-T012
- T008-T009 before T010-T012
- T010-T012 before T013-T016
- T013-T016 before T017-T020

## Parallel Example
```
# Launch T004-T005 together:
Task: "Configure linting and formatting tools"
Task: "Implement environment variable loading for credentials and sheet name"

# Launch T006-T007 together:
Task: "Integration test for successful comment processing"
Task: "Integration test for Google Spreadsheet access failure"

# Launch T008-T009 together:
Task: "Create SlackComment data model"
Task: "Create SpreadsheetRow data model"

# Launch T017-T020 together:
Task: "Unit tests for data extraction logic"
Task: "Conduct performance testing and optimize if necessary"
Task: "Update quickstart.md with final setup and running instructions"
Task: "Update README.md with project overview and usage"
```

## Notes
- [P] tasks = different files, no dependencies
- Verify tests fail before implementing
- Commit after each task
- Avoid: vague tasks, same file conflicts

## Task Generation Rules
*Applied during main() execution*

1. **From Contracts**: N/A
   
2. **From Data Model**:
   - Each entity → model creation task [P] (T008, T009)
   
3. **From User Stories**:
   - Each story → integration test [P] (T006, T007)
   - Quickstart scenarios → validation tasks (T019)

4. **Ordering**:
   - Setup → Tests → Models → Services → Endpoints → Polish
   - Dependencies block parallel execution

## Validation Checklist
*GATE: Checked by main() before returning*

- [ ] All contracts have corresponding tests (N/A)
- [ ] All entities have model tasks (T008, T009)
- [ ] All tests come before implementation (T006, T007 before T008-T012)
- [ ] Parallel tasks truly independent (Checked)
- [ ] Each task specifies exact file path (Checked)
- [ ] No task modifies same file as another [P] task (Checked)
