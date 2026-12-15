
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key or api_key == "your_new_api_key_here":
    print("API key not found. Check your .env file.")
else:
    try:
        client = Groq(api_key=api_key)

        meeting_notes = """
        Today's meeting was about our AI project.

        Ram will complete the frontend design.
        Sita will work on the backend API.
        The team decided to finish the project testing
        this week.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful meeting assistant. Summarize meeting notes clearly."
                },
                {
                    "role": "user",
                    "content": f"Summarize these meeting notes:\n{meeting_notes}"
                }
            ]
        )

        result = response.choices[0].message.content

        print("\nAI MEETING SUMMARY")
        print("-----------------------")
        print(result)

    except Exception as e:
        print("An error occurred:", e)
