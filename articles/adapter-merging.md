# 어댑터 합치기

> 서로 다른 작업으로 학습한 **여러 LoRA 어댑터를 추가 학습 없이 하나로 합성**하는 방법. 같은 베이스 모델에서 나온 어댑터들을 **가중치를 주어 합치면** 한 모델이 여러 능력(예: 지시 따르기+SQL+광고 문구)을 갖게 된다. PEFT는 `add_weighted_adapter()`로 지원한다.

## 쉽게 말하면
**요리 비법 소스를 섞는** 일이다. 매운 소스(작업 A), 달콤한 소스(작업 B)를 비율을 정해 섞으면 새 소스가 된다. 그러나 맛이 서로 부딪히는 재료(충돌하는 가중치)가 있으면 어느 쪽도 제 맛을 못 내므로, 불필요한 재료를 덜어내고(TIES·DARE) 섞는 요령이 필요하다.

## 자세히
(Hugging Face PEFT *Model merging* 가이드, 직접 읽음)
- **왜 합치나**: 작업마다 모델을 따로 학습하면 **비용·저장 공간**이 크고, 멀티태스크 학습은 학습이 비싸고 데이터셋 설계가 어렵다. **모델 병합**은 여러 모델의 능력을 **추가 학습 없이** 하나로 합친다.
- **방법**: PEFT는 선형·SVD 결합 등을 제공하며, 이 가이드는 LoRA 어댑터에서 **중복 매개변수를 제거**해 더 효율적인 두 방법을 다룬다.
  - **TIES**(TrIm, Elect, and Merge): ① 중복 매개변수를 **잘라 내고(trim)** ② 부호가 충돌하면 **합의된 부호를 선택(elect)** ③ 합의 부호와 같은 값들을 **평균(merge)**. 중복·부호 충돌 값이 병합 모델 성능을 떨어뜨릴 수 있다는 점을 고려한다.
  - **DARE**(Drop And REscale): 드롭률에 따라 매개변수를 **무작위로 버리고 남은 값을 재조정**해 간섭을 줄인다. TIES 같은 다른 병합의 **준비 단계**로 쓰인다.
- **사용법**: `model.add_weighted_adapter(adapters, weights, adapter_name, combination_type="ties", density=0.2)`. `density`는 각 모델에서 **유지할 가중치의 비율**, `combination_type`이 병합 방식(`ties`, `dare_ties` 등). 합친 뒤 `model.set_adapter("merge")`로 활성화한다. 문서 예는 TinyLlama 1.1B에 `norobots`(지시), `sql`, `adcopy`(광고 문구) 어댑터를 합쳐 한 모델로 세 작업을 수행.
- **가중치 요령(문서)**: **1.0보다 큰 가중치가 스케일을 보존해 대체로 더 좋은 결과**를 내며, 시작 기본값은 모두 `1.0`이다. 예: TIES `weights=[2.0, 1.0, 1.0]`, DARE `weights=[2.0, 0.3, 0.7]`.
- **주의(문서)**: 완전히 미세조정한 모델을 TIES로 합칠 때는 각 모델이 임베딩 층에 **같은 위치에 특수 토큰**을 추가했는지 확인(`resize_token_embeddings`). **같은 베이스 모델에서 학습한 LoRA 어댑터끼리만** 합치면 이 문제는 없다. (IA)³ 어댑터는 **선형 병합**만 가능(`combination_type` 없음)하며 가중치 합을 1.0으로 권한다.
- **평가(해석)**: 합친 모델은 **작업별 성능을 각각 재측정**한다. 한 작업이 떨어지면 가중치·density를 조정한다.

## 그림으로 보기
```mermaid
flowchart LR
    A1["어댑터 A: 지시"] --> M["add_weighted_adapter<br/>TIES/DARE, 가중치"]
    A2["어댑터 B: SQL"] --> M
    A3["어댑터 C: 광고 문구"] --> M
    M --> N["합친 어댑터 merge"] --> U["한 모델이 세 작업 수행"]
```
```mermaid
flowchart TD
    T["TIES"] --> T1["trim → elect 부호 → merge 평균"]
    D["DARE"] --> D1["무작위 drop + 재조정 → 간섭 감소"]
```

## 예시
```python
adapters = ["norobots", "adcopy", "sql"]
weights = [2.0, 1.0, 1.0]
model.add_weighted_adapter(adapters, weights, "merge", combination_type="ties", density=0.2)
model.set_adapter("merge")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [LoRA](#lora) | 어댑터 학습 기법. 합치기는 학습된 어댑터를 결합 |
| 멀티태스크 학습 | 여러 작업을 한꺼번에 학습(비쌈). 합치기는 학습 없이 결합 |
| 어댑터 교체 | 작업마다 어댑터를 바꿔 끼움. 합치기는 하나로 통합 |
| 모델 앙상블 | 여러 모델을 모두 실행해 결합. 합치기는 하나의 모델로 |

## 더 읽을거리
- [PEFT: Model merging](https://huggingface.co/docs/peft/developer_guides/model_merging) — TIES·DARE·`add_weighted_adapter`·가중치 요령(직접 읽음).
