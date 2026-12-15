
import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, ValidationError

load_dotenv()

# 1. Define the expected output structure

class ActionItem(BaseModel):
    task: str
    assigned_to: str
    deadline: str


class MeetingReport(BaseModel):
    meeting_summary: str
    key_points: list[str]
    decisions: list[str]
    action_items: list[ActionItem]


# 2. Initialize Groq

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)


# 3. System prompt

system_prompt = """
You are a professional AI Meeting Notes Assistant.

Analyze the meeting transcript and extract:

1. Meeting summary
2. Key discussion points
3. Decisions
4. Action items

For each action item identify:
- Task
- Assigned person
- Deadline

Rules:
- Do not invent information.
- Use "Not specified" for missing persons.
- Use "Not specified" for missing deadlines.
- Do not treat suggestions as confirmed decisions.
- Return empty arrays when no decisions or tasks exist.
- Only use information supported by the transcript.
- If the input is unrelated to a meeting, explain
  that in the meeting summary and return empty
  arrays for key points, decisions and action items.
"""


# 4. Function to analyze meeting notes

def analyze_meeting(notes):

    if not notes or not notes.strip():
        raise ValueError("Meeting notes cannot be empty.")

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"Analyze these meeting notes:\n{notes}"
            }
        ],

        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "meeting_report",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "meeting_summary": {
                            "type": "string"
                        },
                        "key_points": {
                            "type": "array",
                            "items": {"type": "string"}
                        },
                        "decisions": {
                            "type": "array",
                            "items": {"type": "string"}
                        },
                        "action_items": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "task": {"type": "string"},
                                    "assigned_to": {"type": "string"},
                                    "deadline": {"type": "string"}
                                },
                                "required": [
                                    "task",
                                    "assigned_to",
                                    "deadline"
                                ],
                                "additionalProperties": False
                            }
                        }
                    },
                    "required": [
                        "meeting_summary",
                        "key_points",
                        "decisions",
                        "action_items"
                    ],
                    "additionalProperties": False
                }
            }
        },

        temperature=0.2
    )

    raw_result = response.choices[0].message.content

    if not raw_result:
        raise ValueError("AI returned an empty response.")

    parsed_data = json.loads(raw_result)

    validated_report = MeetingReport.model_validate(parsed_data)

    return validated_report.model_dump()


# 5. Define 10 test cases

test_cases = [
    {
        "name": "Test 1 - Normal Meeting",
        "notes": """
        Ram will complete frontend design by December 18.
        Sita will develop the backend API.
        The team decided to test the application.
        """,
        "check": "action_items"
    },

    {
        "name": "Test 2 - No Assigned Tasks",
        "notes": """
        The team discussed improving website colors,
        homepage design and user experience.
        No tasks were assigned.
        """,
        "check": "no_tasks"
    },

    {
        "name": "Test 3 - Missing Deadline",
        "notes": """
        Ram will prepare the project presentation.
        No deadline was mentioned.
        """,
        "check": "missing_deadline"
    },

    {
        "name": "Test 4 - Missing Assigned Person",
        "notes": """
        The team agreed that the project documentation
        must be completed by December 20.
        Nobody was assigned to this task.
        """,
        "check": "missing_person"
    },

    {
        "name": "Test 5 - Very Short Meeting",
        "notes": "The team agreed to meet again tomorrow.",
        "check": "short"
    },

    {
        "name": "Test 6 - Multiple Action Items",
        "notes": """
        Ram will design the homepage by December 18.
        Sita will develop the login system by December 20.
        Hari will test the application by December 22.
        """,
        "check": "multiple_tasks"
    },

    {
        "name": "Test 7 - Future Suggestions",
        "notes": """
        The team suggested adding voice recording,
        Nepali language support and automatic email reports.
        No final decisions were made.
        """,
        "check": "no_decisions"
    },

    {
        "name": "Test 8 - No Deadline or Person",
        "notes": """
        The team discussed preparing project documentation.
        No person or deadline was assigned.
        """,
        "check": "missing_both"
    },

    {
        "name": "Test 9 - Empty Input (Tricky)",
        "notes": "",
        "check": "empty"
    },

    {
        "name": "Test 10 - Unrelated Input (Tricky)",
        "notes": """
        The weather is sunny today.
        I like playing football and watching movies.
        """,
        "check": "unrelated"
    }
]


# 6. Check the AI output

def check_result(report, check_type):

    tasks = report["action_items"]

    if check_type == "no_tasks":
        return len(tasks) == 0

    if check_type == "missing_deadline":
        return any(
            task["deadline"].lower() == "not specified"
            for task in tasks
        )

    if check_type == "missing_person":
        return any(
            task["assigned_to"].lower() == "not specified"
            for task in tasks
        )

    if check_type == "multiple_tasks":
        return len(tasks) >= 3

    if check_type == "no_decisions":
        return len(report["decisions"]) == 0

    if check_type == "missing_both":
        return any(
            task["assigned_to"].lower() == "not specified"
            and task["deadline"].lower() == "not specified"
            for task in tasks
        )

    if check_type == "unrelated":
        return (
            len(report["action_items"]) == 0
            and len(report["decisions"]) == 0
            and len(report["key_points"]) == 0
        )

    if check_type == "action_items":
        return len(tasks) >= 1

    if check_type == "short":
        return bool(report["meeting_summary"].strip())

    return False


# 7. Run all tests

passed = 0
failed = 0
results = []

print("\nDAY 6 - TESTING RESULTS")
print("=" * 50)

for test in test_cases:

    print(f"\nRunning: {test['name']}")

    try:

        if test["check"] == "empty":
            # Empty input should be rejected locally.
            analyze_meeting(test["notes"])
            raise AssertionError("Empty input was not rejected.")

        report = analyze_meeting(test["notes"])

        success = check_result(report, test["check"])

        if success:
            print("Status: PASS")
            passed += 1
            status = "PASS"

        else:
            print("Status: FAIL - Expected result not found.")
            failed += 1
            status = "FAIL"

    except ValueError as e:

        if test["check"] == "empty" and "cannot be empty" in str(e):
            print("Status: PASS - Empty input rejected.")
            passed += 1
            status = "PASS"
        else:
            print("Status: FAIL -", e)
            failed += 1
            status = "FAIL"

    except (ValidationError, json.JSONDecodeError) as e:
        print("Status: FAIL - Invalid AI output:", e)
        failed += 1
        status = "FAIL"

    except Exception as e:
        print("Status: FAIL -", e)
        failed += 1
        status = "FAIL"

    results.append({
        "test": test["name"],
        "status": status
    })


# 8. Final summary

print("\n" + "=" * 50)
print("FINAL TEST SUMMARY")
print("=" * 50)

for result in results:
    print(result["test"], ":", result["status"])

print("\nTotal tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)

print("\nDay 6 testing completed.")
