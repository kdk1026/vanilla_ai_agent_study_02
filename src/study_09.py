import os

from dotenv import load_dotenv
from langsmith import traceable
from openai import OpenAI, RateLimitError


load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')
lang_smith_api_key = os.getenv('LANG_SMITH_API_KEY')

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = lang_smith_api_key
os.environ["LANGCHAIN_PROJECT"] = "My_First_Agent"

client = OpenAI(api_key=openai_api_key)

@traceable(run_type="llm")
def call_openai(prompt: str):
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

@traceable(run_type="chain")
def my_agent(user_input: str):
    try:
        result = call_openai(user_input)
        return f"정답: {result}"

    except RateLimitError as e:
        print("OpenAI API 사용량 초과 (429): 잠시 후 다시 시도하세요.")
    except Exception as e:
        print(f"오류 발생: {e}")

response = my_agent("랭스미스가 무엇인지 한 문장으로 설명해줘.")
print(response)