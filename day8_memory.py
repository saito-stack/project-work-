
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


# Stores previous conversations during this program session
conversation_history = []


def generate_meeting_report(notes):

    if not notes.strip():
        raise ValueError("Meeting notes cannot be empty.")

    system_prompt = """
    You are an AI Meeting Notes Assistant.

    Analyze meeting notes and return a valid JSON object.

    CONVERSATION MEMORY:
    You can use previous meeting discussions for context.

    1. Remember relevant information from previous meetings.
    2. Use previous context to understand follow-up discussions.
    3. Focus your report on the current meeting notes.
    4. Do not treat old tasks as new tasks unless discussed again.
    5. Do not assume old tasks are completed unless confirmed.
    6. Do not invent information.

    EXTRACTION RULES:

    - Generate a clear meeting summary.
    - Extract important key points.
    - Extract actual decisions.
    - Extract assigned action items.
    - If an assigned person is missing, use "Not specified".
    - If a deadline is missing, use "Not specified".
    - If there are no action items, return an empty list.
    - If there are no decisions, return an empty list.

    Return ONLY valid JSON with these exact keys:

    {
        "meeting_summary": "Summary here",
        "key_points": [],
        "decisions": [],
        "action_items": [
            {
                "task": "Task description",
                "assigned_to": "Person",
                "deadline": "Deadline"
            }
        ]
    }
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Add previous conversation messages
    messages.extend(conversation_history)

    # Add current meeting notes
    messages.append({
        "role": "user",
        "content": notes
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        response_format={"type": "json_object"},
        temperature=0.2
    )

    result = response.choices[0].message.content

    report_data = json.loads(result)

    validated_report = MeetingReport.model_validate(report_data)

    # Save current conversation for future requests
    conversation_history.append({
        "role": "user",
        "content": notes
    })

    conversation_history.append({
        "role": "assistant",
        "content": result
    })

    return validated_report


def display_report(report):

    print("\n========== MEETING REPORT ==========")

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
        print(f"- Task: {item.task}")
        print(f"  Assigned To: {item.assigned_to}")
        print(f"  Deadline: {item.deadline}")

    print("\n====================================")


print("AI MEETING NOTES GENERATOR")
print("Conversation Memory Enabled")
print("------------------------------------")

print("Enter your meeting notes.")
print("Type 'exit' to stop the program.")

while True:

    notes = input("\nEnter meeting notes: ").strip()

    if notes.lower() == "exit":
        print("\nConversation ended.")
        break

    try:

        print("\nAnalyzing meeting...")

        report = generate_meeting_report(notes)

        display_report(report)

        print("\nMemory updated successfully.")

    except (ValueError, ValidationError, json.JSONDecodeError) as error:

        print("\nError:", error)

    except Exception as error:

        print("\nUnexpected error:", error)
