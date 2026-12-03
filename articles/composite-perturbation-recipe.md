# 합성 변형 레시피

> 오타·띄어쓰기·단어 삭제 같은 **여러 변형을 순서대로 이어 한 번에 적용**하는 설정(레시피)이다. 모델 평가를 변형 종류마다 따로 돌리지 않고, 한 번에 여러 종류의 흔들림을 커버한다.

## 쉽게 말하면
요리 레시피처럼 "1) 키보드 이웃 글자로 몇 개 바꾼다 → 2) 단어 몇 개를 지운다 → 3) 띄어쓰기를 흐트러뜨린다"를 순서대로 적어 둔 것이다. 매번 같은 순서·같은 양으로 만들면 누가 돌려도 같은 시험지가 나온다. 재료(변형)와 양(확률)을 적어 두는 것이 핵심이다.

## 자세히
- **단일 변형 vs 합성**: 단일 변형은 "오타만"처럼 원인을 분리해 볼 때 좋다. 합성은 실제 입력이 한 가지 문제만 갖지 않는다는 점을 반영하고, 평가 횟수를 줄인다. 대신 점수가 떨어졌을 때 **어느 변형 때문인지 가려내기 어렵다**. 그래서 보통 단일 변형 결과를 먼저 보고, 합성은 종합 점검용으로 쓴다.
- **라이브러리 예(직접 읽음)**: 파이썬 증강 라이브러리 **nlpaug**의 README는 여러 증강기를 잇는 파이프라인(`Flow`)을 두 종류로 소개한다. `Sequential`은 목록의 증강 함수를 **순서대로** 적용하고, `Sometimes`는 일부를 **무작위로** 적용한다. 문서 예시는 `naf.Sequential([nac.RandomCharAug(), naw.RandomWordAug()])`로 글자 단위 증강기 뒤에 단어 단위 증강기를 잇는다. 글자 단위 증강기로는 키보드 이웃 오타를 흉내 내는 `KeyboardAug`, OCR 오류를 흉내 내는 `OcrAug`, 삽입·치환·교환·삭제를 무작위로 하는 `RandomAug`가 있다고 적혀 있다. (`aug_p` 같은 비율 인자의 정확한 정의는 확인한 페이지에 없어 적지 않는다.)
- **NL-Augmenter(직접 읽음)**: 여러 사람이 변형을 기여하는 저장소로, 변형마다 폴더가 있고 `generate` 메서드를 구현한다. 필터는 `filter` 메서드로 데이터 부분집합을 고른다. 읽은 페이지에는 변형을 서로 **연결하는 방법은 적혀 있지 않았다**.
- **레시피에 적을 것(일반 원칙)**: ① 변형 목록과 적용 순서 ② 각 변형의 강도(확률) ③ 시드 ④ 사용한 라이브러리 버전 ⑤ 적용 단위(글자·단어·문장). 순서가 결과를 바꾼다. 예를 들어 "삭제 후 치환"과 "치환 후 삭제"는 최종 문장이 다르다.
- **강도 관리**: 변형을 세 개 이어 각각 10%면 전체 변형 정도는 한 변형 30%와 같지 않다. 합성 후 **원문과 얼마나 달라졌는지**(편집 거리 등)를 재서 보고하는 편이 안전하다.
- **의미 보존 확인**: 합성이 심해지면 질문의 뜻이 바뀌어 정답 자체가 달라질 수 있다. 일부를 사람이 검수하거나 자동 점검을 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  O["원문"] --> A["1. 키보드 오타 5%"]
  A --> B["2. 단어 삭제 3%"]
  B --> C["3. 띄어쓰기 흐트러뜨림"]
  C --> M["변형된 시험 입력"]
  M --> E["모델 평가 1회"]
```
```mermaid
flowchart TD
  R["합성 레시피 기록"] --> R1["변형 목록과 순서"]
  R --> R2["각 강도"]
  R --> R3["시드·버전"]
  R --> R4["원문과의 편집 거리"]
```

## 예시
```python
import nlpaug.flow as naf
import nlpaug.augmenter.char as nac
import nlpaug.augmenter.word as naw

flow = naf.Sequential([nac.KeyboardAug(), naw.RandomWordAug(action="delete")])
noisy = flow.augment("Please cancel my order and refund the payment")
```
- 업무 장면: 챗봇 평가에서 "오타 + 단어 누락"이 함께 있는 입력까지 통과하는지 한 번에 점검하고, 실패하면 단일 변형으로 쪼개 원인을 찾는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 합성 변형 레시피 | 여러 변형을 이은 하나의 설정 |
| [텍스트 오타 변형](#text-typo-perturbation) | 변형 한 종류 |
| [오타 비율 스윕](#typo-rate-sweep) | 한 변형의 강도를 바꿔 곡선을 그림 |
| [변형 강도 단계](#perturbation-severity-levels) | 약·중·강 같은 등급 정의 |

## 더 읽을거리
- [nlpaug (GitHub)](https://github.com/makcedward/nlpaug) — Sequential·Sometimes 파이프라인, 글자 단위 증강기 소개(직접 읽음).
- [nlpaug Sequential 문서](https://nlpaug.readthedocs.io/en/latest/flow/sequential.html) — Sequential 생성 방법(직접 읽음).
- [NL-Augmenter (GitHub)](https://github.com/GEM-benchmark/NL-Augmenter) — 변형·필터 기여 구조(직접 읽음).
