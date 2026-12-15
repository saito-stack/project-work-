
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)


meeting_notes = """
Today's meeting was about improving the company website.

The team discussed changing the website colors,
improving the homepage design, and making the
website easier to use.

Everyone shared their suggestions.

No tasks were assigned to any team member.
No deadlines were discussed.

The team will discuss the suggestions again
in the next meeting.
"""


system_prompt = """
You are a professional AI Meeting Notes Assistant.

Your job is to analyze meeting transcripts and
produce accurate and organized meeting reports.

Follow these instructions:

1. MEETING SUMMARY
Write a short summary explaining the main purpose
and outcome of the meeting.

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
If the responsible person or deadline is not
mentioned, write "Not specified".

6. ACCURACY RULES
- Do not invent information.
- Do not assume missing deadlines.
- Do not create tasks that were never discussed.
- Separate future suggestions from confirmed decisions.
- Use only information from the transcript.

Use clear headings and bullet points.
Keep the report professional and easy to understand.
"""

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
        temperature=0.2
    )

    result = response.choices[0].message.content

    print("\nAI MEETING REPORT")
    print("=" * 40)
    print(result)

except Exception as e:
    print("An error occurred:", e)
