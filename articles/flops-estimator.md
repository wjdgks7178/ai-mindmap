# FLOPs 추정기

> 실제로 모델을 돌리지 않고도 LLM 재순위화 한 번의 **연산량(FLOPs)**을 **모델 구조 수치와 프롬프트 길이**로 계산하는 닫힌 형태의 공식(과 계산기). 방식 간 비용을 공정하게 비교하게 해 준다.

## 쉽게 말하면
자동차 연비를 시험 주행 없이 엔진 배기량·차 무게로 계산하는 것과 비슷하다. 모델의 크기와 입력 길이만 알면 대략의 연산량이 나온다.

## 자세히
arXiv 2507.06223 HTML 본문 확인.
- **프롬프트 처리 비용**: C(ctx) = 2·N_dec·n_ctx + 4·n_layer·n_ctx²·d_attn, 여기서 N_dec ≈ 2·d_model·n_layer·(2·d_attn + d_ff).
- **생성 토큰 i의 비용**: 2·N_dec + 4·n_layer·[n_ctx + (i−1)]·d_attn → 대략 **파라미터의 2배 + 컨텍스트 길이에 따라 커지는 어텐션 항**.
- **한 호출 총비용**: C(ctx) + C(opt)(출력 포함). 프롬프트 길이 n_ctx = n_p + n_q + w·l_doc (w = 문서 수). GQA·MoE는 파라미터·어텐션 항을 바꾼다.
- **방식별 총비용**: 재순위화 방식(점별·쌍별·리스트와이즈·세트와이즈·토너먼트)이 요구하는 **호출 수**와 각 호출의 프롬프트 길이를 곱해 합산한다(논문 설명을 요약).
- **검증**: DeepSpeed·calflops 프로파일러와 같은 값이 나왔다고 보고. 오픈소스 계산기 제공(검색 요약).
- **한계(논문)**: 구현 일관성 가정, 라이브러리 최적화·커널 차이, 메모리 대역폭·에너지 미포함.

## 그림으로 보기
```mermaid
flowchart LR
    S["모델 사양(층·차원)"] --> F["FLOPs 공식"]
    L["프롬프트·출력 길이"] --> F
    K["방식별 호출 수"] --> F
    F --> T["총 PetaFLOP"]
```
```mermaid
flowchart TD
    P["프롬프트 처리 C(ctx)"] --> Sum["합산"]
    G["생성 토큰 비용"] --> Sum
```

## 예시
```python
def per_token_flops(n_dec, n_layer, d_attn, ctx_len):
    # 논문 식을 단순화한 개념 코드
    return 2*n_dec + 4*n_layer*ctx_len*d_attn
```
(개념 코드. 정확한 계산은 논문의 식 또는 공개 계산기를 사용한다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FLOPs 추정 | 이론적 연산량 |
| 실측 지연 | 하드웨어·런타임 포함 |
| [RPP·QPP](#rpp-qpp-metrics) | 추정 FLOPs로 만든 효율 지표 |

## 더 읽을거리
- [Efficiency-Effectiveness Reranking FLOPs for LLM-based Rerankers (arXiv 2507.06223)](https://arxiv.org/abs/2507.06223) — 식·검증(HTML 확인).
