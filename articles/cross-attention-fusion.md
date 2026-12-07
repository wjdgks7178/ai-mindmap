# 교차 어텐션 융합

> LLM의 기존 층 사이에 새 cross-attention 층을 끼워 넣어, 언어 쪽 질의가 시각 특징을 참조하게 만드는 멀티모달 융합 방식. Flamingo(2022)가 대표.

## 쉽게 말하면
작문 중인 학생(LLM)이 글을 쓰다 가끔 옆에 놓인 사진을 흘끗 보는 방식이다. 사진 내용을 글자로 바꿔 글 앞에 붙이는(투영 방식) 대신, 글 쓰는 중간중간에 "사진 쪽을 쳐다보는 눈"을 달아 준다.

## 자세히
(Alayrac 등 「Flamingo」, arXiv 2204.14198 초록과 본문을 직접 읽음)
- **GATED XATTN-DENSE 층(본문 그림 4)**: 고정된 사전학습 LLM 층 **사이에** 새 cross-attention 층을 삽입한다. **키·값은 시각 특징에서, 질의는 언어 입력에서** 만든다. 뒤에 dense 피드포워드 층이 따른다.
- **게이팅**: 이 층들은 gated 되어 **초기화 시 LLM이 그대로 유지**되도록 한다(안정성과 성능). 본문 의사 코드: `y = y + tanh(alpha_xattn) * attention(q=y, kv=x)`, `y = y + tanh(alpha_dense) * ffw(y)`에서 게이트 파라미터 alpha를 0으로 초기화하므로 tanh(0)=0 → 학습 초기에는 새 층이 출력을 바꾸지 않는다.
- **Perceiver Resampler**: 본문은 Perceiver 기반 구조가 이미지·비디오의 크고 가변적인 시각 특징에서 **작고 고정된 수의 시각 토큰**을 만든다고 설명한다. 높은 해상도 이미지나 비디오도 입력할 수 있다.
- **특징(초록)**: 사전학습된 비전 전용·언어 전용 모델을 연결하고, 이미지와 텍스트가 **임의로 섞인(interleaved)** 입력과 이미지·비디오 입력을 처리하며, 과제 예시를 프롬프트로 주는 **few-shot**으로 여러 벤치마크에서 새 최고 성능을 보인다고 저자가 주장한다. 수천 배 많은 과제별 데이터로 미세조정한 모델보다 낫다는 주장도 한다.
- **다른 방식과의 차이**(해석): 투영 방식은 입력 쪽만 바꾸지만 교차 어텐션은 LLM 내부 구조에 층을 추가하므로 학습 파라미터와 구현 복잡도가 더 크다. 대신 이미지와 텍스트가 섞인 긴 문맥을 다루기 좋다. LLaVA 논문도 더 정교한 연결의 예로 게이티드 cross-attention을 언급한다. → [LLaVA 투영층](#llava-projection)

## 그림으로 보기
```mermaid
flowchart TB
    T["텍스트 은닉 상태 y"] --> X["GATED XATTN-DENSE<br/>질의=y, 키·값=시각 특징"] --> Y["y + tanh(α)×결과"] --> N["다음 LLM 층(고정)"]
    V["시각 토큰<br/>Perceiver Resampler"] --> X
```

```mermaid
flowchart LR
    A["α=0 초기화"] --> B["초기: LLM 그대로"] --> C["학습하며 시각 영향 증가"]
```

## 예시
- 이미지 2장과 텍스트가 번갈아 나오는 프롬프트에서, 마지막 질문에 대해 앞선 이미지들을 참조해 답한다(few-shot 시연).
- 비디오 프레임 여러 장을 같은 Resampler로 고정 길이 토큰으로 압축.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 교차 어텐션 융합 | LLM 내부에 층 삽입 |
| [LLaVA 투영층](#llava-projection) | 시각 토큰을 입력에 이어 붙임 |
| [Q-Former](#q-former) | 질의로 압축, 투영 방식에 가까움 |
| [교차 어텐션](#cross-attention) | 일반 개념, 여기서는 시각-언어 융합에 적용 |

## 더 읽을거리
- [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198) — 게이티드 cross-attention과 Perceiver Resampler
