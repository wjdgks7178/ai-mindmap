# 임베딩 차원의 트레이드오프

> 임베딩 벡터의 길이(차원 d)를 키우면 더 많은 정보를 담지만 저장·계산 비용이 늘고, 줄이면 가볍지만 정확도가 떨어질 수 있다. 추천 시스템에서는 서빙 비용과 정확도 사이의 균형점을 찾는다.

## 쉽게 말하면
사람을 소개할 때 항목 3개("키, 나이, 취미")로 말하면 짧지만 구분이 거칠다. 항목이 300개면 정밀하지만 외우고 비교하는 데 시간이 든다. 임베딩 차원은 이 "소개서 항목 수"다.

## 자세히
- 추천 행렬 분해에서 d는 사용자 수 m·항목 수 n보다 "훨씬 작게" 둔다(Google 행렬 분해 문서). 표 전체를 학습하는 대신 압축된 d차원 표현을 학습하는 것이 핵심이다.
- Google ML 단기 집중 과정: 실제 임베딩 공간의 d는 3보다 훨씬 크고 원 데이터 차원보다는 낮다. 단어 임베딩은 흔히 256·512·1024. 차원이 많을수록 더 많은 정보를 담을 수 있지만 개별 차원은 거의 해석되지 않는다. d를 정하지 않으면 모델이 조정할 수도 있다.
- **비용(직접 계산)**: float32(4바이트)로 항목 1,000만 개를 저장하면 d=64는 2.56GB, d=256은 10.24GB, d=1024는 40.96GB, d=3072는 122.88GB. 메모리·색인·네트워크 비용이 d에 거의 비례한다.
- **줄여도 되는 경우**: OpenAI 발표(2024년 1월)에 따르면 text-embedding-3 모델은 Matryoshka 방식으로 학습되어 `dimensions` 파라미터로 뒤쪽을 잘라 낼 수 있다. text-embedding-3-large는 최대 3072차원이고, 256차원으로 줄여도 MTEB에서 줄이지 않은 ada-002(1536차원)를 앞선다고 한다(OpenAI 주장). MTEB 평균은 ada-002 61.0%, 3-small 62.3%, 3-large 64.6%.
- 추천 모델에서 d를 정하는 방법(해석): 후보 값(32·64·128·256)으로 오프라인 지표와 서빙 지연을 같이 그려 "더 키워도 지표가 거의 안 오르는 지점"을 고른다. 데이터가 적은데 d가 크면 과적합하기 쉽다.

## 그림으로 보기
```mermaid
flowchart LR
    S["작은 d"] --> A["가볍고 빠름"]
    S --> B["표현력 부족"]
    L["큰 d"] --> C["표현력 높음"]
    L --> D["메모리·지연·과적합"]
```
```mermaid
flowchart TD
    T["후보 d 값 시험"] --> M["지표 + 지연 측정"]
    M --> K{"더 키워도 이득이 작은가?"}
    K -->|"예"| P["그 d 선택"]
    K -->|"아니오"| T
```

## 예시
항목 5천만 개 벡터 DB의 월 비용이 부담이면 1536차원을 512차원으로 줄여 저장량을 약 1/3로 만든다(1536→512). 줄인 뒤 상위 10개 추천 적중률이 얼마나 변했는지 비교해서 허용 범위면 채택한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 차원 d | 벡터 길이 |
| 은닉 크기 | 모델 내부 층 폭(보통 다른 값) |
| 양자화 | 숫자 정밀도를 낮춤(차원은 그대로) |
| [OpenAI dimensions 파라미터](#embedding-dimensions-parameter) | 잘라 쓰기 |

## 더 읽을거리
- [OpenAI: New embedding models and API updates](https://openai.com/index/new-embedding-models-and-api-updates/) — dimensions 파라미터와 MTEB 수치.
- [Google: Matrix factorization](https://developers.google.com/machine-learning/recommendation/collaborative/matrix) — d를 작게 두는 이유와 손실 함수.
- [Google: Embedding space](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) — 흔한 d 값과 정보 용량.
