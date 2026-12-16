# 바이트 쌍 인코딩(BPE)

> 텍스트를 **가장 자주 붙어 나오는 글자(또는 바이트) 쌍을 반복해서 합치며** 어휘(토큰 목록)를 만드는 방법. 자주 나오는 단어는 한 토큰, 드문 단어는 여러 조각으로 쪼개져 "모르는 단어"가 없어진다.

## 쉽게 말하면
문자 메시지에서 자주 쓰는 말을 약어로 줄이는 것과 같다. "ㅎㅇ"처럼 자주 쓰는 조합은 하나의 기호로 묶고, 처음 보는 단어는 글자 조각으로 풀어서 쓴다. 이렇게 하면 사전이 작아도 어떤 단어든 표현할 수 있다.

## 자세히
- **출처**: Sennrich, Haddow, Birch *Neural Machine Translation of Rare Words with Subword Units*(arXiv 1508.07909, ACL 2016, 초록 확인). 고정 어휘를 쓰는 번역 모델의 희귀·미등록 단어 문제를 풀려고 단어를 **하위 단어 단위**로 쪼갰다. 압축 알고리즘(Gage 1994)을 바탕으로 한 BPE를 글자 n-그램 모델과 비교했고, WMT 15에서 역사전 방식보다 영독 +1.1 BLEU, 영러 +1.3 BLEU 향상을 보고했다.
- **알고리즘(일반 설명)**: ① 말뭉치를 글자(또는 UTF-8 바이트) 단위로 쪼갬 ② 가장 자주 붙어 나오는 쌍을 찾아 새 기호로 **병합** ③ 원하는 어휘 크기까지 반복. 병합 순서가 "병합 규칙"이 되고, 새 글을 토큰화할 때 같은 순서로 적용.
- **직접 구현 실험(내 파이썬)**: 단어 빈도 `low 5, lower 2, newest 6, widest 3`에 8번 병합. 순서: `(e,s)` 9회 → `(es,t)` 9 → `(est,</w>)` 9 → `(l,o)` 7 → `(lo,w)` 7 → `(n,e)` 6 → `(ne,w)` 6 → `(new, est</w>)` 6. 결과 어휘 단위: `low</w>`, `low e r </w>`, `newest</w>`, `w i d est</w>`. `est`가 먼저 합쳐진 것은 newest와 widest에 공통으로 나오기 때문.
- **실제 토크나이저(tiktoken o200k_base 직접 실행)**: `newest` → [`new`, `est`], `unbelievably` → [`un`, `bel`, `ievably`], 드문 문자열 `Zyxwvut` → [`Z`, `yx`, `wv`, `ut`]. 흔한 조각은 크게, 드문 문자열은 잘게 쪼개진다. 바이트 단위 BPE는 어떤 문자열도 표현할 수 있다([한글 음절 분할](#hangul-syllable-splitting)).
- **한계**: 말뭉치에 따라 어휘가 달라져 언어별 효율 차이가 생기고, 숫자·코드·드문 언어는 토큰이 많이 든다.

## 그림으로 보기
```mermaid
flowchart LR
  C["글자·바이트로 시작"] --> P["가장 잦은 쌍 찾기"]
  P --> M["병합해 새 토큰"]
  M --> R{"어휘 크기 도달?"}
  R -->|아니오| P
  R -->|예| V["어휘·병합 규칙 완성"]
```
```mermaid
flowchart TD
  N["newest"] --> N1["n e w e s t"] --> N2["new + est"]
```

## 예시
```python
import tiktoken
e=tiktoken.get_encoding("o200k_base")
[e.decode([t]) for t in e.encode("newest")]   # ['new','est']
```
- 교육 활용: 작은 말뭉치로 병합을 손으로 5번 해 보는 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BPE | 빈도 높은 쌍을 병합해 어휘 구축 |
| 단어 단위 토큰화 | 미등록 단어 문제 |
| 글자 단위 토큰화 | 어휘 작지만 시퀀스가 길어짐 |
| WordPiece·Unigram | 다른 하위 단어 방식(병합 기준이 다름) |

## 더 읽을거리
- [Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909) — BPE 제안.
- [tiktoken](https://github.com/openai/tiktoken) — 실제 토크나이저 확인 도구.
