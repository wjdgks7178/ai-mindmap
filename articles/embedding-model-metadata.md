# 임베딩 모델 메타데이터

> 저장된 각 벡터(또는 인덱스)에 **어떤 모델·버전·차원·전처리로 만들었는지**를 함께 기록해 두는 관행. 모델을 바꾸거나 문제가 생겼을 때 어떤 벡터가 어디서 왔는지 알 수 있게 한다.

## 쉽게 말하면
음식에 "제조일·원재료·공장" 라벨을 붙이는 것과 같다. 라벨이 없으면 문제가 터졌을 때 어느 상자부터 회수해야 할지 알 수 없다.

## 자세히
(OpenAI 임베딩 가이드와 AWS OpenSearch 모델 교체 글 직접 확인 2026-12. 두 자료 모두 메타데이터 필드를 규정하지는 않으며, 필드 목록은 이 지도의 제안이다.)
- **왜 필요한가**: 서로 다른 모델의 벡터는 같은 공간에 있지 않아 섞으면 검색이 깨진다(OpenSearch 글: 서로 다른 모델 벡터 혼용 불가, `dimension`은 제자리 변경 불가). OpenAI 가이드도 질의에 **색인 때와 같은 모델**을 써야 한다는 맥락을 전제한다. 벡터에 출처가 적혀 있지 않으면 혼합 상태를 발견하기 어렵다.
- **기록할 필드(제안)**:
  1. `embedding_model`(예: `text-embedding-3-large`) 과 가능하면 모델 날짜·버전
  2. `dimensions`(실제 저장 차원, 축소했다면 그 값)
  3. `normalized`(길이 1로 정규화했는지, [재정규화](#vector-renormalization))
  4. 전처리 버전(청킹 규칙, 접두사/지시문, 언어 처리)
  5. 생성 일시와 원문 해시(원문이 바뀌었는지 판단)
  6. 소스 문서 ID·청크 ID
- **이름 규칙**: 인덱스·파이프라인 이름에 버전을 넣는 관행(예: `docs_v2`)이 흔하다(AWS 글은 이를 규정하지 않음). 별칭이 현재 버전을 가리키게 한다([점진적 재색인](#incremental-reindexing)).
- **활용**: ① 혼합 모델 탐지(쿼리 때 모델 ID 불일치 경고) ② 재임베딩 대상 선별(`embedding_model != 현재`) ③ 롤백·감사 ④ 품질 문제 원인 추적(특정 전처리 버전의 청크만 성능이 나쁨 등).
- **주의**: 메타데이터를 벡터와 같은 레코드에 두면 갱신이 쉽지만 필터링 비용이 들 수 있다. 개인정보가 원문 해시에 간접적으로 담기지 않게 주의.

## 그림으로 보기
```mermaid
flowchart LR
  D["문서 청크"] --> E["임베딩 생성"]
  E --> V["벡터 저장"]
  E --> M["메타데이터 기록<br/>모델·차원·정규화·전처리·시각"]
  M --> Q["질의 시 모델 일치 확인"]
  M --> R["재임베딩 대상 선별"]
```

## 예시
```json
{"id":"c123","embedding_model":"text-embedding-3-large","dimensions":1024,
 "normalized":true,"chunker":"v3","embedded_at":"2026-12-25","src_hash":"a1b2.."}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 임베딩 메타데이터 | 벡터가 어떻게 만들어졌는지 기록 |
| 문서 메타데이터 | 작성자·날짜 등 원문 정보 |
| [임베딩 드리프트](#embedding-drift) | 모델·데이터가 바뀌며 벡터 호환성이 깨지는 문제 |
| 모델 레지스트리 | 모델 자체를 관리. 벡터별 기록과는 다름 |

## 더 읽을거리
- [OpenAI: Embeddings guide](https://developers.openai.com/api/docs/guides/embeddings) — 모델·차원·정규화(직접 읽음).
- [AWS Builder: Updating embedding models in OpenSearch](https://builder.aws.com/content/34l17SHJb0MNL1uErU8hyi6jCby/best-practices-for-updating-embedding-models-in-opensearch-indices) — 모델 혼용 불가·새 인덱스(직접 읽음).
