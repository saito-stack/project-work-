
import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, ValidationError

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)

# 1. Define the structure of an action item

class ActionItem(BaseModel):
    task: str
    assigned_to: str
    deadline: str


# 2. Define the structure of the meeting report

class MeetingReport(BaseModel):
    meeting_summary: str
    key_points: list[str]
    decisions: list[str]
    action_items: list[ActionItem]


# 3. Sample meeting notes

meeting_notes = """
Today's meeting was about the development of our
AI Meeting Notes project.

Ram will complete the frontend design by December 18.

Sita is responsible for developing the backend API,
but no exact deadline was decided for her task.

The team agreed to test the application after the
backend is completed.

We also discussed adding Nepali language support
in the future.

The project leader will review the final application
next week.
"""


# 4. System prompt

system_prompt = """
You are a professional AI Meeting Notes Assistant.

Analyze the meeting notes and extract:

1. Meeting summary
2. Key discussion points
3. Decisions
4. Action items

For every action item, identify:
- Task
- Assigned person
- Deadline

IMPORTANT RULES:

- Do not invent information.
- If a person is missing, use "Not specified".
- If a deadline is missing, use "Not specified".
- Do not treat suggestions as confirmed decisions.
- If no decisions exist, return an empty list.
- If no action items exist, return an empty list.
- Return information in the requested JSON format.
"""


# 5. Request structured JSON from Groq

try:

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"Analyze these meeting notes:\n{meeting_notes}"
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
                            "items": {
                                "type": "string"
                            }
                        },
                        "decisions": {
                            "type": "array",
                            "items": {
                                "type": "string"
                            }
                        },
                        "action_items": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "task": {
                                        "type": "string"
                                    },
                                    "assigned_to": {
                                        "type": "string"
                                    },
                                    "deadline": {
                                        "type": "string"
                                    }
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

    # 6. Get the AI response

    raw_result = response.choices[0].message.content

    # 7. Convert JSON text into Python dictionary

    parsed_data = json.loads(raw_result)

    print("\nJSON PARSING SUCCESSFUL!")

    # 8. Validate the data using Pydantic

    report = MeetingReport.model_validate(parsed_data)

    print("PYDANTIC VALIDATION SUCCESSFUL!")

    # 9. Display the final report

    print("\nFINAL MEETING REPORT")
    print("=" * 45)

    print(json.dumps(
        report.model_dump(),
        indent=4,
        ensure_ascii=False
    ))

except json.JSONDecodeError as e:
    print("JSON parsing failed:", e)

except ValidationError as e:
    print("Data validation failed:", e)

except Exception as e:
    print("An error occurred:", e)
