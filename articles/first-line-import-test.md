# 첫 줄 import 시험

> 튜토리얼을 따라 하기 전에 **맨 위의 import와 아주 작은 호출 한 줄만 먼저 실행**해, 내 환경의 라이브러리 버전이 튜토리얼과 맞는지 일찍 확인하는 습관이다. 긴 코드를 다 입력한 뒤에야 에러를 만나는 것을 막는다.

## 쉽게 말하면
요리 레시피를 따라 하기 전에 "이 재료가 집에 있나, 가스불이 켜지나"만 먼저 확인하는 것이다. 1분의 확인이 30분의 헛수고를 막는다.

## 자세히
(pandas 2.0.0 릴리스 노트의 해당 항목을 직접 읽고, 글쓴이가 pandas 3.0.5로 직접 실행해 확인했다.)
- **전형적인 불일치 사례(직접 확인)**: 오래된 튜토리얼에서 흔한 `df.append(...)`를 실행하면 pandas 3.0.5에서 **`AttributeError: 'DataFrame' object has no attribute 'append'`**가 났다(`hasattr(pd.DataFrame, "append")`가 `False`). pandas **2.0.0(2023-04-03)** 릴리스 노트는 "폐기돼 있던 `Series.append()`, `DataFrame.append()`를 **제거했으니 `concat()`을 쓰라**"고 적는다. 대체 코드 `pd.concat([df, pd.DataFrame({"a":[2]})], ignore_index=True)`는 `[1, 2]`를 돌려줬다.
- **첫 줄 시험의 구성(제안)**: ① 버전 출력 `import pandas as pd; print(pd.__version__)` ② 튜토리얼이 **가장 먼저 쓰는 핵심 API 하나**를 빈 데이터로 호출 ③ 오류 없이 돌면 본 작업으로, 오류면 즉시 버전·문서 확인. 시험은 몇 초면 끝난다.
- **무엇을 확인하나**: import가 되는지(`ModuleNotFoundError`), 그 이름이 존재하는지(`ImportError`, `AttributeError`), 반환 형태가 튜토리얼과 같은지. 위 예시는 import는 성공하고 **메서드 호출에서** 터지므로 "import만"이 아니라 "**핵심 호출 한 줄**"까지 시험해야 한다.
- **불일치가 보이면(해석)**: ① 튜토리얼의 작성 시점·라이브러리 버전을 확인 ② 릴리스 노트에서 제거·변경 항목 검색 ③ 옛 버전을 [가상환경에 고정](#pin-library-version-venv)하거나 새 API로 코드를 바꾼다. 모델이 만들어 준 코드도 학습 시점 이후 바뀐 API 때문에 같은 식으로 깨질 수 있다([AI 생성 코드의 버전 드리프트](#ai-generated-code-version-drift)).
- **한계**: 첫 줄 시험이 통과해도 뒤쪽 코드에서 다른 불일치가 나올 수 있다. 조기 경보일 뿐 전체 보증은 아니다.

## 그림으로 보기
```mermaid
flowchart LR
  A["튜토리얼 시작 전"] --> B["버전 출력 + 핵심 호출 한 줄"]
  B --> C{"오류?"}
  C -->|"아니오"| D["본 작업 진행"]
  C -->|"예"| E["릴리스 노트 확인 → 버전 고정 또는 코드 수정"]
```
```mermaid
flowchart TD
  X["df.append(...)"] --> Y["pandas 2.0.0에서 제거(2023-04-03)"]
  Y --> Z["대체: pd.concat"]
```

## 예시
```python
import pandas as pd
print(pd.__version__)                       # 3.0.5
df = pd.DataFrame({"a": [1]})
df = pd.concat([df, pd.DataFrame({"a": [2]})], ignore_index=True)   # append 대신
```
- 업무 장면: 교육용 노트북을 배포하기 전에 첫 셀에 버전 출력과 핵심 API 호출을 넣어, 수강생 환경에서 불일치가 즉시 드러나게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 첫 줄 import 시험 | 시작 전에 핵심 호출 한 줄로 조기 점검 |
| 전체 테스트 | 모든 코드를 검증(시간이 오래 걸림) |
| [가상환경 버전 고정](#pin-library-version-venv) | 불일치를 피하는 해결 방법 |
| 릴리스 노트 확인 | 무엇이 바뀌었는지 원인 조사 |

## 더 읽을거리
- [What's new in pandas 2.0.0 (2023-04-03)](https://pandas.pydata.org/docs/whatsnew/v2.0.0.html) — `append` 제거와 `concat` 권장(직접 읽음, 앞 10만 자).
