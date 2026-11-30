# FineWeb2 언어별 설정 파일

> FineWeb2 저장소는 언어마다 `configs/{언어}_{문자}.yml` 설정 파일(예: 한국어 `kor_Hang.yml`)을 두고 **품질 필터 한도를 언어별로 따로** 정한다. 영어 한도를 그대로 쓰지 않고 언어 분포에 맞춰 다시 잡는 설계의 실제 사례다.

## 쉽게 말하면
학교마다 급식 기준표를 따로 두는 것과 같다. 같은 "줄 반복 한도"라도 한국어 파일과 영어 파일의 숫자가 다르고, 한국어 파일에는 한국어의 흔한 조사·어미(불용어) 목록이 들어 있다.

## 자세히
저장소의 `configs/kor_Hang.yml` 원문을 직접 읽었다(huggingface/fineweb-2). 파일 이름 규칙의 다른 언어 파일(`eng_Latn.yml` 등)은 이번에 열지 못했다(해당 경로 404).
- **한국어 설정 항목과 값**
  | 키 | 값 | 의미(제안적 해석) |
  |---|---|---|
  | `dup_line_frac` | 0.374 | 중복 줄 비율 상한 |
  | `dup_n_grams` | 5-그램 0.201, 6: 0.184, 7: 0.168, 8: 0.154, 9: 0.14, 10: 0.127 | 반복되는 n-그램이 차지하는 비율 상한(n이 커질수록 낮음) |
  | `top_n_grams` | 2-그램 0.282, 3: 0.228, 4: 0.185 | 가장 많이 나온 n-그램의 비율 상한 |
  | `language_score` | 0.842 | 언어 식별 점수 하한 |
  | `line_punct_thr` | 0.062 | 줄 끝 구두점 비율 하한 |
  | `max_avg_word_length` / `min_avg_word_length` | 6 / 1 | 평균 단어 길이 범위 |
  | `max_non_alpha_words_ratio` | 0.791 | 알파벳이 아닌 단어 비율 상한 |
  | `new_line_ratio` | 0.196 | 줄바꿈 비율 상한(단어 대비) |
  | `stopwords` | 의, 다, 이, 는, 에, 을, 한, 년, 하, 은, 를, 했, 고, 에서, 가, 있, 으로, 인, 월, 로, 되 | 한국어 불용어(조사·어미·흔한 어간) 목록 |
- **읽는 법(제안)**
  1. 키 이름은 영어 Gopher·FineWeb 필터에서 온 지표들이고, 값만 언어별로 다르다. 지표 정의는 [반복 제거 임계값](#repetition-thresholds)을 참고한다.
  2. `line_punct_thr: 0.062`는 줄 끝에 구두점이 있는 줄의 비율 하한으로 읽히며, 영어보다 낮게 잡혔다. 한국어 구어체 종결이 많다는 점과 맞물린다([구어체 종결 표현 처리](#korean-colloquial-terminal-forms)).
  3. `stopwords`에는 조사·어미와 흔한 어간이 섞여 있어 영어 불용어 개념과 다르다. 이 목록이 어절 기준인지 형태소 기준인지는 이 파일만으로 알 수 없다([어절 vs 형태소 길이 기준](#eojeol-vs-morpheme-length)).
- **주의**: 위 값들이 한국어 전문가의 검수 결과라는 근거는 이 파일에 없다. 값의 도출 절차는 FineWeb2 논문(arXiv 2506.20920)을 확인한다. 저장소 설정은 시간이 지나며 바뀔 수 있다.
- **응용(제안)**: 자기 코퍼스에 적용할 때 이 값을 출발점으로 삼고, 제거된 문서 표본을 점검해([필터 오탐 표본 점검](#filter-false-positive-audit)) 도메인에 맞게 조정한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["configs/kor_Hang.yml"] --> D["반복 지표 한도: dup_line_frac, dup_n_grams, top_n_grams"]
  C --> L["언어 지표: language_score, stopwords"]
  C --> P["형태 지표: line_punct_thr, 단어 길이, new_line_ratio"]
```
```mermaid
flowchart LR
  E["영어 한도 그대로"] --> X["한국어 오탐 위험"]
  K["언어별 설정 파일"] --> Y["언어 분포에 맞는 한도"]
```

## 예시
```yaml
# kor_Hang.yml 일부 (저장소 원문 발췌)
dup_line_frac: 0.374
language_score: 0.842
line_punct_thr: 0.062
top_n_grams:
- [2, 0.282]
- [3, 0.228]
- [4, 0.185]
```
- 교육 활용: 한국어 파일의 한도 값을 보고 "이 값이 영어보다 높은가 낮은가"를 예측해 본 뒤, 영어 파일(가능하면 최신 경로)과 비교해 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전역 설정 | 모든 언어에 같은 한도 |
| 언어별 설정 파일 | 언어·문자별 한도와 불용어 |
| [한국어 텍스트 필터 설계](#korean-text-filter-design) | 이 설정을 포함한 설계 개요 |
| [출처 도메인별 한국어 한도](#domain-specific-korean-thresholds) | 언어 안에서 출처별 한도를 더 나누는 확장 |

## 더 읽을거리
- [FineWeb2 저장소의 kor_Hang.yml](https://github.com/huggingface/fineweb-2/blob/main/configs/kor_Hang.yml) — 한국어 설정 원문(직접 읽음).
- [FineWeb2 논문 (arXiv 2506.20920)](https://arxiv.org/abs/2506.20920) — 언어별 필터 조정 절차(이 노드에서 본문은 열지 않음).
