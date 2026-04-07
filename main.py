from dart_api import (
    load_or_create_corp_codes,
    find_corp_code_by_name,
    get_financial_statement,
)
from preprocess import preprocess_financial_df, make_account_dict
from metrics import calculate_metrics
from scoring import score_company
from llm_summary import generate_3line_summary


def analyze_company(company_name: str, year: str, reprt_code: str = "11011") -> dict:
    df_corp = load_or_create_corp_codes()
    corp_code = find_corp_code_by_name(company_name, df_corp)

    df_raw = get_financial_statement(
        corp_code=corp_code,
        bsns_year=year,
        reprt_code=reprt_code,
    )

    df_clean = preprocess_financial_df(df_raw)
    account_dict = make_account_dict(df_clean)
    metrics = calculate_metrics(account_dict)
    scoring = score_company(metrics)
    summary = generate_3line_summary(company_name, year, metrics, scoring)

    return {
        "company_name": company_name,
        "year": year,
        "corp_code": corp_code,
        "raw_df": df_raw,
        "clean_df": df_clean,
        "account_dict": account_dict,
        "metrics": metrics,
        "scoring": scoring,
        "summary": summary,
    }


if __name__ == "__main__":
    company_name = input("회사명을 입력하세요: ").strip()
    year = input("연도를 입력하세요 (예: 2024): ").strip()

    result = analyze_company(company_name, year)

    print("\n[3줄 요약]")
    print(result["summary"])