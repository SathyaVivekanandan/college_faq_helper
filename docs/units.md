# College FAQ Helper — Units of Work

## 1. Purpose
Divide the College FAQ Helper project into four small, testable units. Complete and test each unit before starting the next one.

## 2. Four Units of Work

| Unit | Features | Requirement IDs | Day | Done When |
|---|---|---|---|---|
| U1 | Web page, input checks and health page | R1, R6 | 17 | R1 and R6 tests pass |
| U2 | Find the correct FAQ section | R2 | 18 | FAQ search tests pass |
| U3 | AI answer using the retrieved FAQ section, source heading and API key protection | R2, R5 | 19 | Answer shows the correct source; API key is not hardcoded or exposed in tracked files or GitHub |
| U4 | Unknown questions and AI failure handling | R3, R4 | 20 | R3 and R4 pass tests; unknown questions show the required message and FAQ text remains accessible when AI is unavailable |

## 3. Build Order and Dependencies

U1 → U2 → U3 → U4

- U1 provides the webpage and input handling.
- U2 finds the relevant FAQ section.
- U3 depends on U2 because AI needs the retrieved FAQ section.
- U4 handles unknown questions, AI failures and request limits.
- API keys must be stored securely using an environment variable and must never be committed to GitHub.

Complete and test each unit before moving to the next.

## 4. Bolt — Development Cycle

Each unit follows this cycle:

1. Plan — decide what to build.
2. Build — implement the feature.
3. Test — check whether it works.
4. Review — identify and fix problems.
5. Save — commit the changes to GitHub.

## 5. Completion Rules

- Every approved requirement must belong to at least one unit.
- Every unit must have a clear pass test.
- All four GitHub Issues must be created.
- Requirement IDs must match docs/requirements.md.
- The plan must be reviewed and approved before construction begins.

## 6. Selected Build Route

Python + Flask, VS Code, Markdown FAQ file, AI API and GitHub.

## 7. Approval

Teacher approval name: [Enter teacher name]

Approval date: [Enter date]
