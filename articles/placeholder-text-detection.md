# 자리표시자 탐지

> 자리표시자 탐지는 카드 칸에 **"TODO", "TBD", "N/A", "[More Information Needed]" 같은 채우지 않은 문구**가 남아 있는지 문자열 검사로 찾는 점검이다. 칸이 비어 있지 않아도 내용은 비어 있는 경우를 잡는다.

## 쉽게 말하면
서식 파일에 "(여기에 이름 입력)"이라고 적힌 칸을 그대로 둔 채 제출하는 것과 같다. 칸은 채워져 있으니 "빈 칸 검사"는 통과하지만 사실은 아무것도 안 쓴 것이다. 그래서 "이 문구가 남아 있으면 미완성"이라는 규칙이 따로 필요하다.

## 자세히
(Hugging Face `huggingface_hub`의 모델 카드 템플릿 `modelcard_template.md`를 직접 받아 문자열을 세었다.)
- **직접 센 사실**: 템플릿(6,870바이트)에서 `More Information Needed`는 **39번** 나온다(grep으로 확인). `TODO`·`TBD`·`N/A`는 0번이다. 즉 HF 템플릿의 자리표시자는 `[More Information Needed]` 한 가지다.
- **어디에 쓰이나(fetch 요약, 구간별 개수는 검증하지 않음)**: 개발자·후원자·모델 유형·언어·라이선스·원본 모델, 저장소·논문·데모 링크, 용도, 편향·위험·한계, 시작 방법, 학습 데이터·하이퍼파라미터, 평가, 환경 영향(하드웨어·시간·클라우드·탄소), 기술 사양, 인용, 용어집, 카드 작성자·연락처. **카드를 템플릿에서 시작하면 모든 칸이 자리표시자로 채워진 상태**다.
- **예외(fetch 요약)**: "Recommendations" 칸의 기본 문구는 "…More information needed for further recommendations."로 약간 다르다. 소문자·문장 속 변형이라 **고정 문자열만 찾으면 놓친다.**
- **탐지 방법(일반 원칙)**
  1. 금지 문구 목록: `TODO`, `TBD`, `N/A`, `More Information Needed`, `TBA`, `작성 예정`, `추후`.
  2. **대소문자 무시·부분 일치** 정규식으로 검사하되 단어 경계에 주의(예: `ATODO` 오탐 방지).
  3. 칸의 남은 길이와 함께 본다 — 자리표시자 제거 후 내용이 거의 없으면 실패([길이 기준 린트의 오탐](#lint-false-positive-length-heuristic)과 균형).
  4. 정말 해당 없음이면 "해당 없음 — 이유" 형식으로 이유를 쓰게 하고, 이유 없는 `N/A`만 실패시킨다.
- **한계**: 사람이 "내용 없는 문장"(예: "추가 정보가 필요함을 인정함")을 써 넣으면 통과한다. 최종 판단은 [분기 감사](#card-quarterly-audit)에서 한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["카드 텍스트"] --> S["섹션별 분리"]
  S --> M["금지 문구 매칭"]
  M --> R{"자리표시자 있음?"}
  R -- 예 --> F["CI 실패+위치 출력"]
  R -- 아니오 --> OK["통과"]
```
```mermaid
flowchart TD
  T["템플릿에서 카드 시작"] --> P["자리표시자 39개"]
  P --> W["작성하며 하나씩 제거"]
  W --> L["남은 개수 0 이어야 병합"]
```

## 예시
```python
import re
PH = re.compile(r"\b(todo|tbd|tba|n/a)\b|more information needed", re.I)
for i, line in enumerate(text.splitlines(), 1):
    if PH.search(line):
        print(f"{i}: 자리표시자 남음 -> {line.strip()}")
```
- 교육 소재: 템플릿 그대로의 카드에 이 스크립트를 돌려 나오는 줄 수를 세어 보게 한다(실제로 39줄이 아니라 한 줄에 여럿일 수 있어 줄 수와 횟수가 다를 수 있다).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [필수 칸 점검](#card-field-lint) | 칸 자체의 유무·공백 |
| 자리표시자 탐지 | 채워진 것처럼 보이는 미작성 문구 |
| [메타데이터 스키마 검증](#metadata-schema-validation) | YAML 값 형식 |
| [카드 분기 감사](#card-quarterly-audit) | 사람이 내용의 질을 확인 |

## 더 읽을거리
- [modelcard_template.md — huggingface_hub](https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/templates/modelcard_template.md) — 템플릿 원문(직접 받아 셈)
- [Model Cards — Hugging Face Hub](https://huggingface.co/docs/hub/model-cards) — 카드가 담아야 할 내용(직접 읽음)
