import io
import zipfile
import xml.etree.ElementTree as ET

import pandas as pd
import requests

from config import DART_API_KEY, CORP_CODES_CSV


def download_corp_codes(api_key: str = DART_API_KEY) -> pd.DataFrame:
    """
    DART에서 기업 고유번호 목록 ZIP(XML)을 다운로드해서 DataFrame으로 반환
    """
    url = "https://opendart.fss.or.kr/api/corpCode.xml"
    params = {"crtfc_key": api_key}

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    with zipfile.ZipFile(io.BytesIO(response.content)) as zf:
        xml_filename = zf.namelist()[0]
        xml_data = zf.read(xml_filename)

    root = ET.fromstring(xml_data)

    rows = []
    for item in root.findall("list"):
        rows.append({
            "corp_code": item.findtext("corp_code"),
            "corp_name": item.findtext("corp_name"),
            "corp_eng_name": item.findtext("corp_eng_name"),
            "stock_code": item.findtext("stock_code"),
            "modify_date": item.findtext("modify_date"),
        })

    df = pd.DataFrame(rows)
    return df


def save_corp_codes(df: pd.DataFrame) -> None:
    CORP_CODES_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CORP_CODES_CSV, index=False, encoding="utf-8-sig")


def load_or_create_corp_codes() -> pd.DataFrame:
    """
    로컬 CSV가 있으면 불러오고, 없으면 다운로드해서 저장
    """
    if CORP_CODES_CSV.exists():
        return pd.read_csv(CORP_CODES_CSV, dtype=str)

    df = download_corp_codes()
    save_corp_codes(df)
    return df


def find_corp_code_by_name(corp_name: str, df_corp: pd.DataFrame) -> str:
    """
    기업명으로 corp_code 찾기
    완전 일치 우선
    """
    matched = df_corp[df_corp["corp_name"] == corp_name]

    if matched.empty:
        raise ValueError(f"기업명을 찾을 수 없습니다: {corp_name}")

    return matched.iloc[0]["corp_code"]


def get_financial_statement(
    corp_code: str,
    bsns_year: str,
    reprt_code: str = "11011",
    api_key: str = DART_API_KEY,
) -> pd.DataFrame:
    """
    DART 단일회사 주요계정 API 호출
    reprt_code 예시
    - 11011: 사업보고서
    - 11012: 반기보고서
    - 11013: 1분기보고서
    - 11014: 3분기보고서
    """
    url = "https://opendart.fss.or.kr/api/fnlttSinglAcntAll.json"
    params = {
        "crtfc_key": api_key,
        "corp_code": corp_code,
        "bsns_year": bsns_year,
        "reprt_code": reprt_code,
        "fs_div": "CFS",  # 일단 연결 기준 우선 시도
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    status = data.get("status")
    message = data.get("message")

    # 연결재무제표가 없을 경우 별도재무제표로 재시도
    if status != "000":
        params["fs_div"] = "OFS"
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        status = data.get("status")
        message = data.get("message")

    if status != "000":
        raise ValueError(f"DART API 오류: {status} / {message}")

    df = pd.DataFrame(data.get("list", []))
    return df