# 조정 가능성(scrutability)

> 조정 가능성은 사용자가 시스템이 자기를 어떻게 이해하고 있는지 **들여다보고, 틀렸으면 고치도록 알릴 수 있는** 성질이다. 추천 설명의 7가지 목표 중 하나이며, 정의는 "사용자가 시스템이 틀렸다고 말할 수 있게 한다"이다.

## 쉽게 말하면
쇼핑 앱이 "당신은 아기 용품에 관심이 많다"고 단정하고 계속 추천한다. 선물 사려고 한 번 검색했을 뿐이다. 조정 가능한 시스템은 "이 추천 이유가 틀렸어요, 빼 주세요"를 누르게 해 주고, 그다음 추천이 실제로 달라진다.

## 자세히
- **정의(Tintarev & Masthoff 표 1, 직접 확인)**: Scrutability — "Allow users to tell the system it is wrong". 일곱 가지 설명 목표([설명의 7가지 목표](#explanation-aims-seven)) 중 하나. 논문은 "목표들이 서로 양립하지 않을 수 있으니 어느 목표를 평가하는지 밝히라"고 강조한다.
- **유래**: 적응형 하이퍼텍스트 연구에서 Czarkowski(박사논문 2006, "A Scrutable Adaptive Hypertext")가 사용자가 개인화 과정을 통제할 수 있는 능력으로 평가했다고 Tintarev(2007)가 인용한다. 검색 요약상 이 용어는 Judy Kay의 사용자 모델 연구에서 비롯됐고, 사용자가 시스템이 가진 자기 모델의 *내용·수집 방식·활용 방식*을 보고 *수정*할 수 있다는 뜻이다(원문 미열람, 2차 요약). 이후 추천 분야에서 "사용자 모델의 수정 가능성"의 뜻으로 쓰인다.
- **설계 요소(일반적 설계 관점, 직접 근거 아님)**: ① 추천 이유 표시(투명성이 선행) ② 틀린 항목·관심사 삭제/수정 UI ③ 수정이 *다음 추천에 반영되는 것*을 보여 줌 ④ 되돌리기.
- **측정**: 사용자가 모델을 고친 횟수, 고친 뒤 추천 만족 변화, 수정 UI 이용 시간(효율성과 충돌) 등. 평가에서는 조정 가능성을 목표로 정했는지 명시해야 한다.
- **한계**: 사용자가 수정하기 귀찮아하면 쓰이지 않는다. 수정이 반영되지 않으면 신뢰가 오히려 떨어질 수 있다(일반 관찰).

## 그림으로 보기
```mermaid
flowchart LR
  R["추천 + 이유 표시"] --> U["사용자: '틀렸어요'"]
  U --> M["사용자 모델 수정"]
  M --> N["다음 추천이 달라짐"]
  N --> V["사용자가 변화를 확인"]
```
```mermaid
flowchart TD
  T["투명성<br/>왜 추천했는지 보임"] --> S["조정 가능성<br/>고칠 수 있음"]
  S --> TR["신뢰 증가 가능"]
```

## 예시
- 영상 서비스의 "이 추천 이유가 맞지 않아요 / 이 관심사 제거" 메뉴.
- 음악 앱에서 "이 곡을 내 취향 학습에서 제외"(예: 아이 재우려고 튼 자장가).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 조정 가능성 | 틀림을 알리고 고침 |
| 투명성 | 어떻게 작동하는지 설명(보기만) |
| 사용자 통제(UI 설정) | 더 넓은 범주, 조정 가능성은 그중 모델 수정 |
| [소비 전후 평가](#pre-post-consumption-rating) | 효과성 평가 방법 |

## 더 읽을거리
- [Tintarev & Masthoff, Evaluating the effectiveness of explanations for recommender systems](https://scispace.com/pdf/evaluating-the-effectiveness-of-explanations-for-recommender-9rlhua1nou.pdf) — 표 1(일곱 목표 정의)과 목표 간 충돌(직접 읽음).
- [Tintarev, Explanations of Recommendations (RecSys 2007)](https://www.macs.hw.ac.uk/~dwcorne/ACMRecSys07/p203-tintarev.pdf) — Czarkowski 연구를 조정 가능성 평가 사례로 인용(직접 읽음).
