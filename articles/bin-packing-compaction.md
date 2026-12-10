# bin-packing 압축

> 작은 파일들을 묶어 **크기가 고른 큰 파일**로 합치는 OPTIMIZE의 기본 방식. 두 번 실행해도 두 번째는 아무 효과가 없다(멱등).

## 쉽게 말하면
여행 가방에 작은 물건을 흩어 두지 않고 비슷한 크기의 상자 몇 개에 나눠 담는 일이다. 상자 수(파일 수)가 줄어 꺼낼 때 빠르다.

## 자세히
(Databricks OPTIMIZE 문서를 직접 읽었다.)
- 작은 파일을 더 고르게 큰 파일로 합친다. 균등의 기준은 **저장 크기**이며 행 수가 같다는 뜻은 아니다.
- **멱등**: 같은 데이터에 두 번 실행하면 두 번째는 효과가 없다.
- 합치는 이유: 파일이 너무 많으면 메타데이터 처리와 열기 비용이 커진다.
- 일부 범위만 하려면 [WHERE 조건](#optimize-where-partition-predicate).
- 문서 페이지에서 목표 파일 크기(예: 1GB)는 확인되지 않았다. 크기 설정은 [targetFileSize](#delta-target-file-size-property).

## 그림으로 보기
```mermaid
flowchart LR
  A["작은 파일 수백 개"] --> B["bin-packing OPTIMIZE"]
  B --> C["고른 크기의 큰 파일 몇 개"]
  C --> D["한 번 더 실행해도 변화 없음"]
```

## 예시
```sql
OPTIMIZE events;
```
스트리밍이 쌓은 수천 개의 KB급 파일을 정리해 조회를 빠르게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| bin-packing | 파일 크기 균등화 |
| [OPTIMIZE FULL](#optimize-full-recluster) | 클러스터링 키 기준 재배치 |
| ZORDER | 값이 비슷한 행을 모음(별도 기능) |

## 더 읽을거리
- [Databricks: OPTIMIZE](https://docs.databricks.com/aws/en/delta/optimize) — 직접 읽음.
