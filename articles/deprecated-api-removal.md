# 폐기된 API의 제거

> 라이브러리는 함수를 바로 없애지 않고 **경고(Deprecation/FutureWarning)로 예고한 뒤, 다음 메이저 버전에서 실제로 제거한다.** 경고를 무시한 코드는 메이저 업그레이드 순간 갑자기 깨진다.

## 쉽게 말하면
건물에 "이 비상구는 내년에 폐쇄됩니다"라는 안내문이 1년 동안 붙어 있었다. 아무도 안 읽고 그 문으로 다니다가, 폐쇄 당일 갑자기 길이 막힌다. 안내문(경고)은 "아직 되지만 곧 안 된다"는 마지막 신호다.

## 자세히
(출처: pandas 3.0.0 릴리스 노트의 해당 부분을 열어 확인, 그리고 이 세션에서 pandas 2.3.3과 3.0.5로 같은 코드를 직접 실행. 2026-12-05. 릴리스 노트는 전체가 아니라 앞 약 200,000자까지 읽었다.)
- **pandas 3.0의 정책(릴리스 노트)**: 3단계 폐기 정책. 폐기는 `DeprecationWarning`으로 시작해, 다음 메이저 직전 마지막 마이너 릴리스에서 `FutureWarning`으로 바뀌고, 메이저 릴리스에서 **제거**된다. 노트 첫머리는 "이전 릴리스에서 폐기된 기능을 많이 제거했다. 먼저 pandas 2.3으로 올려 **경고 없이 동작하도록 만든 뒤** 3.0으로 올리라"고 권한다.
- **구체 사례**: 릴리스 노트에 `Removed Series.ravel`(GH 56053)이 있다. 이 세션에서 `facets-overview` 1.1.1을 돌리면 
  - pandas **2.3.3**: `FutureWarning: Series.ravel is deprecated. The underlying array is already 1D, so ravel is not necessary. Use to_numpy() ...` — 경고만 뜨고 **동작**.
  - pandas **3.0.5**: `AttributeError: 'Series' object has no attribute 'ravel'` — **실패**.
  - 즉 경고가 *정확히 이 실패를 예고*하고 있었다([의존성 상한 고정](#pin-upper-bound-dependency)).
- **왜 이렇게 되나**: 기반 라이브러리(pandas)는 계속 변하는데, 의존하는 도구(facets-overview, 보관된 저장소)가 갱신되지 않으면 폐기 호출이 그대로 남는다. 우리 코드뿐 아니라 *의존하는 도구 코드*도 경고를 낼 수 있다.
- **실무 지침(제안)**: ① 테스트를 `-W error::FutureWarning`(또는 `PYTHONWARNINGS=error`)으로 돌려 경고를 실패로 취급해 보기 ② 메이저 업그레이드 전에 직전 마이너(예: 2.3)에서 경고를 0으로 만들기 ③ 릴리스 노트의 "Removal of prior version deprecations" 절을 읽고 자기 코드·의존 도구를 검색 ④ 유지보수가 멈춘 도구는 상한 고정이나 교체를 계획([archived 도구](#archived-tool-risk)).

## 그림으로 보기
```mermaid
flowchart LR
  A["폐기 예고: DeprecationWarning"] --> B["마지막 마이너: FutureWarning"]
  B --> C["다음 메이저: 제거"]
  C --> D["경고 무시한 코드는 AttributeError"]
```
```mermaid
flowchart TD
  U["메이저 업그레이드 계획"] --> W["직전 마이너에서 경고 0 만들기"]
  W --> T["테스트 통과 확인"]
  T --> M["메이저로 업그레이드"]
```

## 예시
```bash
# 경고를 오류로: 폐기 예고를 미리 발견
python -W error::FutureWarning -m pytest
# pandas 3로 올리기 전, 2.3에서 경고가 없는지 확인
pip install "pandas==2.3.*" && python -W error::FutureWarning run_pipeline.py
```

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| DeprecationWarning | 폐기 예고 시작(개발자 대상) |
| FutureWarning | 사용자에게 보이는 마지막 경고 |
| 제거(removal) | 메이저 버전에서 실제로 사라짐 |
| [의존성 스모크 테스트](#dependency-smoke-test) | 제거 후 깨짐을 도입 전에 발견 |

## 더 읽을거리
- [pandas 3.0.0 릴리스 노트](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html) — 폐기 정책, `Series.ravel` 제거(열어 확인, 일부).
