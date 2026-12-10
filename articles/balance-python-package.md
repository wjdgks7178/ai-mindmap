# balance 패키지

> Meta(facebookresearch)가 공개한 **편향된 표본에 가중치를 붙여 모집단에 가깝게 맞추는** Python 오픈소스 패키지. 현재 베타.

## 쉽게 말하면
설문에 20대 여성만 많이 답했다면 그대로 평균을 내면 왜곡된다. 부족한 집단의 응답에는 무게를 더 주고 넘치는 집단은 덜어 "전체 인구 비율"처럼 보이게 하는 저울이다.

## 자세히
(공식 사이트와 GitHub README를 직접 읽었다.)
- 목적: 설문의 무응답 편향·표본 편향, 관찰 연구의 처치군 대 비처치군 비교, 선택 편향이 있는 데이터를 보정해 모집단으로 추론하게 한다. MAR(무작위 결측) 가정 아래 모든 표본·모집단에 있는 보조 변수(연령·성별·학력 등)로 가중한다.
- 가중치의 의미: 표본 한 명이 모집단의 몇 명을 대표하는가로 느슨하게 해석.
- **작업 흐름 7단계**: ① 응답자 데이터 로드 ② 목표 모집단 데이터 로드 ③ 공변량 진단 ④ 목표에 맞게 조정 ⑤ 결과 평가 ⑥ 가중치로 모집단 추정 ⑦ 가중치 저장.
- 설치: `python -m pip install balance`. Python 3.9~3.15, Linux·macOS·Windows. 선택 기능: `pip install "balance[did]"`(가중 차이의 차이).
- 방법 논문: Sarig·Galili·Eilat (2023), arXiv 2307.06024. 사용자는 설문 방법론자·시장조사자·데이터 과학자.
- 사후 층화 같은 기법은 [사후 층화 가중](#post-stratification-weights) 참고. (README에서 개별 방법 이름 목록은 확인하지 못했다.)

## 그림으로 보기
```mermaid
flowchart LR
  S["편향된 표본"] --> D["공변량 진단"]
  T["목표 모집단"] --> D
  D --> W["가중치 생성"]
  W --> E["가중치 평가"]
  E --> R["보정된 추정치"]
```

## 예시
```python
from balance import load_data, Sample
target_df, sample_df = load_data()   # 시뮬레이션 예제 데이터
```
AI 평가용 설문·라벨러 패널이 특정 연령대에 쏠렸을 때 결과 해석을 보정하는 용도로 쓸 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| balance | 가중치를 구하고 진단하는 도구 |
| 사후 층화 | 가중치를 만드는 기법 중 하나 |
| 데이터 증강·리샘플링 | 데이터 자체를 늘리거나 뽑음, 가중은 데이터 유지 |

## 더 읽을거리
- [balance 공식 사이트](https://import-balance.org/) — 직접 읽음.
- [GitHub: facebookresearch/balance](https://github.com/facebookresearch/balance) — README 직접 읽음.
- [arXiv 2307.06024](https://arxiv.org/abs/2307.06024) — 방법 논문(README에서 링크 확인).
