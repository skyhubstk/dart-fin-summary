def score_company(metrics: dict) -> dict:
    score = 0
    evidence = []

    sales_growth = metrics.get("sales_growth")
    if sales_growth is not None:
        if sales_growth > 0:
            score += 1
            evidence.append("매출이 전년 대비 증가했습니다.")
        else:
            score -= 1
            evidence.append("매출이 전년 대비 감소했습니다.")

    op_growth = metrics.get("operating_profit_growth")
    if op_growth is not None:
        if op_growth > 0:
            score += 2
            evidence.append("영업이익이 전년 대비 개선됐습니다.")
        else:
            score -= 2
            evidence.append("영업이익이 전년 대비 악화됐습니다.")

    net_growth = metrics.get("net_income_growth")
    if net_growth is not None:
        if net_growth > 0:
            score += 1
            evidence.append("당기순이익이 증가했습니다.")
        else:
            score -= 1
            evidence.append("당기순이익이 감소했습니다.")

    debt_ratio = metrics.get("debt_ratio")
    if debt_ratio is not None:
        if debt_ratio < 1.0:
            score += 1
            evidence.append("부채비율이 비교적 안정적입니다.")
        elif debt_ratio > 2.0:
            score -= 1
            evidence.append("부채비율이 다소 높은 편입니다.")

    current_ratio = metrics.get("current_ratio")
    if current_ratio is not None:
        if current_ratio >= 1.0:
            score += 1
            evidence.append("단기 유동성은 무난한 편입니다.")
        else:
            score -= 1
            evidence.append("단기 유동성은 다소 약할 수 있습니다.")

    operating_cf_positive = metrics.get("operating_cf_positive")
    if operating_cf_positive:
        score += 2
        evidence.append("영업활동현금흐름이 흑자입니다.")
    elif operating_cf_positive is False:
        score -= 2
        evidence.append("영업활동현금흐름이 적자입니다.")

    if score >= 4:
        grade = "양호"
    elif score >= 1:
        grade = "보통"
    else:
        grade = "주의"

    return {
        "score": score,
        "grade": grade,
        "evidence": evidence,
    }