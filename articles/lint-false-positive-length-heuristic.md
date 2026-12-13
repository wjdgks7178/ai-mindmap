# 길이 기준 린트의 오탐

> "칸 내용이 N자 미만이면 비었다"는 길이 기준 점검은 만들기 쉽지만 **정상적으로 짧은 칸을 잘못 걸러낸다**(오탐). 실제 Hugging Face 카드를 세어 보니 짧은 칸에는 "English", "MIT License" 같은 정답과 "N/A", "TODO" 같은 미작성이 섞여 있었다.

## 쉽게 말하면
주소 칸에 "서울"이라고만 써도 값은 맞다. 글자 수 검사는 "서울"을 불합격시키고, 실제로 아무 정보 없는 "아래 참조 ㅇㅇㅇㅇㅇㅇㅇㅇㅇ"는 통과시킬 수 있다. 길이는 내용의 질과 별개다.

## 자세히
(이 지도의 [카드 필수 칸 점검](#card-field-lint) 글이 처음 겪은 오탐을 이어, 이 루틴이 2026-12-13에 Hugging Face 인기 데이터셋 카드(좋아요 상위 400개 중 README를 받은 카드)에서 **직접 센 것**이다.)
- **측정 대상**: 제목이 `Other Known Limitations`, `Limitations`, `Discussion of Biases`, `Social Impact of Dataset`, `Supported Tasks and Leaderboards`, `Languages`, `Licensing Information`, `Citation Information`인 칸 **419개**. HTML 주석은 제거했다.
- **결과**: 템플릿 문구(`More Information Needed`)가 있는 칸 119개를 빼면 **내용이 있는 칸은 300개**였다. 이 300개 중

| 길이 기준 | 걸리는 칸 | 내용 있는 칸 대비 |
|---|---|---|
| 8자 미만 | 9 | 3.0% |
| 15자 미만 | 16 | 5.3% |
| 30자 미만 | 43 | 14.3% |
| 50자 미만 | 55 | 18.3% |

  30자 기준이면 내용 있는 칸의 **14%가 걸린다.** 그 짧은 칸 중에는 **정답**("English", "English (`en`).", "The data are in Chinese.", "MIT License", "License CC-BY-4.0.", "Question Answering.")과 **미작성 표시**("N/A", "TODO")가 함께 있었다.
- **다른 발견: 템플릿 문구가 하나가 아니다**: `More Information Needed` 외에 **`[Needs More Information]`** 같은 변형이 실제로 여럿 있었다. 한 가지 문구만 찾는 점검은 이것을 놓친다([자리표시자 탐지](#placeholder-text-detection)).
- **더 나은 점검(일반 원칙)**: ① 칸 종류별 규칙 — `Languages`·`License`는 짧아도 되므로 길이 기준을 쓰지 않고 **허용 값 목록**으로 검사, `Limitations`·`Biases`는 길이와 자리표시자를 함께 검사 ② 금지 문구 목록을 여러 변형으로 확장 ③ 길이 기준은 "경고"로만 쓰고 실패시키지 않거나 칸별로 다른 값을 쓴다 ④ 오탐 사례를 모아 규칙을 고친다.
- **한계**: 표본은 인기 카드로 편향됐고 제목 정규식은 다른 표기를 놓친다. 비율은 경향이다.

## 그림으로 보기
```mermaid
flowchart TD
  L["길이 < 30자"] --> A["정답: English · MIT License"]
  L --> B["미작성: N/A · TODO"]
  A --> X["오탐(정상인데 걸림)"]
  B --> Y["정탐"]
```
```mermaid
flowchart LR
  F["칸 종류"] --> S["짧아도 되는 칸<br/>허용 값 목록 검사"]
  F --> T["서술 칸<br/>길이+자리표시자 검사"]
```

## 예시
```python
SHORT_OK = {"Languages", "Licensing Information"}
if section in SHORT_OK:
    check_allowed_values(body)
else:
    check_placeholder(body); warn_if_short(body, 30)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 길이 기준 | 거칠고 오탐·미탐이 있음 |
| 허용 값 목록 검사 | 짧은 정답 칸에 적합 |
| [자리표시자 탐지](#placeholder-text-detection) | TODO·N/A·템플릿 문구 확인 |
| [카드 필수 칸 점검](#card-field-lint) | 이 점검들을 모은 틀 |

## 더 읽을거리
- [modelcard_template.md — huggingface_hub](https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/templates/modelcard_template.md) — 템플릿 자리표시자(직접 받아 셈)
- [Hugging Face Hub API — datasets 목록](https://huggingface.co/api/datasets?sort=likes&direction=-1&limit=5) — 표본 출처(실제 호출로 확인)
