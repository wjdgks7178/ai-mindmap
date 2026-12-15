# NTK-aware 스케일링

> NTK-aware 스케일링은 RoPE 모델의 컨텍스트를 늘릴 때 위치를 줄이는 대신 **base(θ)를 키워** 회전 주파수를 차원별로 비선형적으로 늦추는 방법이다. 2023년 bloc97이 Reddit에 올렸고, 파인튜닝 없이도 쓸 수 있다고 주장됐다.

## 쉽게 말하면
책장 칸을 늘려야 하는데 책을 전부 같은 비율로 압축(위치 보간)하면 작은 글씨(세밀한 정보)가 뭉개진다. NTK-aware는 "작은 글씨 쪽 칸은 거의 건드리지 않고, 큰 단위 칸만 넓힌다"는 식이다. 그래서 가까운 단어 구분 능력은 지키면서 더 긴 범위를 담는다.

## 자세히
- **공식**: 확장 배율 α, 헤드 차원 d일 때 base_new = base × α^(d/(d−2)). d=128, base=10000이면 α=4는 약 40,890, α=8은 약 82,685다(직접 계산, [RoPE base](#rope-base-theta) 글 참고).
- **왜 보간보다 낫다는가**: 위치 보간([Position Interpolation](#position-interpolation))은 모든 차원을 같은 비율로 줄여 고주파 정보가 손상될 수 있다는 것이 YaRN 논문의 지적이다. base를 바꾸면 차원마다 줄어드는 정도가 달라서(고주파는 거의 그대로, 저주파는 많이 늦춤) 고주파 손실이 적다.
- **이름의 유래**: 신경망 접선 커널(NTK) 이론의 통찰에서 착안했다고 한 블로그가 설명한다(1차 출처는 이번에 확인하지 못함).
- **원 글의 주장**: LLaMA를 파인튜닝 없이 8K 이상 컨텍스트로 쓸 수 있고 perplexity 손실이 최소라는 주장(Reddit 원 글은 접속이 막혀 서베이·블로그 인용으로 확인).
- **한계**: 파인튜닝 없이도 쓸 만하지만 약간 성능이 떨어지고, 훈련 없는 방법은 확장 가능 배율이 제한적이라는 서베이의 평가가 있다.
- **후속**: Dynamic NTK(emozilla, 파인튜닝 없이 길이에 따라 α를 동적으로 조절), NTK-by-parts(소량 파인튜닝 시 가장 좋음), 이 둘을 합친 [YaRN](#yarn-extension)(arXiv 2309.00071).

## 그림으로 보기
```mermaid
flowchart LR
  A["원래 RoPE<br/>base 10000"] --> B["확장 배율 α 결정"]
  B --> C["base_new = base·α^(d/(d−2))"]
  C --> D["주파수가 차원별로 비선형 감소"]
  D --> E["더 긴 컨텍스트 사용"]
```
```mermaid
flowchart TD
  P["위치 보간"] --> P1["모든 차원 같은 비율 축소"]
  P1 --> P2["고주파 해상도 손실"]
  N["NTK-aware"] --> N1["base만 변경"]
  N1 --> N2["고주파 거의 유지<br/>저주파 크게 늦춤"]
```

## 예시
- 4K로 학습된 모델을 16K로 쓰려면 α=4로 base를 약 4만으로 바꿔 추론한다. 일부 추론 엔진에서는 설정 항목(`rope_scaling`, `rope_theta`)으로 지정한다.
- 반드시 해당 모델·엔진 문서에서 지원하는 인자 이름과 사용법을 확인해야 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NTK-aware | base 변경, 파인튜닝 없이도 시도 가능 |
| [위치 보간](#position-interpolation) | 위치 번호를 줄여 학습 범위 안에 넣음 |
| [YaRN](#yarn-extension) | NTK-by-parts + 어텐션 온도 조정, 파인튜닝과 함께 |
| [컨텍스트 확장](#context-extension-rope) | 이 방법들의 상위 주제 |

## 더 읽을거리
- [YaRN (arXiv 2309.00071)](https://arxiv.org/pdf/2309.00071) — NTK-aware·NTK-by-parts의 배경과 비교.
- [LLM Context Length Extension (Aman's AI Journal)](https://aman.ai/primers/ai/context-length-extension/) — 확장 기법 정리.
- [Context length extension survey (arXiv 2401.07872)](https://arxiv.org/pdf/2401.07872) — 기법 서베이.
