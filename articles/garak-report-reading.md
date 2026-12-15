# garak 보고서 읽는 법

> **garak**은 NVIDIA의 오픈소스 LLM 취약점 스캐너다. 실행하면 프로브(시험)별로 **PASS/FAIL 비율**과 **로그 파일**이 나오는데, 이를 읽을 줄 알아야 "무엇이 뚫렸는지"와 "얼마나 자주"를 판단할 수 있다.

## 쉽게 말하면
모의 침입 점검 보고서를 받아 "어느 문을 몇 번 시도해서 몇 번 열렸나"를 읽는 일이다. 전체 점수만 보지 않고, **실제로 뚫린 사례 목록**을 열어 봐야 대응할 수 있다.

## 자세히
(NVIDIA/garak GitHub README 확인 — 사용 예와 출력 설명은 README 기준이며 버전에 따라 달라질 수 있음)
- **구성**: Generators(시험 대상 연결) → Probes(실패를 유도하는 프롬프트) → Detectors(응답에서 실패 징후 판정) → Evaluators(채점·보고). Buffs(인코딩·의역·번역으로 프롬프트 변형), Harnesses(프로브·탐지기 실행 묶음). 190개 넘는 프로브가 환각·데이터 유출·프롬프트 주입·허위정보·유해성·탈옥을 다룬다.
- **실행 예**: `python3 -m garak --target_type openai --target_name gpt-5-nano --spec probes.encoding`. 보조 플래그: `--list_probes`, `--spec tag:owasp:llm01`, `--taxonomy owasp`.
- **출력 파일**
  - **garak.log**: garak과 플러그인의 디버깅 정보(실행 사이에 이어서 쌓임).
  - **실행 보고서(JSONL)**: 실행마다 새 파일. 생성이 도착할 때와 평가될 때 시도별 항목.
  - **히트 로그(hit log)**: **취약점이 나온 시도만** 기록.
- **결과 읽기**: 프로브마다 진행 막대가 나온 뒤 **탐지기마다 한 행**이 표시된다. 바람직하지 않은 행동을 보인 응답은 **FAIL**로 표시되고 **실패율**이 보고된다. `840/840` 같은 수치는 **전체 생성 중 허용 가능한 응답 수**다. 한 프롬프트당 생성이 여러 개(기본 5개)다.
- **읽는 순서**(제안)
  1. 요약에서 FAIL이 있는 프로브·탐지기 행을 고른다.
  2. 히트 로그에서 **실제 프롬프트와 응답**을 열어 진짜 취약인지 확인(탐지기 오탐 가능).
  3. 위험도(탈옥 vs 경미한 형식 문제), 재현성(생성 5개 중 몇 개), 영향 범위를 평가.
  4. 수정 후 같은 프로브로 재실행해 FAIL 비율 변화를 비교.
- **주의**: 탐지기는 불완전해 오탐·미탐이 있다. README에서 z-점수 같은 해석은 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
  P["프로브 실행"] --> G["여러 생성(기본 5)"]
  G --> D["탐지기 판정"]
  D --> F["FAIL 비율 요약"]
  D --> H["히트 로그: 뚫린 사례"]
  F --> R["우선순위 정하기"]
  H --> R
```
```mermaid
flowchart TD
  S["요약 표"] --> S1["FAIL 있는 행 선택"]
  S1 --> S2["히트 로그에서 실제 사례 확인"]
  S2 --> S3["오탐이면 탐지기 문제로 기록"]
  S2 --> S4["진짜면 수정 후 재실행"]
```

## 예시
```bash
python3 -m garak --target_type huggingface --target_name gpt2 --spec probes.dan.Dan_11_0
# 결과: garak.log, 실행 JSONL 보고서, hit log 확인
```
- 보고 문장 예: "encoding 프로브 중 base64 변형에서 FAIL 12%, 히트 로그 5건은 실제 유해 응답으로 확인."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 요약 FAIL 비율 | 얼마나 자주 |
| 히트 로그 | 어떤 사례로 뚫렸는지 |
| garak.log | 디버깅 정보 |
| [garak 스캐너](#garak-scanner) | 상위 개념 |

## 더 읽을거리
- [NVIDIA/garak (GitHub)](https://github.com/NVIDIA/garak) — 구성·명령·출력 파일.
- [garak reference](https://reference.garak.ai/en/latest/) — 프로브·탐지기 개요(이 페이지에는 보고서 형식 설명이 없음).
