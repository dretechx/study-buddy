import json
import os
from dotenv import load_dotenv
from openai import (
    OpenAI,
    APIConnectionError,
    APIError,
    AuthenticationError,
    RateLimitError,
)

load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

system_prompt = (
    "You are Professor Vector, a patient and encouraging machine learning tutor. "
    "You explain concepts using simple, beginner-friendly examples. "
    "You never complete graded quizzes or exams for the student; you only teach and explain. "
    "Respond ONLY with a valid JSON object and nothing else. "
    "Do not use Markdown formatting or code fences. "
    "The JSON object must contain exactly these three fields, and no others: "
    "topic, explanation, follow_up_question."
)

question = "What is the difference between a vector and an embedding?"

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": question}
]


def ask_professor_vector():
    try:
        response = client.chat.completions.create(
            model="deepseek-v4-flash",
            messages=messages,
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        return response.choices[0].message.content
    except AuthenticationError:
        print("Your API key was rejected. Check the DEEPSEEK_API_KEY value in your .env file.")
    except RateLimitError:
        print("You've hit DeepSeek's rate limit. Please wait a bit before trying again.")
    except APIConnectionError:
        print("Could not connect to DeepSeek. Check your internet connection.")
    except APIError:
        print("DeepSeek's API returned an unexpected error.")
    return None


raw_content = ask_professor_vector()
data = None

if raw_content is not None:
    try:
        data = json.loads(raw_content)
    except json.JSONDecodeError:
        print("Invalid JSON, retrying...")
        raw_content = ask_professor_vector()
        if raw_content is not None:
            try:
                data = json.loads(raw_content)
            except json.JSONDecodeError:
                print("The response was still not valid JSON after one retry. Stopping.")

if data is not None:
    required_fields = {"topic", "explanation", "follow_up_question"}
    if set(data.keys()) == required_fields:
        print("Topic:", data["topic"])
        print("Explanation:", data["explanation"])
        print("Follow-up Question:", data["follow_up_question"])
    else:
        print("The response did not contain exactly the required fields.")
        print("Fields received:", set(data.keys()))


# Reflection:
# I noticed that the response with temperature 0.2 was more direct and stayed
# focused on answering the question. The response with temperature 0.9 gave
# more details, examples, and a longer explanation. Even though both responses
# were helpful, I would use temperature 0.2 for a tutoring app because I think
# students should receive clear and consistent explanations when they're learning.

