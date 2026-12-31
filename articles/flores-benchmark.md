# FLORES 벤치마크

> 약 200개 언어로 사람이 번역해 둔 같은 문장 모음으로, 어떤 언어 쌍이든 기계번역 품질을 **같은 문장으로 비교**할 수 있게 한 Meta의 평가 세트. FLORES-101(2021-06-04)에서 FLORES-200(2022-06-30)으로 확장돼 NLLB-200 평가의 기준이 됐다.

## 쉽게 말하면
같은 시험 문제를 200개 언어로 모두 번역해 놓은 모의고사다. 어느 번역기든 같은 문제를 풀게 하면 언어마다 점수를 비교할 수 있다. 문제 자체는 하나인데 언어만 바뀌므로 "이 언어가 더 어려운가"를 공정하게 볼 수 있다.

## 자세히
(출처: facebookresearch/flores 저장소와 flores200 README 열람 2026-12-31.)
- **버전**: FLORES-101은 2021년 6월 4일, FLORES-200은 2022년 6월 30일에 NLLB-Seed, NLLB-MD, Toxicity-200과 함께 공개됐다. FLORES-200은 FLORES-101의 언어 범위를 두 배로 늘렸다. 저장소는 2023년 11월에 보관(archive)됐고 이후 버전은 Open Language Data Initiative가 이어 간다.
- **구성**: 웹 기사 842편에서 뽑은 **3,001개 문장**(평균 약 21단어)을 dev, devtest, 비공개 test로 나눈다(각 분할의 문장 수는 이번에 확인하지 못했다). 모든 언어가 같은 문장의 번역이라 "다방향 병렬"이다.
- **번역 과정**: 일부 언어는 영어가 아닌 스페인어·프랑스어·러시아어·현대 표준 아랍어에서 번역됐다. 검증이 더 복잡해 작업 흐름을 바꿔야 했다. 4개 언어는 문자 체계 두 가지를 모두 제공한다.
- **평가 지표**: 기본 지표는 sacrebleu로 계산한 **chrF++**(단어 순서 2), 그리고 SentencePiece로 토큰화한 뒤 계산하는 **spBLEU**를 함께 보고한다([SacreBLEU](#sacrebleu)). FLORES-200용 SentencePiece 모델과 사전이 내려받기로 제공된다.
- **라이선스**: CC-BY-SA 4.0.
- **쓰임**: NLLB-200이 4만 개가 넘는 번역 방향을 평가하는 데 썼다([NLLB-200](#nllb-200)). 저자원 언어 번역 연구의 사실상 표준 비교 세트다.
- **한계(일반 지식)**: 문장 수가 작아 일반 도메인 전체를 대표하지 못하고, 뉴스·여행 등 특정 출처 중심이며, 문서 맥락이 없다. 번역가 품질에 따라 언어별 정답 품질이 달라질 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    S["842편 기사에서 3001문장"] --> T["200개 언어로 사람이 번역"] --> E["dev · devtest · test"] --> M["번역 시스템 평가<br/>chrF++ · spBLEU"]
```

```mermaid
flowchart TD
    A["같은 문장 × 200개 언어"] --> B["언어 쌍별 점수 비교"]
    B --> C["저자원 언어의 약점 발견"]
```

## 예시
```bash
pip install sacrebleu
sacrebleu ref.kor_Hang -i hyp.kor_Hang -m chrf --chrf-word-order 2
```
- 교육: 같은 영어 문장을 번역 모델로 여러 언어에 번역하고 점수를 비교해 "점수가 낮은 언어는 왜 낮은가"(학습 데이터 양, 문자 체계, 형태 복잡도)를 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FLORES | 사람 번역 평가용 문장 모음 |
| [NLLB-200](#nllb-200) | FLORES로 평가하는 번역 모델 |
| WMT 평가 세트 | 대회용 평가 세트, 언어 수가 적음 |
| [SacreBLEU](#sacrebleu) | FLORES 점수를 재현 가능하게 계산하는 도구 |
| Tatoeba | 짧은 문장 병렬 데이터, 다른 목적 |

## 더 읽을거리
- [facebookresearch/flores (GitHub)](https://github.com/facebookresearch/flores) — 버전·라이선스·상태.
- [FLORES-200 README](https://github.com/facebookresearch/flores/blob/main/flores200/README.md) — 구성·지표·토크나이저.
