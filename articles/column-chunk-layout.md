# 컬럼 청크 저장 구조

> Parquet 파일은 행을 여러 **행 그룹(row group)** 으로 나누고, 각 행 그룹 안에서 **열마다 따로 한 덩어리(컬럼 청크)** 로 저장한다. 파일 끝의 메타데이터가 각 덩어리의 위치·크기·min/max를 알려 주므로 필요한 열의 덩어리만 읽을 수 있다.

## 쉽게 말하면
책을 "쪽별"로 제본하는 대신 "항목별 서랍"에 나눠 담은 모양이다. 서랍 겉면 라벨(메타데이터)에 서랍 위치와 크기, 안에 든 값의 최솟값·최댓값이 적혀 있다. 필요한 항목의 서랍만 열면 된다.

## 자세히
(이 루틴이 pyarrow 26.0.1로 Parquet 파일의 메타데이터를 직접 열어 읽었다. 파일: 200만 행×3열(`id` 정수, `ts` 정렬된 정수, `v` 무작위 소수), 행 그룹 크기 10만 행, snappy 압축. 구조에 대한 문서 설명은 Apache Parquet의 Page Index 문서를 직접 읽은 내용을 따랐다.)
- **파일 요약(메타데이터)**: 행 200만, **행 그룹 20개**, 열 3개, `created_by`는 `parquet-cpp-arrow version 26.0.1`.
- **첫 행 그룹의 컬럼 청크(직접 출력)**

| 열 | 데이터 페이지 시작 오프셋 | 압축 크기 | 비압축 크기 | 인코딩 | min / max |
|---|---|---|---|---|---|
| `id` | 400,230 | 603,346 | 1,003,110 | PLAIN, RLE, RLE_DICTIONARY | 0 / 99,999 |
| `ts` | 776,421 | 340,694 | 536,445 | PLAIN, RLE, RLE_DICTIONARY | 0 / 49,958 |
| `v` | 1,744,106 | 1,003,182 | 1,003,110 | PLAIN, RLE, RLE_DICTIONARY | 1.3e-05 / 0.99998 |

  행 그룹 0의 세 열 압축 크기 합은 1,947,222바이트다. **`ts` 한 열만 읽으면 약 34만 바이트(17%)** 만 읽으면 된다.
- **읽는 법**
  1. 열마다 **시작 오프셋과 크기가 따로** 있어 파일의 해당 구간만 읽을 수 있다 — 열 가지치기의 기반이다.
  2. `v`(무작위 소수)는 압축 크기(1,003,182)가 비압축(1,003,110)과 거의 같아 **압축이 되지 않았다.** 정렬된 `ts`는 절반 남짓(63%)으로 줄었다. 값의 성질이 압축률을 정한다.
  3. 각 청크에 **min/max 통계**가 있어 조건에 안 맞는 행 그룹을 건너뛸 수 있다([min/max 범위 겹침](#min-max-range-overlap), [페이지 min/max](#parquet-page-min-max)). `ts`는 행 그룹마다 범위가 거의 안 겹친다(정렬 저장이므로).
  4. 행 그룹 20개는 **병렬 읽기·스킵의 단위**다([행 그룹 크기](#parquet-row-group-size)).
- **한계**: 한 파일·합성 데이터의 관찰이다. 오프셋과 크기는 파일마다 다르다. 페이지 단위 구조는 [Parquet 페이지 min/max](#parquet-page-min-max) 글에 있다.

## 그림으로 보기
```mermaid
flowchart TD
  F["Parquet 파일"] --> RG1["행 그룹 1"]
  F --> RG2["행 그룹 2"]
  F --> FT["푸터: 메타데이터"]
  RG1 --> CCa["컬럼 청크 id"]
  RG1 --> CCb["컬럼 청크 ts"]
  RG1 --> CCc["컬럼 청크 v"]
  FT -. 위치·크기·min/max .-> RG1
```
```mermaid
flowchart LR
  Q["ts만 필요"] --> M["푸터에서 ts 청크 위치 확인"]
  M --> R["그 구간만 읽기 약 17%"]
```

## 예시
```python
pf = pq.ParquetFile("sorted.pq")
rg = pf.metadata.row_group(0)
for j in range(rg.num_columns):
    c = rg.column(j)
    print(c.path_in_schema, c.data_page_offset, c.total_compressed_size)
```
- 교육 소재: 자기 Parquet 파일의 메타데이터를 출력해 열별 압축 비율을 계산해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 행 그룹 | 행을 묶은 큰 덩어리(병렬·스킵 단위) |
| 컬럼 청크 | 행 그룹 안에서 한 열의 덩어리 |
| 페이지 | 컬럼 청크 안의 더 작은 단위 |
| [열 가지치기](#column-pruning) | 필요한 컬럼 청크만 읽는 최적화 |

## 더 읽을거리
- [Parquet Page Index — parquet.apache.org](https://parquet.apache.org/docs/file-format/pageindex/) — 컬럼 청크·페이지 통계 구조(직접 읽음)
