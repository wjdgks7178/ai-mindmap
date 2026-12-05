# 의존성 스모크 테스트

> 도구를 쓰기로 정하기 전에 **현재 환경의 실제 버전에서 가장 작은 호출 한 번을 돌려 보는 점검**이다. 문서와 평판은 "예전에 됐다"를 말해 줄 뿐이고, 지금 내 환경에서 되는지는 실행해 봐야 안다.

## 쉽게 말하면
새 가전을 사서 설치 기사를 부르기 전에 우선 전원을 꽂고 *켜지는지만* 본다. 켜지지 않으면 설치 계획을 세워 봐야 소용없다. 스모크 테스트는 "연기가 나는지"(= 기본 동작이 깨졌는지) 보는 가장 가벼운 검사다.

## 자세히
(출처: 이 세션에서 세 패키지에 대해 직접 실행한 결과, 2026-12-05. 환경: Python 3.13.18, pandas 3.0.5.)
- **실행한 스모크 테스트와 결과**:

| 점검 | 호출 | 결과 |
|---|---|---|
| facets-overview 1.1.1 | `ProtoFromDataFrames([{"name":"t","table":df}])` | **FAIL** — `AttributeError: 'Series' object has no attribute 'ravel'` |
| great_expectations 1.25.0 | 데이터 소스·배치 정의로 `ExpectColumnValuesToNotBeNull` 검증 | PASS |
| scikit-learn 1.9.1 | `LinearRegression().fit([[1],[2]],[1,2])` | PASS |

- **읽는 법**: 세 도구 모두 문서·설치(`pip install`)는 성공했지만 facets-overview만 첫 호출에서 깨졌다. *설치 성공 ≠ 동작 성공*이다. 이 실패는 프로젝트를 도입한 뒤가 아니라 **도입 결정 직전**에 발견할 때 비용이 가장 작다.
- **스모크 테스트 설계(제안)**: ① 도구의 핵심 기능 하나만 호출하는 10줄 이내 스크립트 ② 실제로 쓸 입력 형식(DataFrame 등)으로 호출 ③ 성공·실패를 한 줄로 출력해 CI나 정기 작업에 넣기 ④ 환경 정보(파이썬·핵심 라이브러리 버전)를 함께 출력해 실패 원인을 좁히기.
- **특히 필요한 경우**: 유지보수가 멈춘(archived) 도구, 최신 pandas·NumPy·protobuf 같은 기반 라이브러리와 엮이는 도구. 위 facets-overview가 그 예다([facets-overview 파이썬 패키지](#facets-overview-python-package)).
- **한계**: 기본 호출이 되어도 모든 기능이 되는 것은 아니다(NaN 입력 오류 같은 문제는 별도 케이스). 스모크 테스트는 *입장권*이지 완전한 검증이 아니다.

## 그림으로 보기
```mermaid
flowchart LR
  D["도입 후보 도구"] --> I["pip install"]
  I --> S["스모크 테스트: 핵심 호출 1회"]
  S -->|"PASS"| G["도입 검토 계속"]
  S -->|"FAIL"| X["대체 도구·우회·버전 고정 검토"]
```
```mermaid
flowchart TD
  A["문서에서 된다고 함"] -.->|"보장 아님"| R["내 환경에서 된다"]
  B["스모크 테스트 PASS"] --> R
```

## 예시
```python
import sys, pandas as pd
def check(name, fn):
    try: fn(); print(f"PASS  {name}")
    except Exception as e: print(f"FAIL  {name}: {type(e).__name__}: {str(e)[:70]}")
print("python", sys.version.split()[0], "pandas", pd.__version__)
check("scikit-learn 기본 적합", lambda: __import__("sklearn.linear_model", fromlist=["x"]).LinearRegression().fit([[1],[2]], [1, 2]))
```

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 스모크 테스트 | 가장 작은 기본 동작 확인 |
| 단위 테스트 | 함수별 정확성 확인 |
| 통합 테스트 | 여러 구성요소의 연동 확인 |
| [archived 도구 위험](#archived-tool-risk) | 스모크 테스트가 특히 필요한 대상 |

## 더 읽을거리
- 이번 글은 외부 문서를 열지 않고 직접 실행 결과로 작성했다. 도구별 호환 정보는 해당 저장소의 이슈·릴리스 노트를 함께 확인하라.
