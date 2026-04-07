def build_summary_prompt(company_name: str, year: str, metrics: dict, scoring: dict) -> str:
    return f"""
당신은 재무제표 요약 도우미입니다.

아래 정보를 바탕으로 한국어 3줄 요약을 작성하세요.

규칙:
- 반드시 정확히 3줄로 작성하세요.
- 1줄차: 실적 흐름
- 2줄차: 재무 안정성
- 3줄차: 종합 의견
- 과장하지 말고, 제공된 정보만 바탕으로 판단하세요.
- 투자 추천처럼 단정적으로 말하지 말고, "양호해 보입니다", "주의가 필요해 보입니다"처럼 완곡하게 표현하세요.

회사명: {company_name}
기준연도: {year}

[핵심 지표]
매출: {metrics.get("sales")}
매출 증가율: {metrics.get("sales_growth")}
영업이익: {metrics.get("operating_profit")}
영업이익 증가율: {metrics.get("operating_profit_growth")}
당기순이익: {metrics.get("net_income")}
당기순이익 증가율: {metrics.get("net_income_growth")}
부채비율: {metrics.get("debt_ratio")}
유동비율: {metrics.get("current_ratio")}
영업이익률: {metrics.get("operating_margin")}
영업활동현금흐름: {metrics.get("operating_cf")}
영업현금흐름 흑자 여부: {metrics.get("operating_cf_positive")}

[룰 기반 평가]
점수: {scoring.get("score")}
등급: {scoring.get("grade")}
근거:
- {"\n- ".join(scoring.get("evidence", []))}
""".strip()