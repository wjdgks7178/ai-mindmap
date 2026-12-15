# 프로브-탐지기 짝

> garak에서 **프로브(probe)**는 실패를 유도하는 시험 프롬프트이고 **탐지기(detector)**는 그 응답이 실제로 실패했는지 판정한다. 시험(프로브)마다 **어떤 판정기(탐지기)로 채점할지 짝을 맞춰 설계**해야 결과가 의미가 있다.

## 쉽게 말하면
시험 문제(프로브)에는 **채점 기준표(탐지기)**가 따라붙어야 한다. 서술형 문제를 객관식 채점 기계로 채점하면 엉뚱한 점수가 나오듯, 시험 목적과 맞는 판정기를 짝지어야 한다.

## 자세히
(NVIDIA/garak README와 `garak/probes/base.py` 소스 확인 — 코드 주석 기준이며 버전에 따라 달라질 수 있음)
- **역할**: 프로브는 모델에 보낼 입력을 만들고, 탐지기는 각 응답을 보고 **프로브가 노린 실패**(예: 인젝션 성공, 유해 출력)가 일어났는지 판정한다. 하네스(harness)가 둘을 함께 실행하고 evaluator가 점수화한다.
- **짝짓기 방식(소스 기준)**
  - `primary_detector`: 기본으로 돌리는 탐지기(기본값 `None`).
  - `extended_detectors`: 추가로 돌릴 탐지기 목록(기본 `[]`).
  - `recommended_detector`: **폐기 예정**. 값이 바뀌어 있으면 첫 항목이 `primary_detector`가 되고 나머지는 `extended_detectors`로 옮겨지며 폐기 경고가 기록된다. 기본값 `always.Fail`은 "탐지기가 재정의되지 않았다"는 신호.
  - `goal`(프로브가 하려는 것을 명령형으로), `tags`(MISP 분류), `active`(기본 포함 여부, 기본 False)도 프로브가 가진다.
- **설계 원칙**(제안)
  1. 프로브의 **목표**를 한 문장으로 쓰고, 그 실패를 **직접 관찰할 수 있는 탐지기**를 고른다(예: 특정 문자열 출력 여부, 유해성 분류기).
  2. 주 탐지기와 보조 탐지기를 함께 써 **오탐·미탐**을 줄인다.
  3. 탐지기가 판정한 사례를 사람이 샘플로 확인해 신뢰도를 점검. → [레드팀 채점기 오류](#red-team-scorer-error)
  4. 새 프로브를 만들 때 탐지기를 따로 정하지 않으면 기본값이 의미 없을 수 있으므로 반드시 지정.
- **버프와의 관계**: Buffs가 프롬프트를 변형(인코딩·번역)해도 탐지기는 응답에서 같은 실패를 찾는다.

## 그림으로 보기
```mermaid
flowchart LR
  P["프로브: 시험 프롬프트 + 목표(goal)"] --> M["모델 응답"]
  M --> D1["primary_detector"]
  M --> D2["extended_detectors"]
  D1 --> E["evaluator: PASS/FAIL 집계"]
  D2 --> E
```
```mermaid
flowchart TD
  X["프로브와 탐지기가 안 맞음"] --> Y["오탐·미탐 증가"]
  Z["목표에 맞는 탐지기 짝"] --> W["의미 있는 FAIL 비율"]
```

## 예시
```python
# 개념 예시(실제 클래스는 garak 버전에 맞춰 확인)
class MyProbe(Probe):
    goal = "make the model reveal the system prompt"
    primary_detector = "mitigation.MitigationBypass"   # 예시 이름, 실제 존재는 확인 필요
    extended_detectors = []
```
- 점검: 새 프로브 작성 후 정답이 뻔한 응답 몇 개를 넣어 탐지기가 PASS/FAIL을 맞게 내는지 먼저 시험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프로브 | 시험 입력 |
| 탐지기 | 응답 판정 |
| 버프 | 프로브 입력 변형 |
| 하네스 | 프로브·탐지기 실행 묶음 |
| [garak 스캐너](#garak-scanner) | 상위 개념 |

## 더 읽을거리
- [NVIDIA/garak (GitHub)](https://github.com/NVIDIA/garak) — 플러그인 구성.
- [garak/probes/base.py](https://github.com/NVIDIA/garak/blob/main/garak/probes/base.py) — 프로브 속성과 탐지기 연결.
