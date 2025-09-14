# exercise.py
from openai import OpenAI
import config

def run_local_context_exercise():
    client = OpenAI(api_key=config.OPENAI_API_KEY)

    # Example local context
    context = """
    You are a helpful assistant.  
    The user is practicing local context exercise.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": context},
            {"role": "user", "content": "Explain the importance of local context in AI."}
        ]
    )

    print("Response:\n", response.choices[0].message.content)

if __name__ == "__main__":
    run_local_context_exercise()
