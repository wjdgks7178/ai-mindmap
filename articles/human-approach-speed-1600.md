# 사람 접근 속도 1.6 m/s

> 방호 장치의 안전거리를 계산할 때 사람이 위험 영역으로 다가오는 속도를 1,600 mm/s(걷는 속도)로 가정하는 값. ISO 13855가 쓰며, 속도·분리 감시(SSM)의 vh에도 같은 값을 쓴다.

## 쉽게 말하면
신호가 바뀌는 횡단보도에서 "보행자가 여기서 저기까지 걸어가는 데 몇 초"를 계산해 신호 시간을 정하는 것과 같다. 안전 설계에서는 "사람이 이 속도로 올 수 있다"는 가정을 먼저 세우고, 그 시간 안에 로봇·기계가 멈추도록 거리를 확보한다. 가정이 느리면 거리가 짧아지고 사고 위험이 커지므로 보수적으로 잡는다.

## 자세히
(확인: Keyence 안전 지식 페이지, Ferndale Safety 가이드(EN ISO 13855:2010 요약), APMonitor 교육 자료를 직접 읽음. 표준 본문과 2024 개정판은 확인하지 못했다.)
- **두 가지 속도**: **1,600 mm/s** = 사람이 걸어서 접근하는 속도. **2,000 mm/s** = 손·팔이 뻗어 들어오는 속도(상지).
- **선택 규칙(2010판 요약)**: 두 벤더 설명이 같다. 먼저 2,000 mm/s로 계산해 S가 500 mm 이상이면 1,600 mm/s로 다시 계산한다. 새 S가 500 mm 이하면 500 mm로 한다. 새 S가 500 mm보다 크면 새 값을 쓴다. Ferndale은 "방호 장치가 위험에서 500 mm 이상 떨어지면 걷는 속도(1,600), 가까우면 상지 속도(2,000)"로 요약한다. 가까운 장치에서는 몸 전체가 아니라 손이 먼저 닿는다는 논리다.
- **최소 거리 식(2010판)**: `S = K × T + C`. T = 감지기 응답 시간 t1 + 기계의 최대 정지 시간 t2, C = 침입 거리. S ≥ 100 mm. → [침입 거리 C](#intrusion-distance-c)
- **계산 예(Keyence 페이지)**: 감지 능력 d = 25 mm, K = 2,000, t1 = 0.0157 s, t2 = 0.1 s, C = 8×(25−14) = 88 mm → S = 2000×0.1157+88 = 319.4 mm(500 mm 미만이므로 재계산 불필요). d = 45 mm, K = 1,600, T = 0.1069 s, C = 850 mm → S ≈ 1,021 mm.
- **SSM과의 관계**: ISO/TS 15066의 보호 분리 거리에서도 사람 접근 속도 vh를 1.6 m/s로 둔다. → [보호 분리 거리](#protective-separation-distance)
- **개정(검색 요약, 직접 확인 못 함)**: Pilz 설명에 따르면 ISO 13855:2024는 식을 `S = (K×T) + D_DS + Z`(S ≥ 100 mm)로 바꾸고 접근 방향을 모를 때 쓰는 동적 접근 항(S_M)을 더한다. 대부분의 벤더 계산기는 2010판 식을 그대로 보여 준다. 적용 판을 확인해야 한다.
- **한계**: 1.6 m/s는 건강한 보행 가정이다. 달리기, 미끄러짐, 장비를 든 이동은 더 빠를 수 있다. 값의 유도 근거는 이번에 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart TD
  A["처음에 K = 2000 mm/s로 S 계산"] --> B{"S ≥ 500 mm ?"}
  B -->|"아니오"| C["그 S 사용"]
  B -->|"예"| D["K = 1600 mm/s로 재계산"]
  D --> E{"새 S ≤ 500 mm ?"}
  E -->|"예"| F["S = 500 mm"]
  E -->|"아니오"| G["새 S 사용"]
```
```mermaid
flowchart LR
  K["접근 속도 K"] --> S["안전거리 S = K×T + C"]
  T["전체 정지 시간 T"] --> S
  C["침입 거리 C"] --> S
```

## 예시
감지 능력 40 mm의 광 커튼으로 로봇 셀을 둘러싼다. 광 커튼 응답 0.01 s, 로봇 정지 0.2 s → T = 0.21 s. d = 40 mm이므로 C = 8×(40−14) = 208 mm. K = 2,000이면 S = 2000×0.21+208 = 628 mm(≥500) → K = 1,600으로 재계산해 S = 1600×0.21+208 = 544 mm(500보다 크니 이 값 사용). 광 커튼을 위험 영역에서 최소 약 544 mm 떨어뜨려 설치한다(학습용 계산).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 1,600 mm/s | 걷는 속도, 몸 전체 접근 |
| 2,000 mm/s | 손·팔이 뻗는 속도 |
| 로봇 속도 vr | 로봇이 움직이는 속도. 별개의 항 |
| [침입 거리 C](#intrusion-distance-c) | 센서가 못 보는 영역으로 손이 더 들어가는 거리 |

## 더 읽을거리
- [Light Curtain Installation and Safety Distance (Keyence)](https://www.keyence.com/ss/products/safetyknowledge/caution/) — 식·선택 규칙·계산 예(읽음).
- [How to Calculate Safety Distances for Light Curtain Installation (Ferndale Safety)](https://www.ferndalesafety.com/how-to-calculate-safety-distances-for-light-curtain-installation/) — 500 mm 기준(읽음).
- [Cobot speed and separation (APMonitor)](https://apmonitor.com/apps/cobot-safety/instructions.php) — SSM의 vh = 1.6 m/s 예(읽음).
