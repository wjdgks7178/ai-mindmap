# λ 규약 확인

> 관련성과 다양성을 섞는 파라미터 λ는 **논문·라이브러리마다 방향(어느 쪽이 1인가)이 다르다.** 같은 이름 λ인데 한쪽에서는 λ=1이 "관련성만", 다른 쪽에서는 λ=0이 "원래 순위 그대로"다. 값을 복사해 쓰기 전에 규약을 반드시 확인한다.

## 쉽게 말하면
자동차 온도 다이얼이 어떤 차는 오른쪽이 뜨겁고 어떤 차는 왼쪽이 뜨겁다. 다른 차의 "온도 3"을 그대로 따라 하면 얼 수도 있다. λ도 마찬가지로 어느 쪽 끝이 무엇인지 먼저 읽어야 한다.

## 자세히
이 지도에서 직접 읽은 자료들의 규약을 모았다(각 항목은 해당 노드의 출처).
| 출처 | λ 의미 | 극단값 |
|---|---|---|
| MMR 원논문(Carbonell & Goldstein, 1998 — 검색 결과 요약) | 관련성 항에 곱함 | **λ=1: 일반 관련성 순위**, λ=0: 선택 집합 안 최대 다양성 순위 |
| LangChain `max_marginal_relevance_search`의 `lambda_mult` (레퍼런스 직접 읽음) | 0~1, 기본 0.5 | **0 근처 다양성**, 1 근처 관련성(다양성 최소) |
| ProbS·HeatS 하이브리드(Zhou 외 2010) | 확산 방식 혼합 | **λ=0: 순수 HeatS(참신)**, λ=1: 순수 ProbS(정확) |
| 공급자 공정성 재정렬(Karimi 외 2023) | 목적 Z = ΣR·X − λ·F | **λ=0: 기존 top-N**, λ 클수록 공정성 강조 |
| Ohsaka & Togashi(2023) 다양화 실험 | 관련성 + λ·다양성으로 해석되는 설정(논문 7절 서술) | **λ=0: 다양성 없음**(ndisp 평균 0) |
| Ziegler 외 주제 다양화(2005)의 Θ_F | 비유사 순위의 비중 | **Θ_F=0: 원래 순서**, [0.5,1]: 다양화 우선 |
- **방향 정리**: Carbonell·LangChain처럼 "관련성 쪽이 1" 규약과, Karimi·Ohsaka·Ziegler처럼 "다양성(또는 공정성) 쪽이 클수록 강함" 규약이 섞여 있다. Zhou의 λ는 두 알고리즘 사이의 보간이라 또 다른 종류다.
- **위험**: 다른 논문의 최적 λ(예: 0.7)를 그대로 가져오면 방향이 반대라 정반대의 효과가 날 수 있다. LangChain 기본값 0.5는 두 규약에서 모두 중간이라 안전해 보이지만 ProbS·HeatS의 0.5는 중간이어도 의미가 다르다.
- **확인 절차**: ① 수식 확인(λ가 곱해지는 항) ② 극단값 실험(λ=0, 1에서 결과가 원래 순위/최대 다양성인지) ③ 문서/코드 주석 ④ 점수 정규화 여부([MMR의 척도 정규화](#similarity-normalization-mmr)) ⑤ 이름을 `lambda_relevance`, `lambda_diversity`처럼 명시하는 래퍼를 만든다(권고).

## 그림으로 보기
```mermaid
flowchart LR
    A["MMR/LangChain: λ→1 관련성"] --- B["Karimi/Ohsaka: λ→0 원래 순위"]
    A -.방향 반대 가능.- B
```
```mermaid
flowchart TD
    C["다른 출처의 λ 값 복사"] --> D{"규약 확인?"}
    D -- 아니오 --> E["반대 효과 위험"]
    D -- 예 --> F["극단값 실험 후 사용"]
```

## 예시
```python
# 같은 의도(다양성 30%)를 두 규약으로 표현
mmr_lambda = 0.7        # MMR: λ가 관련성 비중
fair_lambda = 0.3       # 공정성/다양성 항에 곱하는 λ
assert abs(mmr_lambda + fair_lambda - 1.0) < 1e-9   # 같은 균형일 때 합이 1 (단순 형태에서만)
```
(이 항등식은 두 식이 단순 볼록 결합일 때만 성립한다. 항의 스케일이 다르면 성립하지 않는다.)

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 관련성 비중 λ | 클수록 정확도 중시 |
| 다양성 비중 λ | 클수록 다양성 중시 |
| 보간 λ | 두 방법 사이 위치(HeatS↔ProbS) |
| [효용 함수로 λ 정하기](#utility-function-lambda) | 방향이 정해진 뒤의 선택 방법 |

## 더 읽을거리
- [LangChain max_marginal_relevance_search 레퍼런스](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStore/max_marginal_relevance_search) — `lambda_mult` 방향.
- [Provider Fairness and Beyond-Accuracy Trade-offs (arXiv 2309.04250)](https://arxiv.org/pdf/2309.04250) — λ=0이 기존 목록.
- [Solving the apparent diversity-accuracy dilemma (arXiv 0808.2670)](https://arxiv.org/pdf/0808.2670) — HeatS↔ProbS λ.
