
import os
import json

from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class ActionItem(BaseModel):
    task: str
    assigned_to: str
    deadline: str


class MeetingReport(BaseModel):
    meeting_summary: str
    key_points: list[str]
    decisions: list[str]
    action_items: list[ActionItem]


def generate_meeting_report(notes, summary_length, language, tone):

    if not notes.strip():
        raise ValueError("Meeting notes cannot be empty.")

    system_prompt = f"""
    You are an AI Meeting Notes Assistant.

    Analyze the meeting notes and return a valid JSON object.

    USER PREFERENCES:

    Summary Length: {summary_length}
    Language: {language}
    Tone: {tone}

    REQUIREMENTS:

    1. Generate a meeting summary according to the selected length.
    2. Extract important key points.
    3. Extract actual decisions made during the meeting.
    4. Extract assigned action items.
    5. Do not invent information.
    6. If the assigned person is missing, use "Not specified".
    7. If the deadline is missing, use "Not specified".
    8. If there are no action items, return an empty list.
    9. If there are no decisions, return an empty list.
    10. Write the report in the selected language.
    11. Follow the selected tone.

    Return ONLY JSON using these exact keys:

    {{
        "meeting_summary": "Summary here",
        "key_points": [],
        "decisions": [],
        "action_items": [
            {{
                "task": "Task description",
                "assigned_to": "Person",
                "deadline": "Deadline"
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": notes
            }
        ],
        response_format={"type": "json_object"},
        temperature=0.2
    )

    result = response.choices[0].message.content

    report_data = json.loads(result)

    validated_report = MeetingReport.model_validate(report_data)

    return validated_report


# Sample meeting notes

meeting_notes = """
The project team discussed the AI meeting notes application.

Ram will complete the frontend by December 18.
Sita will complete the backend.
The team will test the application after backend completion.

The project leader decided to review the project next week.
Nepali language support was suggested for the future.
"""


# User preferences

print("AI MEETING NOTES GENERATOR")
print("--------------------------")

print("\nChoose Summary Length:")
print("1. Short")
print("2. Detailed")

length_choice = input("Enter choice (1 or 2): ")

summary_length = "Short" if length_choice == "1" else "Detailed"

print("\nChoose Language:")
print("1. English")
print("2. Nepali")

language_choice = input("Enter choice (1 or 2): ")

language = "English" if language_choice == "1" else "Nepali"

print("\nChoose Tone:")
print("1. Professional")
print("2. Simple")

tone_choice = input("Enter choice (1 or 2): ")

tone = "Professional" if tone_choice == "1" else "Simple"


try:

    print("\nGenerating your meeting report...\n")

    report = generate_meeting_report(
        meeting_notes,
        summary_length,
        language,
        tone
    )

    print("MEETING REPORT")
    print("==========================")

    print("\nSummary:")
    print(report.meeting_summary)

    print("\nKey Points:")
    for point in report.key_points:
        print("-", point)

    print("\nDecisions:")
    for decision in report.decisions:
        print("-", decision)

    print("\nAction Items:")
    for item in report.action_items:
        print(
            f"- Task: {item.task}\n"
            f"  Assigned To: {item.assigned_to}\n"
            f"  Deadline: {item.deadline}"
        )

    print("\nReport generated and validated successfully!")

except (ValueError, ValidationError, json.JSONDecodeError) as error:
    print("Error:", error)

except Exception as error:
    print("Unexpected error:", error)
