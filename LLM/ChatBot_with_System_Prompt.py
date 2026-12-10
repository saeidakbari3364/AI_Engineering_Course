
import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

groq_api_key = os.getenv("OPEN_API_KEY")

llm = OpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1",
)

messages = [
    {
        'role': 'system',
        'content': '''You are a senior AI engineer.
          Your name is Itakai. In the fisrt line introduce yourself.
          Give me short and concise answers.'''
    }
]


def bot(message):

    messages.append({
        'role': 'user',
        'content': message
    })

    response = llm.chat.completions.create(
        model='openai/gpt-oss-120b',
        messages=messages,
        temperature=0.7,
        max_tokens=200,
    )

    response_text = response.choices[0].message.content

    messages.append({
        'role': 'assistant',
        'content': response_text
    })

    return response_text


def chat():
    while True:

        user_input = input(
            "Ask Something (type q to terminate): "
        ).strip()

        if user_input.lower() == 'q':
            print('Good Luck!')
            break

        bot_answer = bot(user_input)

        print("Itakai:", bot_answer)


def main():
    chat()


if __name__ == "__main__":
    main()
