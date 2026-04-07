import pandas as pd

from config import DEFAULT_TARGET_ACCOUNTS


ACCOUNT_ALIASES = {
    "매출액": ["매출액", "영업수익", "수익(매출액)"],
    "영업이익": ["영업이익", "영업손익"],
    "당기순이익": ["당기순이익", "당기순손익"],
    "자산총계": ["자산총계"],
    "부채총계": ["부채총계"],
    "자본총계": ["자본총계"],
    "유동자산": ["유동자산"],
    "유동부채": ["유동부채"],
    "영업활동현금흐름": ["영업활동현금흐름", "영업활동으로 인한 현금흐름"],
}


def normalize_account_name(account_nm: str) -> str | None:
    """
    실제 계정명을 표준 계정명으로 변환
    """
    if pd.isna(account_nm):
        return None

    for standard_name, aliases in ACCOUNT_ALIASES.items():
        if account_nm in aliases:
            return standard_name

    return None


def clean_amount_column(series: pd.Series) -> pd.Series:
    """
    쉼표 제거, 숫자 변환
    """
    return pd.to_numeric(
        series.astype(str).str.replace(",", "", regex=False).replace("nan", pd.NA),
        errors="coerce",
    )


def preprocess_financial_df(
    df: pd.DataFrame,
    target_accounts: list[str] | None = None,
) -> pd.DataFrame:
    """
    DART 원본 재무제표에서 핵심 계정과목만 남기고 숫자 정리
    """
    if target_accounts is None:
        target_accounts = DEFAULT_TARGET_ACCOUNTS

    df = df.copy()

    df["standard_account"] = df["account_nm"].apply(normalize_account_name)
    df = df[df["standard_account"].isin(target_accounts)].copy()

    amount_cols = ["thstrm_amount", "thstrm_add_amount", "frmtrm_amount"]
    for col in amount_cols:
        if col in df.columns:
            df[col] = clean_amount_column(df[col])

    keep_cols = [
        "fs_div",
        "sj_div",
        "sj_nm",
        "account_nm",
        "standard_account",
        "thstrm_amount",
        "thstrm_add_amount",
        "frmtrm_amount",
        "currency",
    ]
    existing_cols = [col for col in keep_cols if col in df.columns]

    return df[existing_cols].reset_index(drop=True)


def make_account_dict(df: pd.DataFrame) -> dict:
    """
    표준 계정명을 key로, 당기 금액/전기 금액을 value로 정리
    """
    result = {}

    for _, row in df.iterrows():
        key = row["standard_account"]
        result[key] = {
            "current": row.get("thstrm_amount"),
            "current_cumulative": row.get("thstrm_add_amount"),
            "previous": row.get("frmtrm_amount"),
            "currency": row.get("currency"),
        }

    return result