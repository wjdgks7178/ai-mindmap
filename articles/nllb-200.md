# NLLB-200 (No Language Left Behind)

> Meta AI가 2022년 공개한 **200개 이상 언어를 직접 번역(영어를 거치지 않고)** 하는 다국어 기계번역 모델. 자원이 적은 언어까지 포함해 번역 품질을 끌어올리는 것이 목표이며, 전문가 혼합(MoE) 구조와 새로 만든 데이터·평가 세트(FLORES-200)를 함께 공개했다.

## 쉽게 말하면
기존 번역기는 영어·중국어·스페인어처럼 데이터가 많은 언어 위주였다. NLLB는 "말하는 사람이 적어 인터넷 글이 거의 없는 언어도 번역 대상에 넣자"는 프로젝트이고, 번역 모델과 평가용 문장, 오염 방지용 유해성 검사까지 같이 만들었다.

## 자세히
(출처: arXiv 2207.04672 초록, facebookresearch/fairseq nllb 브랜치 README 열람 2026-12-31. 수치는 개발팀 보고다.)
- **목표**: 소수의 고자원 언어를 넘어 200개 언어로 기계번역을 확장하되, 대부분이 저자원 언어이며 번역을 안전하고 품질 좋게 유지하는 것. 원주민 화자 인터뷰로 시작해 저자원 언어용 데이터 마이닝 기법으로 새 데이터셋을 만들었다.
- **모델**: **희소 게이트 전문가 혼합(Sparsely Gated Mixture of Experts)** 기반의 조건부 연산 모델. 수천 개 학습 과제에서 생기는 과적합을 줄이도록 구조와 학습을 바꿨다.
- **규모(README)**: NLLB-200 MoE 545억 파라미터, 밀집 모델 33억·13억, 증류 밀집 모델 13억·6억. 모델은 CC-BY-NC 4.0(비상업), 코드는 MIT 라이선스.
- **평가**: 사람이 번역한 **FLORES-200** 벤치마크로 4만 개가 넘는 번역 방향을 평가했고, 사람 평가와 모든 FLORES-200 언어를 다루는 유해성 벤치마크도 만들었다. 이전 최고 대비 **BLEU 44% 향상**을 보고한다(저자 보고, 산출 기준은 이번에 확인하지 못했다).
- **사용**: 허깅페이스 `transformers`에서 `AutoTokenizer`에 `src_lang="ron_Latn"` 같은 FLORES-200 언어 코드를 주고, 생성 시 `forced_bos_token_id`로 목표 언어(`deu_Latn` 등)를 지정한다. 예시로 `facebook/nllb-200-distilled-600M` 이름이 소개된다. 허깅페이스 지원은 밀집 모델에 한정된다고 README에 있다.
- **쓰임**: 저자원 언어 번역의 기준선, 병렬 데이터 마이닝, 교육용 번역 도구. 비상업 라이선스 때문에 상업 사용에는 별도 확인이 필요하다.
- **주의**: 200개 언어 전부가 같은 품질이 아니다. 언어마다 점수 편차가 크며, 평가 세트가 번역가에 따라 편향될 수 있다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    I["원주민 화자 인터뷰"] --> D["저자원 언어 데이터 마이닝"] --> M["전문가 혼합 번역 모델"] --> E["FLORES-200 평가 · 유해성 검사"] --> R["200개 언어 직접 번역"]
```

```mermaid
flowchart TD
    P["영어 경유 번역"] --> X["오류 누적 · 영어 중심"]
    N["NLLB 직접 번역 200×200 방향"] --> Y["영어를 거치지 않음"]
```

## 예시
```python
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
tok = AutoTokenizer.from_pretrained("facebook/nllb-200-distilled-600M", src_lang="kor_Hang")
model = AutoModelForSeq2SeqLM.from_pretrained("facebook/nllb-200-distilled-600M")
out = model.generate(**tok("안녕하세요", return_tensors="pt"),
                     forced_bos_token_id=tok.convert_tokens_to_ids("eng_Latn"))
print(tok.batch_decode(out, skip_special_tokens=True))
```
- 교육: 같은 문장을 고자원·저자원 언어 쌍으로 번역해 품질 차이를 느껴 보고, 왜 저자원 언어가 불리한지 데이터 양 관점에서 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NLLB-200 | 200개 언어 직접 번역 모델 |
| [FLORES 벤치마크](#flores-benchmark) | 이 모델을 평가하는 사람 번역 세트 |
| [LASER 임베딩](#laser-embeddings) | NLLB 데이터 마이닝 등에 쓰이는 다국어 문장 임베딩 계열 |
| 구글 번역 | 상용 번역 서비스(내부 구조 비공개) |
| [다국어 사전학습](#multilingual-pretraining) | 여러 언어를 함께 학습하는 상위 방법 |

## 더 읽을거리
- [No Language Left Behind: Scaling Human-Centered Machine Translation (arXiv 2207.04672)](https://arxiv.org/abs/2207.04672) — 개요·평가.
- [facebookresearch/fairseq (nllb 브랜치)](https://github.com/facebookresearch/fairseq/tree/nllb) — 모델 크기·라이선스·사용법.
