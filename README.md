# 성적 관리 프로그램

## 무엇을 하나요 (What)

성적 CSV를 읽어 유효한 이름과 0~100점 점수를 반환하고, 잘못된 행은 줄 번호·원본·사유와 함께 기록합니다.

## 왜 만들었나요 (Why)

실제 입력에는 빈 칸, 범위 밖 점수, 잘못된 열 수, 중복 이름이 섞일 수 있습니다. 이런 데이터를 명시적으로 처리해 잘못된 성적이 조용히 유효한 결과에 섞이지 않도록 합니다. 동명이인은 서로 다른 사람일 수 있으므로 이름이 같아도 모두 유지합니다.

## 어떻게 쓰나요 (How)

Python 3.10 이상이 필요합니다. 프로젝트 폴더에서 다음 명령을 실행합니다.

```powershell
python -m pip install pytest pytest-cov
python -c "from load_scores import load_scores; print(load_scores('scores.csv'))"
```

`load_scores(path)`는 `(kept, skipped)`를 반환합니다. 파일이 없으면 `FileNotFoundError`를 그대로 발생시킵니다.

## 어떻게 테스트하나요

```powershell
python -m pytest
python -m pytest --cov=load_scores --cov-report=term-missing
```

`test_ai_bug.py`의 두 건은 제공된 고장 코드의 알려진 오류를 확인하는 예상 실패(`XFAIL`)입니다. 수정한 구현은 `fixed_logic.py`이며, `test_fixed.py`가 회귀 테스트를 수행합니다. A/B 테스트 파일은 각각 제공 코드와 명세에서 출발한 예시 테스트입니다. 새 대화창·동일 모델 설정으로 진행하는 통제 실험 결과를 대신하지는 않습니다.

## 파일 구성

| 파일 | 설명 |
|---|---|
| `load_scores.py` | 제공된 CSV 읽기 구현 |
| `scores.csv`, `empty.csv`, `weird.csv` | 실습 입력 데이터 |
| `test_load_scores.py` | 직접 작성한 정상·예외·경계값 테스트 |
| `test_ai_A.py`, `test_ai_B.py` | 코드 기반 및 명세 기반 테스트 예시 |
| `bug3_logic.py`, `test_ai_bug.py` | 수정 전 버그와 이를 드러내는 예상 실패 테스트 |
| `fixed_logic.py`, `test_fixed.py` | 수정한 로직과 회귀 테스트 |
| `prompts.txt` | A/B/함정 프롬프트 원문 |
| `워크시트 여섯장, 한문단.pdf` | 워크시트 여섯 장과 한 문단의 제출용 PDF |
| `LICENSE` | MIT 라이선스 |

## 만든 사람

- 이름: 윤희제
- 학번: 2026100123
- AI 활용: 테스트 코드 초안과 README 작성에 AI를 활용했다. 테스트 기대 결과는 제공된 명세와 입력 자료를 기준으로 확인했다.

## 데이터 (Week 12)

`week12/`에는 수업에서 제공한 성적 분석 실습 자료가 있습니다. `scores_2026.csv`는 114행 5열이며, 열은 학번·이름·반·과목·점수입니다. UTF-8 파일과 같은 자료의 CP949 인코딩 파일, 손계산 검증용 10행 `mini.csv`를 함께 둡니다. 별도의 공개 데이터 출처를 사용한 과제가 아닙니다.

분석에서는 점수가 비어 있는 6행을 삭제했습니다. 빈 점수는 결시나 미기록일 수 있어 유효한 0점으로 바꾸지 않았습니다. 모든 열이 완전히 같은 중복 행을 하나만 남기고, 반·과목의 앞뒤 공백을 제거한 뒤 0~100 범위를 벗어난 점수를 제외합니다. 정제 전후 행 수를 단계별로 확인해 각 처리 결과를 검증합니다.

데이터 처리 코드와 테스트는 [`week12/`](week12/)에 있습니다. `week12/test_analysis.py`의 테스트 실행은 `cd week12` 후 `python -m pytest -q`입니다.

## GitHub 저장소

GitHub 주소: https://github.com/yhj4892/ai-programming-week11

## 라이선스

MIT License. 자세한 내용은 [LICENSE](LICENSE)를 확인하세요.
