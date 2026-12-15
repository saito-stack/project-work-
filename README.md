
# AI Meeting Notes & Action Item Generator

An AI-powered application that converts meeting notes into
organized meeting reports using the Groq API and Python.

## 1. Project Overview

The AI Meeting Notes & Action Item Generator helps users
convert unstructured meeting notes into structured reports.

Users can enter meeting notes and generate:

- Meeting summaries
- Important key points
- Meeting decisions
- Assigned action items
- Deadlines and responsible persons

The application uses a Large Language Model (LLM) to
understand meeting discussions and extract useful information.

## 2. Problem Statement

Meeting notes are often unorganized and difficult to review.
Important decisions, assigned tasks, and deadlines can be missed.

Manually organizing meeting notes also takes time.

This project uses AI to automate meeting summarization
and action item extraction.

## 3. Main Features

- AI-powered meeting summarization
- Important point extraction
- Decision identification
- Action item extraction
- Structured JSON responses
- JSON parsing and Pydantic validation
- Short and Detailed summary options
- English and Nepali language options
- Professional and Simple tone options
- Session-based conversation memory
- Gradio web interface

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | AI-powered text processing |
| GPT-OSS 120B | Language model |
| Gradio | Web interface |
| Pydantic | Data validation |
| JSON | Structured AI responses |
| python-dotenv | Environment variable management |

## 5. Project Structure

```text
AI-Meeting-Notes-Generator/
│
├── app.py
├── test_groq.py
├── day4_prompt_test.py
├── day5_json_test.py
├── day6_testing.py
├── day7_options.py
├── day8_memory.py
│
├── day10_testing.md
├── testing_results.md
├── prompt_log.md
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd AI-Meeting-Notes-Generator
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the API key

Create a `.env` file in the project root.

Add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Never upload your `.env` file to GitHub.

### Step 7: Run the application

```bash
python app.py
```

Open the local Gradio URL shown in the terminal.

Usually:

http://127.0.0.1:7860

## 7. How to Use

1. Open the application in your browser.
2. Enter your meeting notes.
3. Select summary length.
4. Select your preferred language.
5. Select the report tone.
6. Click Generate Meeting Report.
7. Review the generated report.
8. Enter another meeting to use previous context.
9. Clear conversation memory when needed.

## 8. Structured Output

The application generates reports with the following structure:

```json
{
  "meeting_summary": "Meeting summary here",
  "key_points": [
    "Important point"
  ],
  "decisions": [
    "Decision made"
  ],
  "action_items": [
    {
      "task": "Complete frontend",
      "assigned_to": "Ram",
      "deadline": "December 18"
    }
  ]
}
```

The generated JSON is parsed and validated using Pydantic.

## 9. Testing

The project includes testing for:

- Normal meeting notes
- Missing deadlines
- Missing assigned persons
- Meetings without action items
- Empty input
- Unrelated input
- Multiple action items
- Conversation memory
- Different user preferences
- Application functionality

See `testing_results.md` and `day10_testing.md`
for actual testing results.

## 10. Prompt Engineering

Prompt improvements are documented in `prompt_log.md`.

The project includes multiple prompt versions covering:

- Basic summarization
- Structured meeting analysis
- JSON output
- User customization
- Conversation memory
- Web application integration
- Application testing and improvements

## 11. Limitations

- AI-generated results may contain mistakes.
- Meeting notes must contain enough information for accurate extraction.
- Conversation memory is temporary and lasts only during the browser session.
- An internet connection is required for Groq API access.
- API availability and usage limits depend on the provider.
- Nepali language output may require manual review.
- The application does not independently verify whether reported tasks are completed.

## 12. Future Improvements

- Upload meeting audio files.
- Speech-to-text transcription.
- Download reports as PDF.
- Save previous meeting reports permanently.
- User authentication.
- Persistent project-level conversation memory.
- Deploy the application online.

## 13. Learning Outcomes

Through this project, I learned about:

- Python application development
- Working with LLM APIs
- Prompt engineering and iteration
- Structured JSON generation
- Parsing and validating AI responses
- Pydantic data models
- Conversation memory
- Gradio application development
- Software testing and documentation

## 14. Author

Developed as an individual AI/ML internship project.

## 15. License

This project is developed for educational and internship purposes.
