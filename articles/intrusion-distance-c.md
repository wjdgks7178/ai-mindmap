# 침입 거리 C

> 센서가 사람을 감지하기 전에 손·몸이 감지 영역 안으로 더 파고들 수 있는 여유 거리. 센서의 감지 해상도가 거칠수록 커지며, 안전거리 식 S = K×T + C에서 더하는 항이다(2024판에서는 도달 거리 D_DS로 대체).

## 쉽게 말하면
창살이 촘촘한 문과 듬성듬성한 문을 떠올리자. 창살 간격이 넓으면 손이 쑥 들어가도 창살에 닿지 않는다. "손이 닿아야 센서가 알아챈다"면, 손이 이미 안쪽 깊이 들어간 뒤에야 감지되는 셈이다. 그만큼 위험 장소를 더 멀리 두어야 한다. 그 추가 거리가 침입 거리다.

## 자세히
(확인: Keyence 안전 지식, DADISICK 계산 안내, Cedanismani의 ISO 13855 설명을 직접 읽음. 표준 원문은 확인하지 못했다.)
- **역할(Cedanismani)**: 신체 일부가 센서가 반응하기 전에 얼마나 더 파고들 수 있는지를 안전거리에 더한다. 2010판의 C는 2024판에서 **도달 거리 D_DS**로 대체된다. D_DS는 감지 능력과 접근 방향에 따라 정해지고 여러 값이 있으면 가장 큰 값을 쓴다.
- **2010판 값(Keyence 요약)**: 감지 능력(해상도) d ≤ 40 mm이면 `C = 8 × (d − 14)`(C ≥ 0), 40 < d ≤ 70 mm이면 `C = 850 mm`(이때 K = 1,600 mm/s). DADISICK는 `d > 14 mm` 수직 설치에 위 식을 적용하며 d = 20 mm에서 C = 48 mm라는 예를 든다. 왜 14, 8인지는 두 글 모두 설명하지 않는다.
- **해석**: d가 작을수록(촘촘할수록) 손가락 같은 작은 물체도 일찍 잡아 C가 작거나 0이 된다. d가 40~70 mm이면 손가락 사이로 팔이 거의 어깨까지 들어올 수 있다고 보고 고정 850 mm를 쓰는 것으로 이해된다(이유 설명은 이번 출처에서 확인하지 못한 해석).
- **예**: d = 25 mm → C = 8×(25−14) = 88 mm. d = 45 mm → C = 850 mm가 되어 안전거리가 크게 늘어 S ≈ 1,021 mm(Keyence 예, K = 1,600, T = 0.1069 s).
- **SSM의 C**: 로봇 보호 분리 거리의 C도 같은 개념이다(센서가 해상하지 못하는 범위로 침입). 교육용 예시값은 0.2 m 등이다. → [보호 분리 거리](#protective-separation-distance)
- **설계 요령**: 감지 해상도를 높이면(d를 작게) 거리가 크게 줄어 설치 공간을 절약할 수 있다. 반대로 d가 40 mm를 넘으면 거리가 급증하는 경계가 있다는 점을 안다.
- **주의**: 수평(바닥·머리 위) 설치와 접근 각도에 따라 규칙이 다르며, 2010판과 2024판의 값이 다를 수 있다. 실제 설계는 적용 판의 표준과 센서 제조사 문서를 따른다.

## 그림으로 보기
```mermaid
flowchart LR
  A["센서 해상도 d"] --> B{"d 범위"}
  B -->|"d ≤ 40 mm"| C1["C = 8(d−14)"]
  B -->|"40 < d ≤ 70 mm"| C2["C = 850 mm"]
  C1 --> S["S = K×T + C"]
  C2 --> S
```
```mermaid
flowchart TD
  F["손이 감지 영역에 접근"] --> G["감지 전 더 들어갈 수 있는 거리 = C"]
  G --> H["그만큼 위험 영역을 멀리 둠"]
```

## 예시
광 커튼 후보 둘이 있다. A: d = 20 mm(C = 48 mm), B: d = 50 mm(C = 850 mm). 같은 정지 시간이라도 B는 안전거리가 약 800 mm 더 필요해 설비 레이아웃에 큰 부담이다. 설치 공간이 좁으면 해상도가 높은 A가 유리하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 침입 거리 C | 감지 전 파고드는 추가 거리(해상도 의존) |
| 정지 거리 Ss | 정지 시작 후 로봇이 더 움직이는 거리 |
| 위치 불확실성 Zd·Zr | 센서·로봇 위치 오차 여유 |
| [접근 속도 K](#human-approach-speed-1600) | 사람이 다가오는 속도 |

## 더 읽을거리
- [Light Curtain Installation and Safety Distance (Keyence)](https://www.keyence.com/ss/products/safetyknowledge/caution/) — C 식과 예(읽음).
- [How to Calculate Safety Distance for Safety Light Curtains (DADISICK)](https://m.dadisick.com/blog/How-to-Calculate-Safety-Distance-for-Safety-Light-Curtains-ISO-13855_b18004) — C = 8(d−14) 예(읽음).
- [EN ISO 13855 (Cedanismani)](https://www.cedanismani.com/en/standards/en-iso-13855-positioning-of-safeguards/) — 2024판 D_DS 대체(읽음).
