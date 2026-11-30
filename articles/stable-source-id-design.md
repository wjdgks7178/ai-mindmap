# 안정적인 소스 ID 설계

> 색인 정리(cleanup)가 제대로 돌려면 소스 ID가 **원본이 바뀌어도, 파일 경로나 URL이 바뀌어도 같은 값으로 유지**되어야 한다. 소스 ID가 변하면 시스템은 같은 문서를 "새 문서"로 보고 옛 청크를 정리 대상으로 찾지 못해 중복·고아 청크가 남을 수 있다.

## 쉽게 말하면
도서관 책에 붙는 청구기호가 이사할 때마다 바뀌면, 개정판이 들어와도 옛 판이 같은 책인 줄 모르고 둘 다 꽂아 두게 된다. 청구기호는 책장이 바뀌어도 책 자체를 가리켜야 한다.

## 자세히
LangChain `langchain_core/indexing/api.py`의 코드와 docstring을 직접 읽고, 동작에서 추론한 점은 "해석"으로 표시했다.
- **소스 ID의 지정**: `source_id_key`는 메타데이터 키 이름(문자열) 또는 `Document → str` 함수다. 문자열이면 `doc.metadata[키]`를 쓴다. `incremental`·`scoped_full`에서는 필수이고 소스 ID가 `None`이면 오류가 난다.
- **문서 키(uid)와의 구분**: 각 청크의 고유 ID는 **본문 해시와 메타데이터 해시를 합친 값**으로 만든다(`key_encoder` 기본 sha1, sha256·sha512·blake2b 선택 가능, 함수도 가능). 본문이나 **메타데이터가 달라지면 uid도 달라져** 새 청크로 취급된다. 소스 ID는 "같은 원본에서 나온 청크들"을 묶는 그룹 키이고, uid는 개별 청크의 내용 지문이다.
- **해석: 소스 ID가 바뀌면 생기는 일**
  - 파일을 `docs/a.md`에서 `docs/guide/a.md`로 옮기고 소스 ID를 경로로 썼다면, 새 색인에서는 새 소스 ID의 청크들이 만들어진다. 옛 소스 ID는 이번 실행에서 더 이상 보이지 않으므로 `incremental`/`scoped_full`은 그 그룹을 정리 대상으로 삼지 않아 **옛 청크가 남는다**. `full`만 "이번에 반환되지 않은 모든 문서"를 지우므로 정리된다.
  - 반대로 소스 ID는 같은데 내용이 바뀌면 같은 그룹의 옛 청크가 정상적으로 정리된다.
- **메타데이터 해시의 부작용(해석)**: 메타데이터에 조회 시각·임시 경로 같은 **자주 변하는 값**이 있으면 본문이 같아도 uid가 매번 달라져 재색인(재임베딩)된다. 안정적이어야 하는 값만 메타데이터에 두거나, 필요하면 `key_encoder` 함수로 내용 지문을 직접 정의한다. 키 인코더를 바꾸면 인덱스도 새로 만들어야 중복이 생기지 않는다(docstring 경고).
- **설계 원칙(제안)**
  1. 소스 ID는 **원본 문서 단위**의 영구 식별자(DB 기본키, 문서 관리 시스템 ID, 정규화한 영구 URL)로 한다. 이름·경로·폴더 이동에 영향받지 않게.
  2. 청크 번호나 해시를 소스 ID에 넣지 않는다(그건 uid의 몫).
  3. 경로가 유일한 식별자라면 이동 이력을 매핑 테이블로 관리하거나, 이동 시 이전 ID를 명시적으로 삭제한다.
  4. 정기적으로 `full` 모드 전체 재색인으로 고아 청크를 청소한다(로더가 전체를 반환할 때만).

## 그림으로 보기
```mermaid
flowchart TD
  A["문서: 경로 docs/a.md = 소스 ID"] --> M["파일 이동: docs/guide/a.md"]
  M --> N["새 소스 ID로 청크 색인"]
  N --> O["옛 소스 ID는 이번에 안 보임"]
  O --> X["incremental은 옛 청크 정리 못 함 → 고아 청크"]
```
```mermaid
flowchart LR
  G["안정 ID: 문서 DB 키"] --> S["경로가 바뀌어도 같은 그룹"]
  S --> C["내용이 바뀌면 옛 청크 정상 정리"]
```

## 예시
```python
def source_id(doc):
    # 파일 경로 대신 문서 관리 시스템의 영구 ID를 사용
    return doc.metadata["doc_uuid"]

index(chunks, record_manager, vector_store,
      cleanup="incremental", source_id_key=source_id, batch_size=1000)
```
- 사내 위키: 페이지 제목이 바뀌어도 변하지 않는 페이지 ID를 소스 ID로 쓴다.
- 교육 활용: 파일을 이동한 뒤 색인을 두 번 돌려 청크 수 변화를 관찰하게 하고, 소스 ID를 경로에서 영구 ID로 바꿔 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 소스 ID | 같은 원본의 청크를 묶는 그룹 키(정리 단위) |
| 문서 uid(해시) | 본문+메타데이터 내용 지문(개별 청크) |
| [소스 ID 키](#source-id-key) | 소스 ID를 지정하는 매개변수 |
| `key_encoder` | uid를 만드는 해시 방식(변경 시 재색인 필요) |

## 더 읽을거리
- [LangChain `indexing/api.py` 소스](https://github.com/langchain-ai/langchain/blob/master/libs/core/langchain_core/indexing/api.py) — `source_id_key` 처리와 해시 계산(직접 읽음).
