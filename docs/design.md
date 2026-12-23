# College FAQ Helper — Design

## 1. Purpose

This document describes the application architecture, file responsibilities, web routes and failure handling for the College FAQ Helper.

## 2. Application Flow

Browser → Flask Server → FAQ Search → AI Model → Reply + Source

1. The student enters a question in the browser.
2. The Flask server checks whether the question is valid.
3. The FAQ search finds the most relevant section from the approved FAQ file.
4. If no suitable section is found, the application displays: "I do not know. Please contact the office." The AI model is not called.
5. If a section is found, the AI model prepares an answer using only the retrieved FAQ section.
6. The application displays the answer and the related FAQ heading.
7. If the AI service fails, the application displays the original matching FAQ text.

## 3. Architecture Components

| Component | Responsibility |
|---|---|
| app.py | Handles Flask web routes, the webpage, API requests and health checks |
| service.py | Coordinates question processing and decides the response |
| faq.py | Reads approved FAQ content and finds the relevant section |
| ai.py | Calls the AI model using the retrieved FAQ section |
| limiter.py | Controls AI request limits if included in the approved implementation |
| data/faq.md | Stores approved college FAQ content |
| templates/index.html | Displays the webpage and question form |
| static/style.css | Controls webpage styling and layout |
| tests/ | Contains automated tests |

## 4. Web Routes

| Route | Method | Purpose |
|---|---|---|
| / | GET, POST | Displays the webpage and handles the page form |
| /api/ask | POST | Accepts a question and returns a JSON response |
| /health | GET | Returns application health status |

The /api/ask response may contain fields such as ok, answer, source and mode.

## 5. Failure Handling

### A. No suitable FAQ section

- Do not call the AI model.
- Display: "I do not know. Please contact the office."

### B. AI service unavailable

- Keep the retrieved FAQ text accessible.
- Display the original matching FAQ text.

### C. Invalid question

- Reject empty questions.
- Reject questions longer than 300 characters.
- Display an appropriate error message.

## 6. Design Decisions

| Decision | Reason |
|---|---|
| Python + Flask | Provides a simple web application framework |
| Word matching | Keeps FAQ retrieval simple and understandable |
| Markdown FAQ file | Stores approved FAQ content without requiring a database |
| Environment variable for API key | Keeps the API key out of source code |
| No database | The current project only needs to retrieve approved FAQ text |
| Separate files | Gives each component one clear responsibility |

## 7. Selected Build Route

Python + Flask, VS Code, Markdown FAQ file, AI API and GitHub.

The application will be built one approved unit at a time. Each unit must be tested before moving to the next.

## 8. Review and Approval

Reviewed by: Pending

Approved by: Pending

Approval date: Pending