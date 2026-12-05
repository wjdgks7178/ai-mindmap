# AI 칩 종속성

> AI 개발 소프트웨어가 특정 칩 제조사의 플랫폼(예: CUDA)에 묶여, 다른 칩으로 옮기려면 큰 전환 비용이 드는 상태.

## 쉽게 말하면
한 회사 프린터에 맞는 전용 잉크만 쓸 수 있으면 프린터를 바꾸기 어려운 것과 같다. AI 코드와 라이브러리가 한 회사 GPU 위에 쌓일수록 다른 회사 칩으로 갈아타기 어려워진다.

## 자세히
- **벤더 종속(Wikipedia 「Vendor lock-in」)**: 고객이 한 공급자의 제품에 의존해 상당한 전환 비용 없이는 다른 곳으로 옮길 수 없는 경제적 상태. 시장 지배력의 한 형태이며 진입 장벽을 만들 수 있다. 유형은 독점적(한 공급자가 시장을 통제), 집단적(함께 묶임, 네트워크 효과), 기술 종속(QWERTY 자판처럼 사회 전반의 의존).
- **일반 예(문서)**: Microsoft Windows API의 "큰 전환 비용", Apple의 초기 iTunes DRM, 클라우드의 플랫폼·데이터·관리 도구 종속, 독점 프린터 카트리지 등.
- **AI 칩 맥락**: [CUDA](#cuda)는 Nvidia GPU에서만 돌며 라이브러리 생태계가 두텁다. 대안으로 AMD의 [ROCm](#rocm), Intel oneAPI, CUDA 코드를 다른 하드웨어에서 돌리려는 HIP·ZLUDA·chipStar·SCALE 같은 프로젝트가 있다(CUDA 문서 서술).
- **완화(문서 서술)**: 개방형 표준과 대체 선택지로 시스템의 적응성을 유지하고 결정을 미룬다. 클라우드는 공통 표준과 이기종·다중 벤더 환경을 권한다.
- **하드웨어 맥락**: 가속기는 유연성과 효율성의 절충이다. 범용 CPU에서 완전 맞춤형 ASIC으로 갈수록 효율이 크게 오르지만 유연성이 줄고 설계 변경이 어렵다(Wikipedia 「Hardware acceleration」). [TPU](#tpu)는 전용 ASIC의 사례.
- 판단: 실제 전환 비용은 사용 프레임워크·커널 맞춤화 정도에 따라 크게 달라 팀마다 측정해야 한다(해석).

## 그림으로 보기
```mermaid
flowchart TB
    A["AI 코드·라이브러리"] --> C["CUDA 생태계"] --> N["Nvidia GPU"]
    A -.전환 비용.-> R["ROCm 등 대안"]
```

```mermaid
flowchart LR
    G["범용 CPU<br/>유연성↑ 효율↓"] --> GPU["GPU"] --> T["TPU·ASIC<br/>효율↑ 유연성↓"]
```

## 예시
- 클라우드 조달: 모델 학습 코드가 CUDA 전용 커널을 얼마나 쓰는지 점검해 다른 칩 인스턴스를 대안으로 검토.
- 교육: 사무실 소프트웨어 사례(파일 형식 종속)와 비교해 종속 개념을 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 벤더 종속 | 전환 비용으로 묶임 |
| 독점 | 시장 지배 구조. 종속은 고객 측 상태 |
| 이식성 | 다른 환경으로 옮길 수 있는 정도 |

## 더 읽을거리
- [Vendor lock-in (Wikipedia)](https://en.wikipedia.org/wiki/Vendor_lock-in) — 유형·사례·완화.
- [Hardware acceleration (Wikipedia)](https://en.wikipedia.org/wiki/Hardware_acceleration) — 유연성과 효율의 절충.
