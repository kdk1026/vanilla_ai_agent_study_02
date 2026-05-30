import os

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError
from pydantic import BaseModel, Field


load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=openai_api_key)

class Movie(BaseModel):
    """상세한 영화 정보."""
    title: str = Field(description="영화의 제목")
    year: int = Field(description="개봉 연도")
    director: str = Field(description="영화 감독 이름")
    rating: float = Field(description="영화 평점 (10점 만점)")

try:
    # Langchain의 with_structured_output 대신 response_format 사용
    response_completion = client.beta.chat.completions.parse(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "user",
                "content": "영화 인셉션에 대해 설명해 주세요.",
            },
        ],
        response_format=Movie
    )
    
    response = response_completion.choices[0].message.parsed

    print(f"클래스 타입: {response.__class__.__name__}")
    print(f"데이터: {response}")

except RateLimitError as e:
    print("OpenAI API 사용량 초과 (429): 잠시 후 다시 시도하세요.")
except Exception as e:
    print(f"오류 발생: {e}")