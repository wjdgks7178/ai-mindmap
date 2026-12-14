# garak 취약점 스캐너

> NVIDIA의 오픈소스 **LLM 취약점 스캐너**. 환각, 데이터 유출, 프롬프트 인젝션, 독성, 탈옥 등 원치 않는 실패가 일어나는지 프로브(시험 프롬프트)를 보내 자동으로 점검하고 실패율을 보고한다.

## 쉽게 말하면
건강검진 항목표다. 정해진 검사(프로브)를 차례로 하고, 이상 소견(실패)이 있는 항목과 비율을 리포트로 받는다. 허가된 대상에만 쓴다.

## 자세히
garak 저장소를 확인했다(Apache-2.0).
- **정의**: "Generative AI Red-teaming & Assessment Kit". 모델 단독뿐 아니라 가드레일·도구를 갖춘 **전체 애플리케이션**도 점검할 수 있다.
- **플러그인**: **Generators**(시험 대상에 연결) · **Probes**(실패를 유도하는 프롬프트) · **Detectors**(응답에서 실패를 판정) · **Buffs**(인코딩·의역·번역 등으로 프롬프트를 변형) · **Harnesses**(프로브와 탐지기를 함께 실행) · **Evaluators**(결과 점수화).
- **설치**: `python -m pip install -U garak`(Python 3.11~3.14 환경).
- **예**: HuggingFace GPT-2를 DAN 11.0 탈옥 프로브로 점검 `python3 -m garak --target_type huggingface --target_name gpt2 --spec probes.dan.Dan_11_0`.
- **보고**: 프로브마다 진행 막대와 탐지기별 결과 행, 바람직하지 않은 응답은 **FAIL**과 실패율, `840/840`처럼 통과 개수. 산출물 3개: `garak.log`(오류·디버깅), 모든 시도를 기록한 **JSONL**, 취약점을 드러낸 시도만 모은 **hit log**.
- 주의: 프로브 통과가 안전을 보증하지 않으며 탐지기도 오판할 수 있다([채점기 오류](#red-team-scorer-error)).

## 그림으로 보기
```mermaid
flowchart LR
  G["Generator: 대상 연결"] --> P["Probe: 시험 프롬프트"]
  P --> R["대상 응답"]
  R --> D["Detector: 실패 판정"]
  D --> E["Evaluator: 점수·리포트"]
```
```mermaid
flowchart TD
  B["Buff: 프롬프트 변형"] --> P2["Probe에 적용"]
```

## 예시
```bash
python -m pip install -U garak
python3 -m garak --target_type huggingface --target_name gpt2 --spec probes.dan.Dan_11_0
```
- 출시 전 점검표에 "garak 프로브 N종 실패율 X% 이하"를 넣고 결과 JSONL을 보관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| garak | 프로브·탐지기 기반 스캐너 |
| [PyRIT](#pyrit) | 공격 전략·시나리오 조율 프레임워크 |
| 벤치마크 | 일반 능력 측정 |
| [자동 레드팀](#automated-red-teaming) | 상위 노드 |

## 더 읽을거리
- [GitHub: NVIDIA/garak](https://github.com/NVIDIA/garak) — 설치와 사용.
