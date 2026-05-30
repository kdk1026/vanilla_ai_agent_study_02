import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI, RateLimitError


load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')

# 비동기 클라이언트 초기화
client = AsyncOpenAI(api_key=openai_api_key)

inputs = [
    "과적합이 뭔가요?",
    "앵무새의 털 색상이 화려하 이유는?",
    "AI Agent 기반 서비스는 뭐가 있나요?"
]

# 단일 요청응ㄹ 처리하는 비동기 함수 정의
async def get_response(prompt):
    response = await client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )
    return response.choices[0].message.content

# 전체 입력을 병렬로 실행하는 메인 함수
async def main():
    try:
        # 고성능 병렬 실행 (LangChain의 batch와 동일한 효과)
        tasks = [get_response(prompt) for prompt in inputs]
        responses = await asyncio.gather(*tasks)

        for response in responses:
            print(response)
            print("-" * 20)

    except RateLimitError as e:
        print("OpenAI API 사용량 초과 (429): 잠시 후 다시 시도하세요.")
    except Exception as e:
        print(f"오류 발생: {e}")

asyncio.run(main())