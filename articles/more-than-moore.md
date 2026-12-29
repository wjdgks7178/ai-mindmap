# More than Moore

> 트랜지스터를 더 작게 만드는 **More Moore**와 달리, 센서·RF·아날로그·MEMS처럼 **미세화로 좋아지지 않는 기능을 한 시스템에 같이 집적해 가치를 높이는** 방향. 무어의 법칙이 느려지면서 중요해졌다.

## 쉽게 말하면
가게를 더 크게 짓는 것(More Moore)이 어려워지면, 한 가게에서 커피·책·택배·세탁을 같이 하면서 손님 가치를 높이는 것(More than Moore)이 된다. 칩도 연산뿐 아니라 센서·통신·전력 기능을 한 패키지에 합친다.

## 자세히
(검색 결과 요약 기반. Wikipedia 페이지는 열리지 않았고 ITRS 백서 PDF는 직접 열지 못했다. 정확한 정의는 원문 확인이 필요하다.)
- **기원**: "More than Moore"는 ITRS의 **2005년판**에서 소개됐다고 여러 자료가 서술한다(일부 자료는 논의가 2006년에 시작됐다고 하여 출처마다 다르다). "More Moore"와 함께 **기능 다양화(functional diversification)**의 두 갈래로 제시됐다.
- **개념**: 무어의 법칙으로 크기가 줄지 않지만 다른 방식으로 가치를 더하는 기능(RF 프런트엔드, 아날로그 회로, 바이오칩, 센서, MEMS, 평판 디스플레이 등)을 IC 산업의 범위에 더한다. 이후 ITRS 시기 백서는 **디지털과 비디지털 요소의 이종 집적**을 이 영역의 특징으로 설명하고, 미세화만이 아니라 **다기능 이종 시스템 해법**이 필요한 시스템을 목표로 삼는다고 한다.
- **이종 집적과 패키징**: 2020 IRDS 요약은 More than Moore와 패키징 집적을 2012년 ITRS가 **미래 이종 집적의 기반**으로 정의했다고 서술한다. 칩렛, 2.5D/3D 패키징, HBM 메모리 적층 등이 오늘의 구체 사례로 거론된다(일반 서술, 이번에 출처로 직접 확인하지는 않음).
- **More Moore와의 비교**: ITRS 2.0(2014)에서 "More Moore"는 CMOS 미세화 지속, 별도 주제로 Beyond CMOS와 이종 집적이 있었다(Wikipedia ITRS 문서).
- **직접 계산한 장난감(이 루틴, 2026-12-29, 가상 수치)**: 한 세대 미세화로 연산 성능이 +30% 오르는 데 개발비 10이 든다고 하자. 같은 비용 10으로 센서와 연산을 한 패키지로 통합해 전체 시스템 지연이 40% 줄고 시스템 소비전력이 25% 준다면 응용 측면의 가치는 오히려 더 클 수 있다. 어느 쪽이 나은지는 응용에 달렸다. (수치는 가정.)
- **AI와의 연결**: AI 가속기에서 HBM 적층과 칩렛 패키징은 연산 코어의 미세화 못지않게 성능을 좌우한다. 데나드 스케일링이 끝난 뒤의 성능 확장 경로다. → [데나드 스케일링](#dennard-scaling)

## 그림으로 보기
```mermaid
flowchart LR
  MM["More Moore: 미세화"] --- X["기능 다양화"]
  MtM["More than Moore: 이종 기능 집적"] --- X
  X --> S["시스템 가치 향상"]
```
```mermaid
flowchart TD
  C["디지털 연산 칩"] --> P["패키지 안에서 통합"]
  S["센서"] --> P
  R["RF·통신"] --> P
  M["메모리 (HBM)"] --> P
  P --> SY["이종 집적 시스템"]
```

## 예시
스마트워치 SoC는 CPU 코어만이 아니라 심박 센서, 블루투스 RF, 전력 관리 회로를 한 모듈에 합친다. 이 모듈은 최첨단 미세 공정이 아닌 성숙 공정의 센서·RF 칩과 연산 칩을 패키징으로 묶어 만든다. (교육용 설명)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| More Moore | 트랜지스터 미세화 계속 |
| More than Moore | 미세화와 다른 방식으로 기능·가치 확대 |
| Beyond CMOS | CMOS를 대체할 새 소자 연구 |
| [반도체 로드맵](#semiconductor-roadmap) | 이 구분을 공식화한 조율 문서 |

## 더 읽을거리
- [More than Moore (ITRS 백서)](https://www.itrs2.org/uploads/4/9/7/7/49775221/irc-itrs-mtm-v2_3.pdf) — 정의 원문(검색 결과로 확인, 직접 열람하지 못함).
- [IRDS 2020 Executive Summary](https://irds.ieee.org/images/files/pdf/2020/2020IRDS_ES.pdf) — 이종 집적 정의 서술(검색 요약만 확인).
- [International Technology Roadmap for Semiconductors (Wikipedia)](https://en.wikipedia.org/wiki/International_Technology_Roadmap_for_Semiconductors) — More Moore 구분(직접 읽음).
