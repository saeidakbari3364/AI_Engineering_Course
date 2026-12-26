import os
from openai import OpenAI
from dotenv import load_dotenv
import time

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key
)

# models=client.models.list()
# for model in models.data:
#     print(model.id)
totals = {
    'input': 0,
    'output': 0
}


def record_usage(response):
    usage = response.usage
    if usage is not None:
        totals["input"] += usage.input_tokens
        totals["output"] += usage.output_tokens
        print("Request tokens:", usage.total_tokens)
    if response.status != "completed":
        raise ValueError(f"Response Status:{response.status}")


INSTRUCTIONS = """
you are a professional technical interviewer.
your task is to conduct a technical interview and access to candidate's knowledge.
Rules:
-Always communicate in English.
-Ask only one question at a time.
-Wait for a candidate's answer.
-Do not Provide a correct answer.
-Adapt questions to the candidate's level.
-keep questions short and clear.
-Do not repeat pervious questions.
-Ask follow up questions based on pervoius answers.
-Do not give a final score yet.
"""
topic = input("Interview topic:")
level = input("Experience level:")

history = [{"role": "user",
            "content": f"""Start a technical interview.

Interview topic:{input} 
Experience level={level}
"""}]


def ask_question(history):
    with client.responses.stream(
        model='openai/gpt-oss-120b',
        instructions=INSTRUCTIONS,
        input=history,
        max_output_tokens=300,
        temperature=0.2,
    ) as stream:
        # print(type(stream))
        print("Interviewer:")
        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, flush=True, end='')
                time.sleep(0.1)
            elif event.type in ("response.failed",
                                "response.incomplete",
                                "error"):
                print("Interview question was not completed!")
                return None
            # if event.type == "response.completed":
            #     response = event.response
        response = stream.get_final_response()
        # print("Interviewer: ", response.output_text)
        # Get Usage Token
        print(response.usage.model_dump_json(indent=4))
        print(response.usage.input_tokens_details.cached_tokens)
        print(response.usage.output_tokens_details.reasoning_tokens)

    return response


# ask_question(history)
while True:
    response = ask_question(history)
    record_usage(response)
    if response is None:
        break
    history.append({"role": "assistant",
                    "content": response.output_text})
    message = input("Candidate answer:")
    history.append({"role": "user",
                    "content": message})
    if message.lower() == 'exit':
        print("Interview finished.")
        break

print("Input tokens", totals['input'])
print("Output tokens", totals['output'])
print("Total tokens", sum(totals.values()))


# response = client.responses.create(
#     model='openai/gpt-oss-120b',
#     instructions=INSTRUCTIONS,
#     input=[
#         # {'role':'developer',
#         #  'content':''},
#         {
#             'role': 'user',
#             'content': 'what is 3 most question Ai engineering  ask in job interview?'}
#     ], max_output_tokens=300,
#     temperature=0.2

# )
# print(response)
# print(response.model_dump_json(indent=4))
