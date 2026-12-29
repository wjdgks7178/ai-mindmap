# 추천 보조 지표 (가드레일 지표)

> 추천·실험에서 **올리려는 목표는 아니지만 일정 수준 이상 나빠지면 안 되는 지표**. 새 추천 방식이 주 목적(예: 시청 시간)을 올리더라도 보조 지표가 한계선을 넘어 떨어지면 출시하지 않는다.

## 쉽게 말하면
자동차 연비(주 목적)를 높이려 엔진을 개조했는데, 그 때문에 배기가스가 기준을 넘으면 출시할 수 없다. 연비는 "올릴 것", 배기가스는 "넘으면 안 되는 선"이다. 추천 실험에서 이 선이 가드레일이다.

## 자세히
(확인: Schultzberg 외(Spotify), "Risk-aware product decisions in A/B tests with multiple metrics"(arXiv 2402.11609) 2절 직접 읽음. 나머지는 검색 요약, 2026-12.)
- **Spotify 의사결정 규칙의 네 종류 지표**: ① **성공(success)** 지표: 개선하려는 지표, 우월성 검정. ② **가드레일(guardrail)** 지표: "일정 한계 이상 나빠지는 것을 원치 않는" 지표, **비열등성(non-inferiority) 검정**. ③ **악화(deterioration)** 지표: 나빠지면 안 되는 지표, 열등성 검정. ④ **품질(quality)** 지표: 실험 자체의 무결성 확인(예: 표본 비율 불일치 SRM 검정).
- **비열등성 마진(NIM)**: 가드레일의 허용 하락폭. 귀무가설은 "NIM만큼 나빠졌다"(δ ≤ −NIM), 이를 기각하면 "나빠지지 않았다"고 결론 낸다. 성공 지표는 MDE(최소 검출 효과)로 검정력을 설계한다.
- **예시(논문 표)**: 성공 = 음악 재생 분, 가드레일 = 팟캐스트 재생 분(감소 방지), 악화 = 음악·팟캐스트 분 감소 및 충돌 사용자 비율 증가, 품질 = SRM. 한 지표가 여러 범주에 속할 수 있다.
- **효과**: 가드레일을 비열등성 검정으로 쓰면 유의수준을 따로 보정하지 않아도 되는 경우가 있고(논문 결과), 검정이 늘면 검정력을 지키기 위해 2종 오류 보정이 필요하다.
- **다른 사례(검색 요약)**: 지연시간(Bing은 100ms 단축당 수익 0.6% 증가를 측정, Kohavi 외 2014), Headspace는 일일 활성 회원·구독자 수·갱신률을 가드레일로 든다. 어떤 지표가 목표인지 가드레일인지는 실험에 따라 달라진다.

## 그림으로 보기
```mermaid
flowchart TD
  X["새 추천 모델 A/B 실험"] --> S{"성공 지표 개선?"}
  S -->|"아니오"| N["출시 안 함"]
  S -->|"예"| G{"가드레일 비열등?"}
  G -->|"아니오: 한계선 넘게 하락"| N
  G -->|"예"| Q{"품질 검정 통과?"}
  Q -->|"SRM 등 문제"| N
  Q -->|"통과"| Y["출시 권고"]
```
```mermaid
flowchart LR
  A["성공 지표<br/>올릴 것"] --- B["가드레일<br/>NIM 안에서만 하락 허용"]
  B --- C["품질 지표<br/>실험 신뢰성"]
```

## 예시
새 랭킹이 음악 재생 시간을 5% 올렸다. 그러나 팟캐스트 재생 시간이 허용 하락폭(NIM)보다 더 줄었다면 비열등성 검정을 통과하지 못해 출시하지 않는다. 또는 지연시간이 늘면 이탈이 늘 수 있으니 지연을 가드레일로 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 성공(주) 지표 | 올리려는 것, 우월성 검정 |
| 가드레일 | 나빠지지 않아야 하는 것, 비열등성 검정 |
| 품질 지표 | 실험이 믿을 만한지(SRM 등) |
| [다중 목적 추천](#multi-objective-recsys) | 여러 목표를 점수로 합침(가드레일은 합치지 않고 한계선) |
| [추천 목적 함수](#recsys-objective-function) | 최적화 대상 |

## 더 읽을거리
- [Risk-aware product decisions in A/B tests with multiple metrics (Spotify)](https://arxiv.org/pdf/2402.11609) — 성공·가드레일·악화·품질 지표 틀(직접 읽음).
- [Mindful Experimentation: A/B Testing at Headspace](https://medium.com/headspace-engineering/mindful-experimentation-evaluate-recommendation-system-performance-using-a-b-testing-at-headspace-3c8c05d0ae3b) — 추천 실험의 가드레일 사례(검색 요약으로 확인).
- [Guardrail Metrics in A/B Testing (Henkan)](https://henkanpartners.ai/en/insights/ab-test-guardrail-metrics/) — 일반 설명(검색 요약, 2차 자료).
