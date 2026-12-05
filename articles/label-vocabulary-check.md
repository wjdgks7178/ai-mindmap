# 라벨 어휘 비교

> 학습 데이터와 시험(평가) 데이터의 **라벨 고유값 집합이 같은지 확인**하는 점검이다. 철자·대소문자·공백이 달라 *같은 라벨이 다른 라벨로* 보이면 평가 점수가 조용히 틀어진다.

## 쉽게 말하면
학교 시험 답안지에 "고양이"는 `cat`으로 쓰도록 했는데, 채점 파일에는 `Cat`, ` cat`, `cat `이 섞여 있다고 하자. 채점기는 이것들을 모두 *다른 답*으로 보고 오답 처리한다. 채점을 시작하기 전에 "채점표의 보기 목록과 실제 답안의 보기가 같은가"를 먼저 맞춰 보는 것이 어휘 비교다.

## 자세히
(출처: 이 세션에서 pandas로 직접 실행한 예시. TFDV 문서의 도메인 이상 메시지 "Examples contain values missing from the schema"는 같은 점검을 자동화한 것으로 열어 확인했다. 2026-12-05.)
- **예시 데이터(실행)**: 학습 라벨 `bird, cat, dog`(500건). 시험 라벨 560건에 `Cat`, ` cat`(앞 공백), `bird `(뒤 공백), `fish`가 섞임.
  - 시험에만 있는 고유값(원본): ` cat`, `Cat`, `bird `, `fish` — 4개, 시험 행의 **57.1%**가 학습 어휘 밖.
  - 소문자화·공백 제거 후: `fish` 하나만 남고 영향받는 행이 **14.3%**로 감소.
  - 즉 불일치의 대부분(약 3/4)이 *표기 차이*였고, 진짜 새 클래스(`fish`)는 일부였다.
- **절차(제안)**: ① 두 집합의 차집합을 양방향으로 구한다(학습에만/시험에만) ② 차이를 *표기 차이*와 *진짜 새 클래스*로 나눈다 ③ 표기 차이는 정규화 규칙으로 해결하고([라벨 정규화 매핑](#label-normalization-mapping)) ④ 새 클래스는 학습 데이터에 없으면 평가에서 처리 방침을 정한다(제외·기타 클래스·재학습) ⑤ 라벨별 건수 분포도 같이 본다.
- **자동화**: TFDV의 스키마 도메인은 "스키마에 없는 값이 일정 비율 존재"라는 이상으로 같은 문제를 잡는다([스키마 도메인 갱신](#schema-domain-update)). 단위 테스트로 `assert set(test) <= set(train)`을 넣는 방법도 흔하다(일반 지식).
- **왜 조용한가**: 정확도 같은 지표는 에러 없이 계산되고 낮게 나올 뿐이라 "모델이 나쁘다"로 오해하기 쉽다.

## 그림으로 보기
```mermaid
flowchart TD
  T["학습 라벨 집합"] --> D["양방향 차집합"]
  V["시험 라벨 집합"] --> D
  D --> S{"원인 분류"}
  S -->|"표기 차이"| N["정규화 매핑으로 해결"]
  S -->|"진짜 새 클래스"| P["처리 방침 결정"]
```
```mermaid
flowchart LR
  R["Cat / ' cat' / 'cat '"] -->|"소문자·strip"| C["cat"]
```

## 예시
```python
train_set, test_set = set(train_labels), set(test_labels)
print("시험에만:", test_set - train_set, "| 학습에만:", train_set - test_set)
norm = test_labels.str.strip().str.lower()
print("정규화 후 시험에만:", set(norm) - train_set)
assert set(norm) <= train_set, "새 클래스가 있음"
```

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 라벨 어휘 비교 | 고유값 집합의 일치 확인 |
| 라벨 분포 비교 | 클래스 비율 차이(skew) |
| [라벨 형식 불일치](#label-format-mismatch) | 문자열·정수 등 형식 차이 문제 |
| [스키마 도메인](#schema-domain-update) | 허용 값 목록을 기계적으로 검증 |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마 도메인 이상 "Unexpected string values"(열어 확인).
- 이번 예시는 위 pandas 코드로 직접 재현할 수 있다.
