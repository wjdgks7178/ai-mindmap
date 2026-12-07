# 데이터셋 비교 뷰

> 여러 데이터셋(학습·시험·서빙 등)의 특징별 통계를 한 화면에 나란히 놓고 비교하는 시각화 방식.

## 쉽게 말하면
쌍둥이 사진을 나란히 놓고 "다른 그림 찾기"를 하는 것과 같다. 한 장씩 보면 모르지만 나란히 놓으면 차이가 튀어 보인다.

## 자세히
(Facets 공식 페이지 기준)
- **구성**: 특징 하나당 한 줄(패널)에 데이터셋별 분포를 겹치거나 나란히 그린다. Facets Overview는 수치형 특징과 범주형 특징을 각각 정리한다.
- **정렬 기능**: "Sort by" 드롭다운의 "Distribution distance"로 데이터셋 간 분포가 가장 다른 특징을 맨 위로 올린다(비균일성 정렬).
- **발견 가능한 문제**: 결측값, 예상 밖 값, 학습/서빙 skew, 학습/시험/검증 skew.
- **입력**: 첫 행이 헤더인 CSV 파일을 하나 이상 불러올 수 있다(페이지 서술). 다른 경로로 TFDV가 만든 통계를 `tfdv.visualize_statistics(stats)`로 보여 줄 수도 있다(TensorFlow 문서).
- **설계 원리**(해석): 같은 축·같은 구간(bin)으로 그려야 공정한 비교가 된다. 데이터셋 크기가 다르면 개수가 아니라 비율로 비교한다.
- **한계**(해석): 요약 통계는 특징 하나씩만 보므로 특징 간 상호작용 변화는 놓친다. 그런 경우는 개별 점을 펼쳐 보는 [Facets Dive](#facets-dive)류 도구가 보완한다.

## 그림으로 보기
```mermaid
flowchart LR
    S1["데이터셋 A 통계"] --> P["특징별 패널"]
    S2["데이터셋 B 통계"] --> P
    P --> R["차이 큰 순 정렬"]
```

```mermaid
flowchart TB
    V["비교 뷰"] --> M["결측 비율"]
    V --> U["예상 밖 값"]
    V --> K["분포 차이"]
```

## 예시
- 학습·시험·서빙 3개 세트를 동시에 비교해 어느 쪽만 다른지 확인.
- 교육 활동: 두 반의 성적 분포를 같은 축으로 겹쳐 그려 비교해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 비교 뷰(Overview) | 특징별 집계 분포 |
| [Facets Dive](#facets-dive) | 개별 데이터 점 탐색 |
| 요약 통계표 | 숫자만, 모양을 못 봄 |
| [학습-시험 분포 눈으로 점검](#train-test-distribution-eyeball) | 이 뷰를 쓰는 습관 |

## 더 읽을거리
- [Facets (PAIR-code)](https://pair-code.github.io/facets/) — Overview 설명
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — 통계 시각화 연동
