# Snorkel Preprocessor

> 여러 라벨링 함수(LF)가 함께 쓰는 "데이터 한 건 → 가공된 데이터 한 건" 변환 단계다. 감성 점수나 문장 구조 분석처럼 비싼 처리를 한 번만 하고 결과를 캐시해 여러 LF가 나눠 쓰게 한다.

## 쉽게 말하면
여러 심사위원이 같은 논문을 심사하는데 매번 논문을 처음부터 번역하게 하면 낭비다. 번역(전처리)을 한 번 해 두고 모두가 그 번역본을 보게 하는 것이 Preprocessor다.

## 자세히
(Snorkel 소스코드 `preprocess/core.py`·`nlp.py`와 공식 스팸 튜토리얼 소스를 직접 읽고 확인. 호출 횟수 수치는 이 환경에서 계산.)
- **정의(소스 docstring)**: 전처리기는 라벨링 파이프라인에서 데이터 포인트를 데이터 포인트로 바꾸는 매핑이다. LF 같은 Snorkel 연산이 공통 전처리를 공유해 라벨링 논리를 쓰기 쉽게 한다. 간단한 예는 기사의 제목과 본문을 이어 붙이는 것이다.
- **만드는 법**: 함수에 `@preprocessor(...)` 데코레이터를 붙인다. LF는 `@labeling_function(pre=[전처리기, ...])`로 전처리기를 연결해 변환·보강된 데이터 위에서 규칙을 쓴다. 전처리기를 `pre=`로 이어 붙일 수 있다.
- **memoize**: `@preprocessor(memoize=True)`이면 입력·출력을 캐시해 같은 입력에 다시 실행하지 않는다. 튜토리얼은 TextBlob 감성 분석을 한 번 돌린 뒤 `textblob_polarity`와 `textblob_subjectivity` 두 LF가 결과를 공유하게 하고, 두 번째 LF 실행이 캐시 덕에 더 빠르다고 설명한다.
- **SpacyPreprocessor**: 텍스트를 SpaCy 모델로 파싱해 `Doc` 객체(토큰·품사·개체 `ents`·명사구)를 데이터 포인트에 붙인다. 언어 모델, 끌 파이프라인 구성요소, `pre`, `memoize`, GPU 선호 등을 설정한다.
- **캐시 효과(직접 계산)**: 비싼 처리를 하는 LF 3개가 200개 문장에 모두 같은 파싱을 한다면, 캐시 없이는 600번, 캐시가 있으면 200번만 파싱한다(3배 절약). 공유 LF가 많을수록 효과가 크다.
- **주의(제안)**: 캐시 키는 입력 해시로 정해지므로, 같은 텍스트를 다른 설정으로 처리하는 전처리기는 캐시가 서로 섞이지 않게 키를 지정해야 한다(소스에 `memoize_key` 인자가 있음).

## 그림으로 보기
```mermaid
flowchart LR
  X["원본 데이터 포인트"] --> P["Preprocessor<br/>예: 감성 분석, 파싱"] --> Y["가공된 데이터 포인트"]
  Y --> L1["LF 1"]
  Y --> L2["LF 2"]
  Y --> L3["LF 3"]
```
```mermaid
flowchart TD
  A["LF 3개"] -->|"memoize 없음"| B["처리 600회"]
  A -->|"memoize 있음"| C["처리 200회"]
```

## 예시
- 사내 문의 로그의 제목과 본문을 합치는 전처리기를 하나 만들고, 키워드 LF와 정규식 LF가 모두 합쳐진 텍스트를 보게 한다.
- 교육 활용: "한 번 처리해 여러 번 쓴다"는 캐시 개념을 약한 감독 파이프라인으로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Preprocessor | LF들이 공유하는 데이터 변환 |
| LF | 라벨 또는 기권을 내는 함수 |
| Mapper | Preprocessor의 부모 개념인 일반 매핑 클래스 |

## 더 읽을거리
- [Snorkel preprocess/core.py](https://github.com/snorkel-team/snorkel/blob/master/snorkel/preprocess/core.py) — Preprocessor·@preprocessor 정의.
- [Snorkel 스팸 튜토리얼 소스](https://github.com/snorkel-team/snorkel-tutorials/blob/master/spam/01_spam_tutorial.py) — memoize 사용 예.
