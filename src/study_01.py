import os

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError


load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=openai_api_key)

try:
    response = client.responses.create(
        model="gpt-5.4-mini",
        input="안녕하세요. 당신은 누구입니까?"
    )
    # print(response)
    print(response.output_text)
    
    print(response.usage)

except RateLimitError as e:
    print("OpenAI API 사용량 초과 (429): 잠시 후 다시 시도하세요.")
except Exception as e:
    print(f"오류 발생: {e}")