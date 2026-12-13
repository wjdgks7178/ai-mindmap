# 새 범주와 모델 인코딩

> 데이터 검증에서 "새 범주 값은 정상"이라며 스키마에 추가했다면, **모델의 입력 인코더가 그 값을 처리할 수 있는지**도 같이 확인해야 한다. 스키마만 고치고 인코더를 그대로 두면 운영 중 오류나 조용한 오답이 난다.

## 쉽게 말하면
설문 보기에 "기타"를 새로 추가했는데 집계표 양식에는 칸이 없다면, 새 응답은 버려지거나 표가 깨진다. 보기(스키마)와 집계표(모델 입력)를 함께 고쳐야 한다.

## 자세히
(scikit-learn `OneHotEncoder` 공식 문서를 2026-12-13에 읽었다. 다른 인코더·딥러닝 임베딩은 동작이 다르다. 아래 "점검 순서"는 이 지도의 일반 원칙이다.)
- **원-핫 인코딩의 한계**: 학습 때 본 범주마다 열이 하나씩 생긴다. 나중에 처음 보는 값이 오면 해당 열이 없다.
- **`handle_unknown` 옵션(문서)**
  - `'error'`(기본): 변환 시 오류. 파이프라인이 멈춘다.
  - `'ignore'`: 그 특징의 원-핫 열이 **전부 0**이 된다. 조용히 통과하므로 "알 수 없음"과 "정상"이 구분되지 않는다.
  - `'infrequent_if_exist'`(버전 1.1에서 추가): 희소 범주 묶음 열이 있으면 거기로 보내고, 없으면 `'ignore'`처럼 동작한다.
  - `'warn'`(버전 1.6에서 추가): 경고를 낸 뒤 `'infrequent_if_exist'`처럼 동작한다.
- **희소 범주 묶기(문서)**: `min_frequency`(정수는 개수, 실수는 `min_frequency × n_samples` 미만이면 희소)나 `max_categories`(희소 묶음 열을 포함한 출력 열 수 상한)를 쓰면 드문 값이 마지막 열 하나로 합쳐진다. 문서 예: 값 a 5개·b 20개·c 10개·d 3개에 `max_categories=3`이면 a와 d가 한 열로 묶인다.
- **점검 순서(제안)**: ① 새 값을 스키마에 추가 ② 인코더가 이 값을 알 수 있나 확인 ③ 다시 학습해야 하나(새 열이 필요한가) 아니면 "기타/희소" 열로 충분한가 결정 ④ `'error'`로 둘지 `'ignore'`로 둘지 정하고 그 이유를 기록 ⑤ 운영에서 미지 값 비율을 모니터링.
- **주의**: `'ignore'`나 희소 묶음으로 두면 서버는 안 죽지만, 모델이 그 값에 대해 학습한 적이 없어 예측 품질이 보장되지 않는다. 비율이 커지면 재학습 신호다.

## 그림으로 보기
```mermaid
flowchart TD
  A["새 범주 값 도착"] --> B["스키마에 추가"]
  B --> C{"인코더가 아는 값?"}
  C -->|"예"| D["그대로 사용"]
  C -->|"아니오"| E{"정책 선택"}
  E --> F["error: 중단"]
  E --> G["ignore: 전부 0"]
  E --> H["희소 열로 묶기"]
  E --> I["재학습"]
```
```mermaid
flowchart LR
  S["스키마 변경"] --> M["모델 입력 점검"]
  M --> R["재학습 여부 결정"]
```

## 예시
```python
from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder(handle_unknown="infrequent_if_exist",
                    min_frequency=0.01, sparse_output=False)
enc.fit(train[["payment_type"]])
enc.transform([["Prcard"]])   # 처음 보는 값 → 희소 열 또는 전부 0
```
- 교육 소재: "새 보기를 추가할 때 같이 고칠 곳 목록"을 만들어 보기(스키마·인코더·대시보드·모니터링).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [스키마 고칠까 데이터 고칠까](#schema-vs-data-fix-decision) | 새 값을 받아들일지 판단. 이 글은 받아들인 뒤 모델 쪽 후속 작업 |
| [스키마 침식](#schema-erosion) | 확인 없이 넓히는 습관 |
| 결측값 처리 | 값이 없는 경우. 새 범주는 값은 있으나 학습에 없던 경우 |

## 더 읽을거리
- [OneHotEncoder (scikit-learn)](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html) — handle_unknown, min_frequency, max_categories(직접 읽음).
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마 도메인에 새 값을 추가하는 예.
