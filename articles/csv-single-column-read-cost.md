# CSV 한 열 읽기 비용

> CSV는 행 단위 텍스트라서 **한 열만 필요해도 모든 행의 모든 글자를 훑어 줄을 나눠야 한다.** 열 하나만 골라 읽어도 비용이 열 수만큼 줄지 않는다. 컬럼형 Parquet은 필요한 열의 덩어리만 읽는다.

## 쉽게 말하면
가로로 쓴 명단 종이에서 "나이" 칸만 모으려면 모든 줄을 처음부터 끝까지 읽으며 칸을 세어야 한다. 열별로 따로 묶어 둔 서류철이라면 "나이" 철만 꺼내면 된다. 앞의 것이 CSV, 뒤의 것이 Parquet이다.

## 자세히
(아래 수치는 이 루틴이 **직접 측정**했다. Python 3.13, **pyarrow 26.0.1**, 합성 데이터 100만 행×5열(`id`·`user_id`·`city`·`amount`·`note`), 클라우드 컨테이너 한 대, 5회 중 최솟값. 환경 하나·합성 데이터라 오차가 크고 다른 엔진·디스크에서는 달라진다.)
- **파일 크기**: CSV 37.4MB, Parquet(snappy) 19.9MB.
- **읽기 시간(초)**

| 작업 | 시간 |
|---|---|
| CSV 전체 열 | 0.036 |
| CSV `amount` 한 열(`include_columns`) | 0.022 |
| Parquet 전체 열 | 0.046 |
| Parquet `amount` 한 열(`columns=`) | 0.004 |
| CSV 전체 열(스레드 1개) | 0.106 |
| CSV `amount` 한 열(스레드 1개) | 0.067 |

- **읽을 점**
  1. CSV에서 열을 하나만 골라도 전체 열의 **약 60%**(0.022/0.036, 스레드 1개일 땐 63%) 시간이 든다 — 열이 5개인데 1/5이 되지 않는다. 줄 경계를 찾고 각 칸을 나누는 비용은 열 수와 무관하게 든다(해석).
  2. Parquet 한 열은 CSV 한 열의 약 **1/5** 수준(0.004 vs 0.022)이고 Parquet 전체 읽기와는 약 1/11이다.
  3. CSV 리더가 **다중 스레드**이면 전체 읽기에서는 오히려 Parquet(압축 해제·타입 변환 포함)과 비슷하거나 빠를 수 있다. 스레드를 1개로 제한하면 CSV가 3배 가까이 느려졌다. 즉 "CSV가 항상 느리다"가 아니라 **필요한 열이 적을수록 격차가 커진다.**
- **주의**: 데이터가 메모리 캐시에 있는 상태의 측정이다. 네트워크 저장소에서 읽으면 Parquet이 덜 읽는 이득(전송량)이 더 커질 수 있으나 이 글은 측정하지 않았다. 앞서 정리한 [CSV vs Parquet 실험](#csv-vs-parquet-experiment)의 수치(CSV 한 열 0.032초 vs Parquet 0.006초)와 방향이 같다. 파일 크기가 다르므로 절대값은 다르다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph CSV
    R1["행1: id,user,city,amount,note"] --> R2["행2 ..."] --> R3["행 N ..."]
  end
  Q["amount 한 열 필요"] --> CSV
  CSV --> X["모든 행을 훑어 칸 나누기"]
```
```mermaid
flowchart LR
  Q["amount 한 열 필요"] --> PQ["Parquet 푸터에서 위치 확인"]
  PQ --> C["amount 컬럼 덩어리만 읽기"]
```

## 예시
```python
import pyarrow.csv as pc, pyarrow.parquet as pq
pc.read_csv("d.csv", convert_options=pc.ConvertOptions(include_columns=["amount"]))
pq.read_table("d.pq", columns=["amount"])
```
- 교육 소재: 같은 표를 CSV·Parquet으로 저장하고 `columns=`를 바꿔 가며 시간을 재 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CSV 한 열 선택 | 읽은 뒤 버리는 열도 파싱은 한다 |
| [열 가지치기](#column-pruning) | 필요한 열의 저장 덩어리만 읽는 것(Parquet) |
| [CSV vs Parquet 실험](#csv-vs-parquet-experiment) | 크기·압축 비교 실험 |
| [Parquet 컬럼형 포맷](#parquet-columnar-format) | 열 단위 저장 구조 |

## 더 읽을거리
- [Parquet Page Index — parquet.apache.org](https://parquet.apache.org/docs/file-format/pageindex/) — 푸터 근처 별도 인덱스 구조(직접 읽음)
- 이 지도의 [CSV vs Parquet 실험](#csv-vs-parquet-experiment) — 같은 방식의 앞선 측정
