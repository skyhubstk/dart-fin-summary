def safe_divide(a, b):
    if a is None or b is None:
        return None
    if b == 0:
        return None
    return a / b


def growth_rate(current, previous):
    if current is None or previous is None:
        return None
    if previous == 0:
        return None
    return (current - previous) / abs(previous)


def calculate_metrics(account_dict: dict) -> dict:
    sales = account_dict.get("매출액", {}).get("current")
    sales_prev = account_dict.get("매출액", {}).get("previous")

    op_profit = account_dict.get("영업이익", {}).get("current")
    op_profit_prev = account_dict.get("영업이익", {}).get("previous")

    net_income = account_dict.get("당기순이익", {}).get("current")
    net_income_prev = account_dict.get("당기순이익", {}).get("previous")

    assets = account_dict.get("자산총계", {}).get("current")
    liabilities = account_dict.get("부채총계", {}).get("current")
    equity = account_dict.get("자본총계", {}).get("current")

    current_assets = account_dict.get("유동자산", {}).get("current")
    current_liabilities = account_dict.get("유동부채", {}).get("current")

    operating_cf = account_dict.get("영업활동현금흐름", {}).get("current")

    metrics = {
        "sales": sales,
        "sales_growth": growth_rate(sales, sales_prev),
        "operating_profit": op_profit,
        "operating_profit_growth": growth_rate(op_profit, op_profit_prev),
        "net_income": net_income,
        "net_income_growth": growth_rate(net_income, net_income_prev),
        "debt_ratio": safe_divide(liabilities, equity),
        "current_ratio": safe_divide(current_assets, current_liabilities),
        "operating_margin": safe_divide(op_profit, sales),
        "operating_cf": operating_cf,
        "operating_cf_positive": (operating_cf is not None and operating_cf > 0),
    }
    return metrics