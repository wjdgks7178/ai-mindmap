# Hilbert 곡선

> 1차원 선으로 정사각형을 빈틈없이 채우는 **공간 채움 곡선**. Z-순서보다 지역성이 좋다고 알려져 다차원 인덱싱에 쓰인다.

## 쉽게 말하면
Z-순서는 지도를 "Z" 모양으로 훑다가 줄이 바뀔 때 크게 점프한다. Hilbert 곡선은 점프 없이 이어 가며 칸을 훑어 이웃 칸이 대체로 이웃 번호가 된다.

## 자세히
(Wikipedia "Hilbert curve" 직접 확인.)
- David Hilbert가 1891년 기술한 연속 프랙털 곡선(Peano의 1890년 곡선의 변형).
- 1차원에서 가까운 점은 2차원에서도 가깝다. 반대 방향은 항상 성립하지는 않는다("the converse is not always true").
- 다차원 데이터베이스에서 Z-순서 대신 제안되어 왔고, Hilbert R-tree·데이터 웨어하우스 압축·지리 위치 인덱싱에 쓰였다.
- 위치↔좌표 변환은 Skilling 방법 등으로 가능하다. 복잡도 수치는 해당 문서에 없다.
- 데이터 레이크에서는 Hilbert 클러스터링을 지원하는 엔진이 있다(Delta의 ZORDER 대안으로 언급되는 경우가 있으나 이 글에서 직접 확인하지는 않았다).

## 그림으로 보기
```mermaid
flowchart LR
  Z["Z-순서: 줄 바뀔 때 점프"] --> C["지역성 약함"]
  H["Hilbert: 이어서 이동"] --> D["지역성 좋음"]
  D --> U["R-tree·지리 인덱싱"]
```

## 예시
위도·경도를 Hilbert 인덱스로 바꿔 정렬하면 가까운 가게들이 디스크에서도 가깝게 저장된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Morton 코드](#morton-code) | 계산 쉬움, 점프 있음 |
| Hilbert 곡선 | 계산 복잡, 지역성 좋음 |

## 더 읽을거리
- [Wikipedia: Hilbert curve](https://en.wikipedia.org/wiki/Hilbert_curve) — 직접 읽음.
