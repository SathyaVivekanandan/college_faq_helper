# Project Requirements and User Stories

## 1. Requirements and Pass Tests

### R1: Accept a Valid Question
**Requirement:** The app must reject empty questions and questions longer than 300 characters.

**Pass test:** Submit an empty question and a 301-character question. Both must display an error message.

### R2: Answer from Approved FAQ
**Requirement:** The app must display the correct answer and related FAQ heading for a covered question.

**Pass test:** Ask "When does the library open?" The correct library timing answer and "Library timings" heading must appear.

### R3: Handle Unknown Questions
**Requirement:** The app must not invent answers when the FAQ does not cover the question.

**Pass test:** Ask "Who won the cricket match?" The app must display: "I do not know. Please contact the office."

### R4: Work When AI Is Unavailable
**Requirement:** The FAQ text must remain accessible when the AI service is unavailable.

**Pass test:** Disable the AI service or remove the API key in a safe test environment. Confirm that the FAQ text still appears.

### R5: Protect the API Key
**Requirement:** The API key must not be hardcoded in the source code or uploaded to GitHub.

**Pass test:** Check tracked files and the GitHub repository. Confirm that no real API key is exposed.

### R6: Provide a Health Check
**Requirement:** The app must provide a `/health` endpoint that returns status `ok` when running.

**Pass test:** Open `/health` or send a request to it. Confirm that the response contains status `ok`.

## 2. User Stories

1. As a student, I want quick answers so that I do not need to visit the college office for common information.
2. As office staff, I want answers to come only from approved FAQs so that college information remains correct.
3. As a student, I want to see the related FAQ heading so that I can check the source of an answer.

## 3. Review and Approval

**Reviewed by:** Pending  
**Approved by:** Pending  
**Date:** Pending
