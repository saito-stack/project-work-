
import os
import json
import gradio as gr

from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError

load_dotenv()


# -----------------------------
# 1. Data validation models
# -----------------------------

class ActionItem(BaseModel):
    task: str
    assigned_to: str
    deadline: str


class MeetingReport(BaseModel):
    meeting_summary: str
    key_points: list[str]
    decisions: list[str]
    action_items: list[ActionItem]


# -----------------------------
# 2. Generate meeting report
# -----------------------------

def generate_report(notes, summary_length, language, tone, history):

    if not notes or not notes.strip():
        return None, history, "Please enter meeting notes."

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return None, history, "GROQ_API_KEY was not found in your .env file."

    client = Groq(api_key=api_key)

    system_prompt = f"""
    You are an AI Meeting Notes Assistant.

    Analyze meeting notes and return a valid JSON object.

    USER PREFERENCES:
    Summary length: {summary_length}
    Language: {language}
    Tone: {tone}

    CONVERSATION MEMORY:
    Use previous meeting discussions as context when relevant.

    1. Focus your report on the current meeting.
    2. Use previous context to understand follow-up discussions.
    3. Do not treat old tasks as new tasks unless discussed again.
    4. Do not assume old tasks are completed unless confirmed.
    5. Do not invent information.
    6. Use the selected language and tone.
    7. Follow the selected summary length.

    EXTRACTION RULES:
    - Extract important key points.
    - Extract actual decisions.
    - Extract assigned action items.
    - If the assigned person is missing, use "Not specified".
    - If the deadline is missing, use "Not specified".
    - If there are no action items, return an empty list.
    - If there are no decisions, return an empty list.

    Return JSON with these exact keys:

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

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Use the latest previous conversation messages
    messages.extend(history[-10:])

    messages.append({
        "role": "user",
        "content": notes
    })

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            response_format={"type": "json_object"},
            temperature=0.2
        )

        result = response.choices[0].message.content

        report_data = json.loads(result)

        validated_report = MeetingReport.model_validate(report_data)

        # Update conversation memory only after successful validation
        updated_history = history + [
            {
                "role": "user",
                "content": notes
            },
            {
                "role": "assistant",
                "content": result
            }
        ]

        # Return structured report and updated memory
        return (
            validated_report.model_dump(),
            updated_history,
            "Report generated and validated successfully!"
        )

    except (json.JSONDecodeError, ValidationError) as error:

        return None, history, f"Invalid AI response: {error}"

    except Exception as error:

        return None, history, f"Error: {error}"


# -----------------------------
# 3. Clear conversation memory
# -----------------------------

def clear_memory():

    return [], None, "Conversation memory cleared."


# -----------------------------
# 4. Gradio interface
# -----------------------------

with gr.Blocks(title="AI Meeting Notes Generator") as demo:

    gr.Markdown(
        """
        # AI Meeting Notes & Action Item Generator

        Convert your meeting notes into organized reports
        using Artificial Intelligence.
        """
    )

    # Store memory separately for each browser session
    conversation_memory = gr.State([])

    with gr.Row():

        with gr.Column():

            notes_input = gr.Textbox(
                label="Meeting Notes",
                placeholder="Enter your meeting notes here...",
                lines=12
            )

            summary_length = gr.Dropdown(
                choices=["Short", "Detailed"],
                value="Short",
                label="Summary Length"
            )

            language = gr.Dropdown(
                choices=["English", "Nepali"],
                value="English",
                label="Language"
            )

            tone = gr.Dropdown(
                choices=["Professional", "Simple"],
                value="Professional",
                label="Tone"
            )

            generate_button = gr.Button(
                "Generate Meeting Report",
                variant="primary"
            )

            clear_button = gr.Button(
                "Clear Conversation Memory"
            )

        with gr.Column():

            report_output = gr.JSON(
                label="Generated Meeting Report"
            )

            status_output = gr.Textbox(
                label="Status",
                interactive=False
            )

    generate_button.click(
        fn=generate_report,
        inputs=[
            notes_input,
            summary_length,
            language,
            tone,
            conversation_memory
        ],
        outputs=[
            report_output,
            conversation_memory,
            status_output
        ]
    )

    clear_button.click(
    fn=clear_memory,
    inputs=[],
    outputs=[
        conversation_memory,
        report_output,
        status_output
    ]
)


# -----------------------------
# 5. Launch application
# -----------------------------

if __name__ == "__main__":

    demo.launch()
