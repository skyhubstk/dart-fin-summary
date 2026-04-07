from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DART_API_KEY = os.getenv("DART_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

CORP_CODES_CSV = DATA_DIR / "corp_codes.csv"

DEFAULT_FS_DIV_PRIORITY = ["CFS", "OFS"]  # 연결 우선, 없으면 별도
DEFAULT_TARGET_ACCOUNTS = [
    "매출액",
    "영업이익",
    "당기순이익",
    "자산총계",
    "부채총계",
    "자본총계",
    "유동자산",
    "유동부채",
    "영업활동현금흐름",
]