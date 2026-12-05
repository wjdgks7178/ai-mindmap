# 의존성 상한 고정

> 유지보수가 멈춘 도구가 최신 라이브러리와 충돌할 때, **충돌을 일으키는 라이브러리의 버전 상한을 걸어(`pandas<3`) 격리 환경에서 동작하는 조합을 만든다.** 도구를 못 고칠 때 쓰는 현실적인 우회책이지만, 상한을 건 만큼 최신 기능·보안 패치와 멀어진다.

## 쉽게 말하면
낡은 프린터 드라이버가 새 컴퓨터 운영체제와 맞지 않으면, 드라이버를 고치는 대신 *그 프린터 전용으로 옛 운영체제 가상 머신*을 두는 것과 비슷하다. 프린터는 되살아나지만, 그 가상 머신은 따로 관리해야 한다.

## 자세히
(출처: 이 세션에서 직접 실행한 결과, 2026-12-05. 환경: Python 3.13.18. 두 환경을 비교했고 코드는 같다.)
- **문제 상황**: `facets-overview` 1.1.1을 pandas 3.0.5 환경에서 쓰면 DataFrame 입력이 `AttributeError: 'Series' object has no attribute 'ravel'`로 실패했다([facets-overview 파이썬 패키지](#facets-overview-python-package)).
- **격리 환경(venv)에서 상한 고정(실행)**: `python -m venv venv_p2` 후 `pip install "pandas<3" numpy facets-overview`. 설치된 조합: pandas **2.3.3**, numpy 2.5.5, protobuf 7.36.2.
- **결과(실행)**:

| 환경 | DataFrame 입력 | NaN 포함 열 |
|---|---|---|
| pandas 3.0.5 | FAIL (`ravel` 오류) | (DataFrame에서 이미 실패. numpy dict 우회로는 NaN에서 `ValueError: Value out of range: -98`) |
| pandas 2.3.3 (`pandas<3`) | **PASS**, 특성 `['age','city']` 생성 | **PASS** |

  - pandas 2.3.3에서는 `FutureWarning: Series.ravel is deprecated`가 뜨지만 동작한다. 즉 **이 도구는 폐기 예고된 호출에 의존하다가 pandas 3에서 제거되자 깨졌다**(경고의 내용과 두 환경의 차이로 보아 그렇다고 추정).
  - NaN 오류도 pandas 2 환경에서는 나타나지 않았다. 앞에서 본 NaN 실패는 우회 입력 방식이나 pandas 3 쪽 영향일 가능성이 높다(원인은 끝까지 추적하지 않았다).
- **상한 고정 요령(제안)**: ① 도구 전용 가상환경을 만든다(프로젝트 전체에 상한을 걸지 않는다) ② 요구 파일에 `pandas<3`처럼 *이유와 날짜를 주석*으로 남긴다 ③ 실패하던 스모크 테스트를 통과하는지 확인한다([의존성 스모크 테스트](#dependency-smoke-test)) ④ 상한 해제 조건(도구 갱신·대체 도구 도입)을 정해 둔다.
- **대가**: 그 환경에서는 pandas 3의 개선·보안 수정을 못 쓰고, 다른 패키지가 pandas 3을 요구하면 충돌한다. 상한 고정은 *임시 방편*이다.

## 그림으로 보기
```mermaid
flowchart TD
  F["도구가 최신 pandas에서 실패"] --> Q{"도구를 고칠 수 있나?"}
  Q -->|"아니오 (archived)"| P["전용 venv + pandas<3"]
  P --> T["스모크 테스트 PASS 확인"]
  Q -->|"예"| FX["도구 수정·교체"]
```
```mermaid
flowchart LR
  A["pandas 3.0.5"] -->|"FAIL"| X["facets-overview"]
  B["pandas 2.3.3"] -->|"PASS (경고만)"| X
```

## 예시
```bash
python -m venv .venv-facets && source .venv-facets/bin/activate
# facets-overview는 pandas 3에서 Series.ravel 오류 (2026-12 확인) → pandas<3 고정
pip install "pandas<3" facets-overview
python smoke_facets.py     # 통과 확인
```

## 헷갈리는 것과 비교
| 방법 | 설명 | 위험 |
|---|---|---|
| 상한 고정 | 문제 라이브러리 버전을 낮춤 | 최신 기능·보안과 멀어짐 |
| 입력 우회(numpy dict) | 도구의 입력 방식을 바꿈 | 다른 오류(NaN)가 남을 수 있음 |
| 도구 교체 | 유지되는 대체 도구 사용 | 이전 비용 |
| [버전 고정 전략](#version-pinning-strategy) | 동작하는 조합을 잠가 두기 | |

## 더 읽을거리
- 이번 글은 외부 문서를 열지 않고 두 환경(pandas 3.0.5, 2.3.3)에서 같은 코드를 직접 실행한 결과로 작성했다. `Series.ravel` 폐기 안내는 해당 실행의 `FutureWarning` 메시지에서 확인했다.
