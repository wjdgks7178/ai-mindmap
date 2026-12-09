# 개방 포맷 내보내기

> 데이터를 특정 제품에만 묶인 형식이 아니라 Parquet·CSV 같은 널리 지원되는 개방 포맷으로 내보낼 수 있게 해 두는 것. 다른 시스템으로 옮기거나(이식성) 업체를 바꿀 때의 족쇄를 줄인다.

## 쉽게 말하면
책을 특정 회사 전용 전자책 기기에서만 읽을 수 있으면 기기를 바꿀 때 책을 잃는다. 표준 형식(EPUB·PDF)으로 내보낼 수 있으면 어디서든 읽는다. 데이터도 표준 형식으로 꺼낼 수 있어야 이전이 쉽다.

## 자세히
- **Parquet(Apache Parquet 공식 개요, 2026-12 열람)**: 열 단위로 저장하는 개방형 파일 형식으로 저장과 조회가 효율적이다. 대량의 복잡한 데이터를 잘 다루는 압축·인코딩 방식을 갖고 있고 parquet-java, C++, Go, Rust, DuckDB, cuDF 등 넓은 라이브러리·분석 도구 생태계가 있다. 공식 사양은 parquet-format 저장소에 있다. 이식성 측면의 장점은 이 지원 폭에서 짐작되는 것이며 문서가 직접 설명하지는 않는다.
- **직접 확인한 예**: `pyarrow`로 표를 `zstd` 압축 Parquet로 쓰고 다시 읽어 스키마(`id: int64`, `name: string`, `score: double`)와 행 수 3을 확인했다(아래 예시).
- **CSV와의 차이(일반 정리)**: CSV는 어디서나 열리고 사람이 읽을 수 있지만 자료형·널·인코딩·구분자 정보가 없어 읽는 쪽이 추측해야 하고, 큰 데이터에서 비효율적이다. Parquet는 스키마와 자료형을 파일에 담는다. JSON Lines는 반정형 로그에 쓰인다.
- **내보내기 설계(일반 정리)**: ① 스키마 문서화([스키마 매핑 문서](#schema-mapping-document)) ② 자료형·널·타임존 규칙을 명시 ③ 큰 표는 파티션별 파일 ④ 내보낸 파일의 행 수·체크섬 대조([행 해시 대조](#row-hash-reconciliation)) ⑤ 메타데이터(출처, 버전)를 함께 보관([AI 데이터셋 출처 카드](#ai-dataset-provenance-card)) ⑥ 정기적으로 실제로 내보내 보는 훈련.
- **AI 데이터에서**: 학습 데이터, 임베딩, 평가 세트를 Parquet로 보관하면 다른 학습 프레임워크·클라우드로 옮기기 쉽다. 벡터 색인처럼 제품 전용 형식은 원문과 임베딩을 개방 포맷으로 따로 보관해 두면 재구축할 수 있다([AI 색인 스냅샷 복원](#ai-index-snapshot-restore)).
- **한계**: 개방 포맷으로 내보내도 제품 고유 기능(권한, 계보, 인덱스)은 따라가지 않는다. 형식이 열려 있다는 것과 의미가 보존된다는 것은 별개이므로 검증이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
A["제품 A 내부 형식"] --> B["개방 포맷 Parquet·CSV"]
B --> C["제품 B로 가져오기"]
B --> D["분석 도구 DuckDB 등"]
B -.->|"행 수·체크섬 대조"| V["검증"]
```

## 예시
```python
import pyarrow as pa, pyarrow.parquet as pq
t = pa.table({"id": [1, 2, 3], "name": ["a", "b", None], "score": [0.5, 1.5, 2.5]})
pq.write_table(t, "export.parquet", compression="zstd")
print(pq.read_table("export.parquet").schema)   # id: int64, name: string, score: double
```
(이 환경에서 실행해 결과를 확인했다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 개방 포맷 | 명세가 공개되고 여러 도구가 지원 |
| 독점 포맷 | 특정 제품에서만 완전하게 열림 |
| Parquet | 열 기반, 스키마 포함, 대용량에 유리 |
| CSV | 단순·범용이나 자료형 정보 없음 |

## 더 읽을거리
- [Apache Parquet: Overview](https://parquet.apache.org/docs/overview/) — 열 기반 개방 파일 형식과 생태계
