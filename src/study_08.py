import os

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError


load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=openai_api_key)

messages = [
    {
        "role": "system",
        "content": "당신은 유능한 로켓 전문가입니다.",
    },
    {
        "role": "user",
        "content": "안녕하세요. 궁금한 게 있어요!",
    },
    {
        "role": "assistant",
        "content": "로켓 관련 무엇이든 물어보세요.",
    },
    {
        "role": "user",
        "content": "추진 방식 차이를 설명해 주세요",
    }
]

try:
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=messages
    )
    
    print(f"클래스 타입: {response.__class__.__name__}")
    print(f"데이터: {response}")
    print(f"응답 텍스트만 추출: {response.choices[0].message.content}")

except RateLimitError as e:
    print("OpenAI API 사용량 초과 (429): 잠시 후 다시 시도하세요.")
except Exception as e:
    print(f"오류 발생: {e}")