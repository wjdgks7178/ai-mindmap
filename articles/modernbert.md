# ModernBERT

> ModernBERT는 Answer.AI와 LightOn이 2024년 12월 19일 공개한 **인코더 전용(양방향) 언어 모델**로, BERT를 대체하도록 RoPE·Flash Attention·교차 지역/전역 어텐션을 도입해 최대 8,192토큰을 처리한다.

## 쉽게 말하면
요즘 화제의 ChatGPT류는 글을 "써 내려가는" 모델(디코더)이고, BERT류는 글 전체를 **읽고 이해해 표시를 다는** 모델(인코더)이다. 문서 검색이나 분류 같은 일엔 후자가 작고 빠르고 싸다. ModernBERT는 2018년식 BERT를 최신 기술로 개조해 같은 역할을 훨씬 빠르게, 훨씬 긴 문서까지 해내게 한 새 버전이다.

## 자세히
Hugging Face 블로그와 논문(arXiv 2412.13663) 요약으로 확인한 내용이다.
- **크기**: base 1.49억(149M), large 3.95억(395M) 파라미터.
- **길이**: 8,192토큰(기존 인코더는 보통 512). 먼저 1024로 학습한 뒤 글로벌 층의 RoPE θ를 올려 8192로 확장했다([RoPE base](#rope-base-theta)).
- **구조**: 위치 인코딩을 RoPE로 교체, 활성화 함수를 GELU에서 GeGLU로, 세 층마다 한 번 전역 어텐션(RoPE θ 160,000)·나머지는 128토큰 [슬라이딩 윈도우](#sliding-window-attention)(θ 10,000). Flash Attention으로 패딩 없이 처리.
- **데이터**: 약 2조 토큰(웹, 코드, 과학 논문). 코드를 많이 본 덕에 코드 검색에 강하다.
- **주장 성능**: DeBERTaV3보다 2배 빠르고(혼합 길이 입력에선 최대 4배) 긴 문맥 추론은 NomicBERT·GTE-en-MLM보다 약 3배 빠름. base 크기로는 처음으로 GLUE에서 DeBERTaV3를 넘으면서 메모리는 1/5 이하. 단 자연어 이해 과제에서는 DeBERTaV3에 약간 뒤진다.
- **쓰임**: 그대로는 [마스크 언어 모델](#masked-language-model)이라 빈칸만 채운다. 검색([RAG](#rag) 포함)·분류·개체 추출·코드 검색 등은 **미세조정이 필요**하다. `transformers` 4.48.0 이상 필요.
- 영어·코드 중심이라 한국어 용도에는 별도 검증이 필요하다(이 글에서 다국어 성능은 확인하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  T["입력 텍스트 최대 8192토큰"] --> E["ModernBERT 인코더<br/>양방향 어텐션"]
  E --> V["문맥 반영 벡터"]
  V --> C["분류"]
  V --> R["검색 임베딩"]
  V --> X["개체 추출"]
```
```mermaid
flowchart TD
  L1["층 1·2: 지역 어텐션<br/>128토큰 창, θ=10,000"] --> L3["층 3: 전역 어텐션<br/>θ=160,000"]
  L3 --> L4["층 4·5: 지역"]
  L4 --> L6["층 6: 전역"]
```

## 예시
- 사내 문서 10만 건의 분류기나 RAG 검색 임베딩 모델을 만들 때, 큰 LLM 대신 ModernBERT 기반 소형 모델을 미세조정하면 비용·지연이 크게 줄어든다.
- 설치: `pip install "transformers>=4.48.0"` 후 `AutoModelForMaskedLM.from_pretrained("answerdotai/ModernBERT-base")`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ModernBERT | 인코더 전용, 이해·검색용, 8K |
| [BERT](#bert) | 원조 인코더, 512토큰, 구형 구조 |
| [디코더 전용 LLM](#decoder-only-llm) | 다음 토큰 생성이 목적 |
| [텍스트 임베딩](#text-embedding) | ModernBERT는 임베딩 모델을 만드는 뼈대로도 쓰임 |

## 더 읽을거리
- [Finally, a Replacement for BERT (Hugging Face)](https://huggingface.co/blog/modernbert) — 공식 소개와 수치.
- [ModernBERT 논문 arXiv 2412.13663](https://arxiv.org/pdf/2412.13663) — 구조·학습 상세.
