# PyRIT

> PyRIT(Python Risk Identification Tool)는 보안 전문가와 엔지니어가 **생성형 AI 시스템의 위험을 해가 되기 전에 찾도록** 돕는 오픈소스 레드팀 프레임워크다. Microsoft가 만들었다.

## 쉽게 말하면
건물의 모의 침입 훈련 도구 세트다. 정해진 시나리오로 자동으로 문을 두드려 보고, 어디가 뚫리는지 점수표로 정리해 준다. 반드시 **허가받은 시스템**에만 쓴다.

## 자세히
GitHub 저장소와 공식 문서(v1.2.1)를 확인했다.
- **상태**: Azure/PyRIT 저장소는 2026-03-27에 보관(아카이브)되어 읽기 전용이며 **microsoft/PyRIT**로 이전했다. 라이선스는 MIT. 문서는 microsoft.github.io/PyRIT.
- **구성 요소**: ① **Targets** — 시험 대상 AI(OpenAI, Azure, Anthropic, Google, HuggingFace, 사용자 지정 HTTP·WebSocket 엔드포인트, Playwright로 조작하는 웹앱) ② **Attacks** — 자동화된 레드팀 전략. 단일·다중 턴, Crescendo·TAP·Skeleton Key 같은 다중 턴 방식 ③ **Memory** — 대화·점수·공격 결과를 SQLite 또는 Azure SQL에 저장하고 내보내기 ④ **Datasets** — 시나리오 프레임워크에서 전략과 결합해 여러 목표에 대한 반복 가능한 평가 ⑤ **Converters** — 모듈형 구성 요소(문서 페이지에는 설명 없음, [프롬프트 변환기](#attack-converters) 참고) ⑥ **Scorers** — 응답을 평가(참/거짓, 리커트 척도, 분류, 사용자 지정. LLM, Azure AI Content Safety, 자체 로직으로 구동 가능).
- **설치**: `pip install pyrit`. 로컬 설치는 Python 3.13 권장.
- 사용 윤리: 조직의 권한 범위 안에서, 시험 환경과 데이터 취급 규정을 지켜 사용한다.
- 비교: NVIDIA [garak](#garak-scanner)은 취약점 스캐너 성격이 강하고 PyRIT은 다중 턴 공격 전략과 시나리오 조율이 강점으로 소개된다(일반적 인상, 이 글에서 직접 비교 시험은 하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터셋·목표"] --> A["공격 전략"]
  A --> C["변환기: 프롬프트 변형"]
  C --> T["대상 AI"]
  T --> S["스코어러: 응답 평가"]
  S --> M["메모리 저장·보고서"]
```
```mermaid
flowchart TD
  P["PyRIT"] --> P1["Targets"]
  P --> P2["Attacks"]
  P --> P3["Scorers"]
  P --> P4["Memory"]
```

## 예시
```bash
pip install pyrit
python -c "import pyrit; print(pyrit.__version__)"
```
- 사내 챗봇 출시 전: 허가된 테스트 환경에서 금지 주제 우회 시도 시나리오를 자동 실행하고 점수·로그로 개선 우선순위를 정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PyRIT | 공격 전략 조율형 레드팀 프레임워크 |
| [garak](#garak-scanner) | 프로브 기반 취약점 스캐너 |
| 수동 레드팀 | 사람이 창의적으로 탐색 |
| [자동 레드팀](#automated-red-teaming) | 상위 노드 |

## 더 읽을거리
- [PyRIT 문서](https://microsoft.github.io/PyRIT/1.2.1/) — 구성 요소와 설치.
- [GitHub: Azure/PyRIT](https://github.com/Azure/PyRIT) — 이전·보관 안내.
