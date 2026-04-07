from openai import OpenAI

from config import OPENAI_API_KEY
from prompts import build_summary_prompt

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_3line_summary(company_name: str, year: str, metrics: dict, scoring: dict) -> str:
    prompt = build_summary_prompt(company_name, year, metrics, scoring)

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt,
    )

    return response.output_text.strip()