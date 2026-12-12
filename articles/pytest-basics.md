# pytest 기초

> pytest는 파이썬에서 테스트를 **가장 적은 코드로** 쓰고 돌리는 도구다. `test_`로 시작하는 함수에 평범한 `assert` 문을 쓰면 되고, 실패하면 중간값까지 보여 준다. AI가 쓴 코드를 믿어도 되는지 확인하는 가장 빠른 방법이기도 하다.

## 쉽게 말하면
받아쓰기 시험지와 채점기를 한 번에 주는 도구다. 정답("이 함수에 3을 넣으면 6이 나와야 해")을 한 줄로 적어 두면 코드를 고칠 때마다 한 번에 채점해 준다.

## 자세히
pytest 공식 문서(Getting started, 열어 확인):
- **설치**: 가상환경에서 `pip install -U pytest`(uv라면 `uv add --dev pytest`). `pytest --version`으로 확인.
- **테스트 작성**: `test_`로 시작하는 함수와 일반 `assert`. 실패 시 중간값을 보여 줘서 JUnit식 assert 메서드가 필요 없다.
- **실행**: `pytest`(현재 폴더와 하위 폴더 전체), `-q`는 간략 출력.
- **발견 규칙**: `test_*.py` 또는 `*_test.py` 파일을 수집한다.
- **예외 검증**: `with pytest.raises(SystemExit):` 블록으로 예외가 발생하는지 확인.
- **클래스로 묶기**: 이름이 `Test`로 시작하는 클래스(상속 불필요). 테스트마다 별도 인스턴스가 만들어지지만 클래스 수준 속성은 공유된다.
- **fixture**: `tmp_path`를 테스트 인자에 쓰면 테스트별 임시 폴더를 준다. `pytest --fixtures`로 목록 확인.
- **AI와 함께 쓸 때(일반 지식)**: 에이전트에게 "테스트를 먼저 쓰고 pytest 출력 전문을 붙이라"고 요구하면 "됐다"는 말이 아니라 **실행 결과**로 확인할 수 있다([검증 증거 요구](#verification-evidence)).

## 그림으로 보기
```mermaid
flowchart LR
  F["test_*.py 파일"] --> D["pytest가 발견"]
  D --> R["test_ 함수 실행"]
  R --> A{"assert 통과?"}
  A -- 예 --> P["통과 .."]
  A -- 아니오 --> X["실패 + 중간값 표시"]
```
```mermaid
flowchart TD
  T["테스트 파일"] --> T1["함수: assert"]
  T --> T2["pytest.raises: 예외 확인"]
  T --> T3["tmp_path: 임시 폴더"]
```

## 예시
```python
# test_calc.py
import pytest
from calc import discount

def test_no_discount_under_100k():
    assert discount(50000) == 50000

def test_ten_percent_over_100k():
    assert discount(200000) == 180000

def test_negative_raises():
    with pytest.raises(ValueError):
        discount(-1)
```
실행: `pytest -q` → 통과·실패 개수와 실패한 assert의 값이 표시된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pytest | 간단한 assert 기반 파이썬 테스트 도구 |
| unittest | 파이썬 표준 라이브러리(클래스·assert 메서드 기반) |
| [TDD](#tdd) | 테스트를 먼저 쓰는 개발 방식 |
| [테스트 목록 먼저](#test-list-first) | pytest 함수로 옮기기 전의 계획 |

## 더 읽을거리
- [pytest — Getting started](https://docs.pytest.org/en/stable/getting-started.html) — 설치·assert·fixture(열어 확인)
