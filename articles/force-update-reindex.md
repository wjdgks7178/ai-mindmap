# force_update 재색인

> LangChain 색인 API의 `force_update` 옵션은 **레코드 관리자에 이미 있는 문서도 다시 색인**하게 한다. 같은 내용이라 건너뛰던 문서를 **새 임베딩으로 다시 만들어 넣고 싶을 때** 쓴다.

## 쉽게 말하면
평소에는 지문(해시)이 같으면 "이미 처리한 상자"라며 건너뛴다. 그런데 상자 안 물건은 그대로인데 **포장 방식(임베딩 모델)을 바꿨다면** 지문이 같아도 다시 포장해야 한다. force_update는 "지문이 같아도 이번엔 전부 다시 포장해"라는 스위치다.

## 자세히
(LangChain 코어 `index()` 참조 문서(v0.3)를 직접 읽었다.)
- **정의(참조 문서)**: `force_update`는 "레코드 관리자에 이미 있는 문서도 **강제로 갱신**한다. **업데이트된 임베딩으로 재색인할 때** 유용하다"이며 기본값은 `False`다.
- **왜 필요한가(해석)**: 레코드 관리자는 문서 내용 해시로 "변경 없음"을 판단해 재임베딩을 건너뛴다. 문서 내용이 같아도 **임베딩 모델이 바뀌면** 벡터는 달라져야 하므로 해시만으로는 변경을 알 수 없다. 이때 force_update로 건너뛰기를 끄고 전체를 다시 임베딩한다([임베딩 모델 교체](#embedding-model-churn)).
- **정리(cleanup) 모드(참조 문서 직접 읽음)**: `incremental`은 색인 중 본 소스 ID에 연결된 문서 중 **갱신되지 않은 것**을 지속적으로 정리하고, `full`은 이번 색인에서 로더가 **돌려주지 않은 모든 문서**를 색인이 끝난 뒤 삭제한다. `scoped_full`은 full과 비슷하나 **본 소스 ID에 연결된** 갱신되지 않은 문서만 지운다. 기본 `None`은 삭제하지 않는다. `source_id_key`는 문서의 원본 출처를 식별하는 키다.
- **배치 크기(참조 문서)**: `batch_size` 기본 100이며 "중복 작업을 피하려면 가능한 큰 배치 크기를 고르라"는 경고가 있다.
- **쓸 때 주의(일반 원칙)**: ① 전체 재임베딩이므로 **비용과 시간**이 크다. 서비스 중이면 새 색인에 채운 뒤 전환하는 편이 안전하다([별칭 원자 교체](#index-alias-swap)). ② 같은 키로 덮어쓰므로 중간에 실패하면 옛 벡터와 새 벡터가 섞일 수 있다. ③ 임베딩 모델 교체는 벡터 공간이 달라 **한 색인에 섞이면 안 되므로** force_update로 같은 색인에 덮어쓰는 방식은 질의 모델도 함께 바꿀 수 있을 때만 쓴다. ④ 모델 버전은 [벡터에 기록](#embedding-vector-model-tagging)해 섞임을 점검한다.

## 그림으로 보기
```mermaid
flowchart LR
  D["문서(내용 해시 동일)"] --> C{"force_update?"}
  C -->|"False"| S["건너뜀(이미 처리됨)"]
  C -->|"True"| R["새 임베딩으로 다시 색인"]
```
```mermaid
flowchart TD
  M["임베딩 모델 교체"] --> F["force_update=True로 전체 재색인"]
  F --> V["벡터 모델 버전 태그 확인"]
  V --> G["골든 쿼리로 품질 점검"]
```

## 예시
```python
index(
    docs, record_manager, vector_store,
    cleanup="incremental", source_id_key="source",
    force_update=True,        # 같은 내용이어도 새 임베딩으로 재색인
)
```
- 업무 장면: 임베딩 모델을 새 버전으로 바꾼 뒤 문서 내용은 그대로인데도 모든 문서를 다시 임베딩해야 하므로 force_update를 켠다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| force_update | 이미 있는 문서도 재색인 |
| cleanup | 없어진 문서를 색인에서 정리 |
| [해시 인코더 선택](#hash-encoder-choice) | 변경 판단 키 알고리즘(바꾸면 색인도 새로) |
| [멱등 upsert](#idempotent-upsert) | 같은 ID로 덮어쓰는 쓰기 방식 |

## 더 읽을거리
- [langchain_core.indexing.api.index (LangChain 참조)](https://reference.langchain.com/v0.3/python/core/indexing/langchain_core.indexing.api.index.html) — `force_update`·`cleanup`·`batch_size`(직접 읽음, v0.3).
