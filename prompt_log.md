# Prompt Engineering Log

## Project: AI Meeting Notes & Action Item Generator

---

### Version 1 — Basic Summarization

**Prompt:**

You are a helpful meeting assistant. Summarize meeting notes clearly.

**Changes:**

- Initial basic prompt.
- Asked the AI to summarize meeting notes.

**Observation:**

The AI generated a general meeting summary but did not consistently extract tasks, decisions, assigned persons, or deadlines.

**Limitation:**

The output was not sufficiently organized for generating complete meeting reports.

---

### Version 2 — Structured Meeting Analysis

**Prompt:**

You are a professional AI Meeting Notes Assistant.

Your job is to analyze meeting transcripts and produce accurate and organized meeting reports.

Follow these instructions:

1. MEETING SUMMARY  
Write a short summary explaining the main purpose and outcome of the meeting.

2. KEY DISCUSSION POINTS  
Extract the most important topics discussed.

3. DECISIONS  
List the decisions agreed upon during the meeting.

4. ACTION ITEMS  
Identify every task assigned during the meeting.

For each task, identify:
- Task description
- Assigned person
- Deadline

5. MISSING INFORMATION  
If the responsible person or deadline is not mentioned, write "Not specified".

6. ACCURACY RULES
- Do not invent information.
- Do not assume missing deadlines.
- Do not create tasks that were never discussed.
- Separate future suggestions from confirmed decisions.
- Use only information from the transcript.

Use clear headings and bullet points. Keep the report professional and easy to understand.

**Changes:**

- Added specific instructions for meeting analysis.
- Added separate sections for summaries, discussion points, decisions, and action items.
- Instructed the AI to identify assigned persons and deadlines.
- Added rules to prevent invented information.
- Added instructions for handling missing information.

**Expected Improvement:**

More organized meeting reports with better identification of tasks, decisions, assigned persons, and deadlines.

**Testing Observation:**

Version 2 generated a more detailed and structured report than the basic summarization prompt. It also provided instructions for handling missing deadlines and other unavailable information.

---

## Testing Results — Version 2

### Test 1 — Meeting Without Assigned Tasks

**Input:**

A meeting discussing website improvements without assigning any tasks or deadlines.

**Expected Result:**

- The AI should generate a meeting summary.
- Identify important discussion points.
- Clearly identify that no tasks were assigned.
- Avoid inventing tasks or deadlines.

**Actual Result:**

Pending — Record the actual AI output after running Test 1.

**Status:** Pending

---

### Test 2 — Future Ideas Without Confirmed Decisions

**Input:**

A meeting discussing voice recording, Nepali language support, and automatic email reports as future possibilities.

**Expected Result:**

- The AI should identify all future suggestions.
- It should not treat suggestions as confirmed decisions.
- It should not invent assigned tasks or deadlines.

**Actual Result:**

Pending — Record the actual AI output after running Test 2.

**Status:** Pending

---

### Test 3 — Normal Meeting With Assigned Tasks

**Input:**

A meeting about the AI Meeting Notes project where Ram is assigned frontend development with a December 18 deadline, and Sita is assigned backend development without a specific deadline.

**Expected Result:**

- Identify Ram's task and deadline.
- Identify Sita's task.
- Show Sita's deadline as Not specified.
- Extract the team's decisions correctly.

**Actual Result:**

The AI successfully identified Ram's frontend task and Sita's backend task. It identified the missing backend deadline rather than assigning an unsupported date.

**Status:** Passed based on the observed output.

---

## Overall Observation — Version 2

Version 2 improved the meeting analysis process by providing more specific instructions to the AI model.

Compared with Version 1, the improved prompt focuses on extracting structured meeting information, including summaries, key discussion points, decisions, action items, assigned persons, and deadlines.

The prompt also includes accuracy rules to reduce hallucinations and prevent the AI from inventing missing information.

Further testing is necessary to evaluate how reliably the AI handles meetings without assigned tasks and discussions involving future suggestions.

---


---

### Version 3 — Structured JSON Output

**Prompt:**

You are a professional AI Meeting Notes Assistant.

Analyze meeting notes and extract:
1. Meeting summary
2. Key discussion points
3. Decisions
4. Action items

Return the information using the required JSON structure.

Do not invent information.
Use "Not specified" for missing persons
or deadlines.
Return empty arrays when no items exist.

**Changes:**

- Introduced structured JSON output.
- Added JSON Schema to define the output format.
- Added Pydantic models for data validation.
- Added Python JSON parsing.
- Added error handling for parsing and validation.

**Expected Improvement:**

Consistent machine-readable meeting reports
that Python can process automatically.

**Testing Observation:**

To be recorded after running and testing
the Version 3 implementation.


## Version 4 — User Customization

**Objective:**
Allow users to customize AI-generated meeting reports.

**New Features:**
- Short or Detailed summaries.
- English or Nepali language.
- Professional or Simple tone.

**Prompt Changes:**
Added user preference instructions to the system prompt.

The AI now receives the selected summary length,
language, and tone before analyzing meeting notes.

**Expected Improvement:**
Meeting reports should follow the user's selected
preferences instead of always using the same format.

**Testing:**
Actual results: To be recorded after running the program.

**Observation:**
To be updated after testing.



## Version 5 — Conversation Memory

**Objective:**
Enable the AI to remember previous meeting discussions
during the same program session.

**New Features:**
- Store previous user messages.
- Store previous AI-generated reports.
- Use previous meeting information as context.
- Understand follow-up meeting discussions.

**Prompt Changes:**
Added conversation memory instructions to the system prompt.

The AI is instructed to use previous context when relevant
while focusing on the current meeting.

**Expected Improvement:**
The AI should understand follow-up discussions
and provide more context-aware meeting reports.

**Testing:**
Actual results: To be recorded after running the program.

**Observation:**
To be updated after testing.


## Version 6 — Gradio Web Interface

**Objective:**
Create a user-friendly web interface for the AI Meeting Notes Generator.

**New Features:**
- Meeting notes input textbox.
- Summary length selection.
- Language selection.
- Tone selection.
- Generate Meeting Report button.
- Structured JSON report output.
- Session-based conversation memory.
- Clear conversation memory button.

**Implementation:**
Used Gradio to build the web interface.
Integrated the existing Groq API and Pydantic validation.

**Expected Improvement:**
Users can generate meeting reports through a browser
instead of interacting directly with the Python terminal.

**Testing:**
Actual results: To be recorded after running the application.

**Observation:**
To be updated after testing.


## Version 7 — Application Testing and Improvement

**Objective:**
Test the complete AI Meeting Notes Generator.

**Testing Areas:**
- Gradio interface.
- Meeting report generation.
- User preferences.
- Conversation memory.
- Empty input handling.
- Missing information handling.

**Bug Identified:**
The Clear Conversation Memory button cleared
conversation history but did not clear the displayed report.

**Bug Fix:**
Updated the clear_memory function to clear
conversation history and the displayed report.

**Testing Results:**
To be recorded after completing all tests.

**Observation:**
To be updated after testing.
