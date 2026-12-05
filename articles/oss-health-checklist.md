# 오픈소스 건강 점검표

> 오픈소스를 도입하기 전에 **"아직 살아 있는 프로젝트인가"를 몇 가지 객관적 신호로 점검**하는 목록이다. 별 개수나 유명세가 아니라 마지막 릴리스·보관 여부·호환 범위·실제 동작을 본다.

## 쉽게 말하면
중고차를 살 때 외관(별 개수)만 보지 않고 정비 기록(릴리스 이력), 단종 여부(보관 상태), 부품 호환(의존성 범위), 시동(스모크 테스트)을 확인하는 것과 같다.

## 자세히
(출처: GitHub PAIR-code/facets README와 PyPI의 facets-overview·great-expectations 메타데이터를 열어 확인하고, 이 세션의 실행 결과를 덧붙임. 2026-12-05. great-expectations의 최신 업로드 날짜는 페이지가 잘려 확인하지 못했다.)
- **점검 항목과 facets-overview 사례**:

| 항목 | 확인 방법 | facets-overview (이번 확인) |
|---|---|---|
| 보관(archived) 여부 | 저장소 상단 배너·README | 저장소는 **2024-07-27부로 보관(읽기 전용)**(README) |
| 마지막 릴리스 날짜 | PyPI 릴리스 이력 | 최신 **1.1.1, 2023-05-24**. 그 전은 2023-02월 |
| 의존성 범위 | PyPI `requires_dist` | numpy ≥1.16.0, pandas **≥0.22.0**(상한 없음), protobuf ≥3.20.0 |
| 지원 파이썬 | `requires_python` | 지정되지 않음(비어 있음) |
| 분류자(개발 상태) | PyPI classifiers | 없음 |
| 알려진 제약 | README·이슈 | Chrome 전용 이슈 |
| 실제 동작 | 스모크 테스트 | pandas 3.0.5에서 **FAIL**, pandas 2.3.3에서 PASS |

- **읽는 법**: 의존성 하한만 있고 상한이 없는 *오래된* 패키지는 시간이 지나 최신 라이브러리와 충돌할 위험이 높다. facets-overview는 보관 상태 + 마지막 릴리스 3년 가까이 지남 + pandas 상한 없음 + 실제 실패까지 신호가 일관된다.
- **비교(일반 대조)**: great-expectations는 이 세션에서 1.25.0으로 설치·동작 확인(스모크 PASS)했고 PyPI 정보상 `requires_python`이 `<3.15,>=3.10`으로 *상·하한을 명시*한다. 상·하한 명시는 호환 범위를 사용자에게 알리는 좋은 신호다(해석은 일반 지식).
- **더 볼 항목(제안, 이번에 확인하지 않음)**: 최근 커밋 빈도, 이슈·PR 응답 시간, 유지보수자 수, 포크 활성도, 보안 권고 이력, 라이선스.
- **판정(제안)**: 신호가 나쁘면 *도입 보류*, *대체 도구*, *전용 환경에서 상한 고정*([의존성 상한 고정](#pin-upper-bound-dependency)) 중에서 선택하고, 선택한 근거를 문서로 남긴다.

## 그림으로 보기
```mermaid
flowchart TD
  C["후보 오픈소스"] --> A{"보관됨?"}
  A -->|"예"| R["강한 경고"]
  A -->|"아니오"| L{"최근 릴리스·활동?"}
  L --> D{"의존성 상한·하한 명시?"}
  D --> S["스모크 테스트"]
  S --> V["도입 / 상한 고정 / 대체"]
```
```mermaid
flowchart LR
  P["별 개수·유명세"] -.->|"약한 신호"| H["건강 상태"]
  Q["릴리스·호환 범위·실행"] --> H
```

## 예시
```bash
pip download facets-overview --no-deps -d /tmp/x >/dev/null   # 메타데이터만 확인
pip index versions facets-overview 2>/dev/null | head -2       # 버전 목록
python smoke_test.py                                           # 실제 동작 확인
```

## 헷갈리는 것과 비교
| 신호 | 의미 | 한계 |
|---|---|---|
| 별 개수 | 인기 | 유지보수 상태를 말해 주지 않음 |
| 마지막 릴리스 | 활동성 | 안정된 성숙 프로젝트는 릴리스가 드물 수 있음 |
| 보관(archived) | 공식적 종료 | 대체 포크가 있을 수 있음 |
| [의존성 스모크 테스트](#dependency-smoke-test) | 지금 동작 여부 | 기본 동작만 확인 |

## 더 읽을거리
- [PyPI — facets-overview](https://pypi.org/project/facets-overview/) — 릴리스 날짜와 의존성(JSON 메타데이터 열어 확인).
- [PAIR-code/facets (GitHub)](https://github.com/PAIR-code/facets) — 보관 상태와 알려진 이슈(열어 확인).
