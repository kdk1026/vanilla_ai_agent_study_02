import json
import os

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError


load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=openai_api_key)

json_schema = {
    "name": "Movie",  # OpenAI 규격에서는 title 대신 name이 상위에 들어갑니다.
    "description": "상세한 영화 정보.",
    "strict": True,   # 정확한 스키마 준수를 강제합니다.
    "schema": {
        "type": "object",
        "properties": {
            "title": {
                "description": "영화의 제목",
                "type": "string"
            },
            "year": {
                "description": "개봉 연도",
                "type": "integer"
            },
            "director": {
                "description": "영화 감독 이름",
                "type": "string"
            },
            "rating": {
                "description": "영화 평점 (10점 만점)",
                "type": "number"
            }
        },
        "required": ["title", "year", "director", "rating"],
        "additionalProperties": False  # 필수 항목
    }
}

try:
    response_completion = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "user",
                "content": "영화 인셉션에 대해 설명해 주세요.",
            },
        ],
        response_format={
            "type": "json_schema",
            "json_schema": json_schema
        }
    )
    
    raw_string = response_completion.choices[0].message.content
    response = json.loads(raw_string)

    print(f"클래스 타입: {response.__class__.__name__}")
    print(f"데이터: {response}")

except RateLimitError as e:
    print("OpenAI API 사용량 초과 (429): 잠시 후 다시 시도하세요.")
except Exception as e:
    print(f"오류 발생: {e}")