# 부동소수 허용 오차

> 소수(부동소수점) 값을 비교할 때 "완전히 같음" 대신 반올림 자릿수나 허용 오차 안이면 같다고 보는 규칙. 학습·서빙 특징 비교에서 가짜 불일치를 줄인다.

## 쉽게 말하면
두 사람이 각자 저울로 같은 사과를 재면 120.0003g과 120.0001g처럼 아주 조금 다를 수 있다. "무게가 다르다!"고 따지기보다 "소수점 둘째 자리까지 같으면 같은 무게"라고 약속하면 쓸데없는 다툼이 사라진다.

## 자세히
- **왜 어긋나나**: 컴퓨터는 소수를 이진수로 근사해 저장한다. Python 공식 튜토리얼 예: `0.1 + 0.1 + 0.1 == 0.3`은 `False`다. 0.1은 실제로는 `3602879701896397 / 2**55`에 가까운 값으로 저장되며, 이는 Python 버그가 아니라 이진 부동소수점(IEEE 754)의 성질이다. 계산 순서·언어·하드웨어가 다르면(오프라인 배치 vs 온라인 서버) 마지막 자릿수가 달라질 수 있다(마지막 문장은 일반 설명).
- **방법 1: 반올림 후 비교** — TFDV `DetectFeatureSkew`의 `float_round_ndigits`는 소수점 아래 몇 자리까지 반올림한 뒤 비교한다. 단순하지만 `0.12345`와 `0.12344`처럼 반올림 경계에서 갈라지는 경우가 있다(일반적 한계).
- **방법 2: 허용 오차 비교** — `math.isclose`나 `numpy.isclose`는 `|a−b| <= atol + rtol×|b|`로 판단한다. NumPy 기본값은 `rtol=1e-05`, `atol=1e-08`이고, 이 식은 대칭이 아니다(b가 기준값). 기본 `atol`은 값이 1보다 작을 때 부적절할 수 있다: `np.isclose(1e-9, 2e-9)`가 `True`가 된다(NumPy 문서 2026-12 열람).
- **허용 오차 정하기**: 특징 단위와 모델 민감도로 정한다. 금액(원)은 정수 단위, 비율은 1e-6 정도처럼 특징별로 다르게 잡고, 모델 출력이 바뀌는지로 검증한다(일반 실무 판단). 정확한 십진 계산이 필요하면 `decimal`을 쓴다.
- **NaN·무한대**: NaN은 기본으로 서로 다르다고 나온다(`equal_nan=False`). 결측을 NaN으로 표현하는 특징은 `equal_nan=True` 같은 정책을 명시한다.
- **너무 넓게 잡으면**: 진짜 skew(예: 단위 변환 오류 0.1%)를 허용 오차가 가릴 수 있으므로 오차 상한을 문서화하고 주기적으로 점검한다.

## 그림으로 보기
```mermaid
flowchart TD
A["서빙 특징 값 a"] --> C{"비교 방식"}
B["오프라인 특징 값 b"] --> C
C -->|"반올림"| D["각각 n자리 반올림 후 같음 판정"]
C -->|"허용 오차"| E["절대차가 atol+rtol×기준값 이하"]
D --> F["일치"]
E --> F
C -->|"둘 다 아님"| G["불일치 skew 후보"]
```

## 예시
- 연체율 특징이 서빙 `0.1234500001`, 오프라인 `0.12345`: `float_round_ndigits=6`이면 일치. 값이 `0.0000001` 근처인 특징은 `atol=1e-8` 기본값이 너무 넓은지 확인한다.
```python
import math
math.isclose(0.1+0.1+0.1, 0.3)           # True
math.isclose(1e-9, 2e-9, abs_tol=0)       # False (상대 오차 기준)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 반올림 비교 | 자릿수를 맞춰 같은지 봄, 경계에서 갈릴 수 있음 |
| 허용 오차 비교 | 차이의 크기를 기준으로 판단 |
| [skew 비교용 식별자 설계](#skew-join-identifier-design) | 무엇끼리 짝지을지 정함 |
| [skew 임계값 조정](#skew-threshold-tuning) | 불일치 비율을 몇 %부터 경보할지 정함 |

## 더 읽을거리
- [Python Tutorial: Floating-Point Arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html) — 0.1이 정확히 저장되지 않는 이유와 비교 방법
- [numpy.isclose](https://numpy.org/doc/stable/reference/generated/numpy.isclose.html) — rtol·atol 식, 비대칭성, 0 근처 주의
- [TFDV DetectFeatureSkew](https://www.tensorflow.org/tfx/data_validation/api_docs/python/tfdv/DetectFeatureSkew) — `float_round_ndigits` 옵션
