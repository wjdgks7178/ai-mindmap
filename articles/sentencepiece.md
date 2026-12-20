# SentencePiece

> 띄어쓰기나 형태소 분석 같은 언어별 전처리 없이 원문 문장에서 바로 서브워드 어휘를 학습하는 토크나이저. 공백도 하나의 기호(▁)로 다뤄 원문을 그대로 복원할 수 있다.

## 쉽게 말하면
다른 토크나이저는 "먼저 단어 단위로 나눠 오세요"라고 요구하는 반면, SentencePiece는 통째로 된 글을 받아 알아서 조각낸다. 영어처럼 띄어쓰기가 있는 언어든 일본어·중국어·태국어처럼 없는 언어든 같은 방식으로 쓴다.

## 자세히
- **출처**: Kudo & Richardson(arXiv 1808.06226, 2018). 언어에 독립적인 서브워드 토크나이저·디토크나이저로 C++와 파이썬 구현이 오픈소스(Apache 2.0)다. 기존 서브워드 도구는 사전 토큰화된 단어 입력을 전제하지만 SentencePiece는 **원문 문장에서 직접** 서브워드 모델을 학습한다. 영일 신경망 번역 실험에서 직접 학습이 정확도 비교 가능 수준이었다고 한다.
- **공백 기호**(GitHub 문서): 공백을 메타 기호 `▁`(U+2581)로 바꿔 토큰의 일부로 보존하므로 디토크나이즈는 단순 문자열 결합이다. 즉 토큰화가 가역적이다.
- **알고리즘**: [BPE](#byte-pair-encoding)와 Unigram 언어모델을 지원한다.
- **사용**: `pip install sentencepiece`, `spm.SentencePieceTrainer.train(input=..., model_prefix=..., vocab_size=1000)` 후 `SentencePieceProcessor`로 모델 로딩. 어휘 크기는 학습 전에 정한다.
- **서브워드 정규화**: 인코딩 때 대안 분할을 무작위로 샘플링(Unigram 서브워드 정규화, BPE-dropout)해 데이터 증강 효과와 철자 변이·노이즈에 대한 견고성을 얻는다.
- **언어 도구 불필요**: Moses, MeCab 같은 언어별 도구 없이 쓸 수 있어 중국어·일본어·태국어에 특히 도움이 된다고 설명한다.
- 한국어에 대한 실험 결과는 이번 출처에서 확인하지 못했다(그러나 공백 비의존이라는 성질상 적용은 가능).

## 그림으로 보기
```mermaid
flowchart LR
    R["원문 (사전 토큰화 없음)"] --> T["SentencePiece 학습: 어휘 크기 지정"]
    T --> M["모델 파일 .model"]
    M --> E["인코딩: ▁오늘 ▁날씨 ▁좋 다"]
    E --> D["디코딩: 원문 복원"]
```
```mermaid
flowchart TD
    A["공백을 ▁ 기호로"] --> B["공백도 학습 대상"]
    B --> C["가역적 토큰화 (정보 손실 없음)"]
```

## 예시
```python
import sentencepiece as spm
spm.SentencePieceTrainer.train(input="corpus.txt", model_prefix="m", vocab_size=8000)
sp = spm.SentencePieceProcessor(model_file="m.model")
print(sp.encode("오늘 날씨가 좋다", out_type=str))
```
사내 문서 말뭉치로 도메인 용어가 잘 보존되는 토크나이저를 만들 때 쓴다. 출력은 말뭉치에 따라 달라진다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SentencePiece | 도구(라이브러리). BPE·Unigram을 구현 |
| [BPE](#byte-pair-encoding) | 병합 알고리즘 |
| [WordPiece](#wordpiece-likelihood-merge) | 확률 기반 병합 점수, BERT 계열이 사용 |
| [단어 vs 서브워드](#word-vs-subword-vocab) | 개념 비교 |

## 더 읽을거리
- [SentencePiece (arXiv 1808.06226)](https://arxiv.org/abs/1808.06226) — 논문 초록.
- [google/sentencepiece](https://github.com/google/sentencepiece) — 기능과 사용법.
