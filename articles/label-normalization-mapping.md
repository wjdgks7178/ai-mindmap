# 라벨 정규화 매핑

> 라벨의 **정의(이름·정수 번호·별칭)를 한 곳에서만 만들고**, 학습·시험·서빙 모두가 그 정의를 거쳐 변환하도록 하는 방식이다. 모르는 라벨은 조용히 넘기지 않고 *오류로 멈춘다.*

## 쉽게 말하면
도서관에서 책 분류 코드표를 한 장만 두고 모든 사서가 그 표로만 분류하게 하는 것이다. 사서마다 "고양이/cat/Cat"을 제멋대로 적으면 같은 책이 서로 다른 칸에 꽂힌다. 표에 없는 새 분류가 나오면 임의로 적지 말고 일단 멈춰서 표를 고친다.

## 자세히
(출처: 이 세션에서 Python 표준 `enum`과 pandas로 직접 실행한 예시. 2026-12-05. 개념은 일반 데이터 엔지니어링 관행이며 외부 문서를 열어 대조하지는 않았다.)
- **정의 한 곳(실행)**: `class Label(IntEnum): CAT=0; DOG=1; BIRD=2`와 별칭 사전 `{"cat","고양이"→CAT, "dog","개"→DOG, "bird"→BIRD}`. 변환 함수는 입력을 `strip().lower()`한 뒤 사전을 찾는다.
- **결과(실행)**: `["Cat", " cat", "DOG", "개", "bird "]` → `[0, 0, 1, 1, 2]`. 대소문자·공백·한글 별칭이 모두 같은 번호로 모인다.
- **모르는 라벨은 오류**: `to_label("fish")` → `ValueError: unknown label: 'fish'`. 조용히 `-1`이나 `None`으로 넘기면 평가가 오염되므로 *실패를 크게* 만든다(제안).
- **형식 불일치 사고(실행)**: 학습 라벨이 문자열 `["cat","dog","cat"]`, 시험 라벨이 정수 `[0,1,0]`으로 저장돼 있을 때 값을 그냥 비교하면 일치율이 **0.0**이다. 같은 정의를 거치지 않았기 때문이다([라벨 형식 불일치](#label-format-mismatch)).
- **운영 규칙(제안)**: ① 정규화 함수와 라벨 정의를 *패키지 하나*로 두고 학습·평가·서빙이 같은 버전을 가져다 쓴다 ② 라벨 추가·변경은 이 파일만 고치고 변경 이력을 남긴다 ③ 변환 결과의 분포(건수)를 로그로 남긴다 ④ 새 별칭은 사람이 승인한다.
- **연결**: 변환 전후로 [라벨 어휘 비교](#label-vocabulary-check)를 실행하면 표기 차이와 진짜 새 클래스를 구분할 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  R["원본 라벨: Cat / ' cat' / 고양이"] --> N["정규화 함수 (strip·lower·별칭)"]
  N --> E["Label 열거형 (CAT=0)"]
  E --> T["학습"]
  E --> V["시험"]
  E --> S["서빙"]
```
```mermaid
flowchart TD
  U["별칭에 없는 라벨"] --> X["ValueError로 중단"]
  X --> H["사람이 검토 후 정의 수정"]
```

## 예시
```python
import enum
class Label(enum.IntEnum):
    CAT = 0; DOG = 1; BIRD = 2
ALIASES = {"cat": Label.CAT, "고양이": Label.CAT, "dog": Label.DOG, "개": Label.DOG, "bird": Label.BIRD}
def to_label(s):
    k = str(s).strip().lower()
    if k not in ALIASES:
        raise ValueError(f"unknown label: {s!r}")
    return ALIASES[k]
```

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 라벨 정규화 매핑 | 정의 한 곳, 변환 함수 공유 |
| 단순 `lower()` | 표기만 통일, 형식·정수 문제는 못 잡음 |
| [라벨 어휘 비교](#label-vocabulary-check) | 집합 차이를 점검 |
| [스키마 도메인](#schema-domain-update) | 허용 값을 파이프라인에서 검증 |

## 더 읽을거리
- [Python — enum](https://docs.python.org/3/library/enum.html) — IntEnum 정의(이번에는 문서를 열지 않고 표준 라이브러리를 직접 실행해 사용).
- 위 코드를 그대로 실행해 결과를 재현할 수 있다.
