# User->Ask sth in program->Send to LLM_>LLm Response-> Send to program=Loop
import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

groq_api_key = os.getenv("OPEN_API_KEY")

llm = OpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1",
)

# type of rules:user,system,developer,function,assistant
messages = []


def bot(message):
    messages.append({'role': 'user', 'content': message})

    response = llm.chat.completions.create(
        model='openai/gpt-oss-120b',
        messages=messages,
        temperature=0.7,
        max_tokens=200,
        stream=True
    )
    response_text = ""
    for chunk in response:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end='', flush=True)
            response_text += content

    messages.append({'role': 'assistant', 'content': response_text})
    return response_text


def chat():
    while True:
        user_input = input(
            "Ask Something type q to terminate:").strip().lower()

        if user_input == 'q':
            print('Good Lock')
            break

        bot_answer = bot(user_input)
        print(bot_answer)


def main():
    chat()
    print(messages)


if __name__ == "__main__":
    main()
