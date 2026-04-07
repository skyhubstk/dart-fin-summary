# DART 재무제표 3줄 요약 프로젝트

DART API에서 재무제표를 가져와서 핵심 계정과목을 분석하고,
3줄 요약을 생성하는 Python 프로젝트입니다.

---

## 기능

- 기업명으로 재무제표 조회
- 핵심 계정과목 추출
- 재무지표 계산
- 룰 기반 평가
- (선택) LLM 3줄 요약

---

## 설치 방법
https://git-scm.com/download/win에서 git 설치
```bash
git clone https://github.com/너아이디/레포명.git
cd dart-fin-summary
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
>> .env파일에 API키 넣기
python main.py
