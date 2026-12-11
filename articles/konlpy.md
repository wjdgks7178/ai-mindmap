# KoNLPy

> KoNLPy("코엔엘파이")는 **여러 한국어 형태소 분석기를 하나의 파이썬 인터페이스로 묶은 오픈소스 패키지**다. `Okt`, `Kkma`, `Komoran`, `Hannanum`, `Mecab` 클래스에서 같은 방식(`pos`, `nouns` 등)으로 분석 결과를 얻는다. 라이선스는 GPL v3 이상이다.

## 쉽게 말하면
한국어 문장을 단어 조각(형태소)으로 쪼개고 품사 이름표를 붙이는 기계가 여러 종류 있는데, 각각 사용법이 달랐다. KoNLPy는 이를 한 가지 리모컨으로 조작하게 만든 것이다. 리모컨은 같아도 기계마다 쪼개는 방식과 속도, 이름표 체계가 다르다.

## 자세히
(KoNLPy 공식 문서 직접 읽음. 분석기 결과는 이 환경에서 konlpy 0.6.0과 Java로 직접 실행해 확인, 2026-12-11. 속도는 이 환경의 1회 측정이며 환경에 따라 다르다.)
- **구성**: 문서가 나열하는 분석기 클래스는 Hannanum, Kkma, Komoran, Mecab, Okt. 문서 예시처럼 `kkma.sentences(text)`(문장 분리), `kkma.nouns(text)`(명사 추출), `kkma.pos(text)`(품사 태깅)을 쓴다. 설치 안내는 Ubuntu·CentOS·Mac OS·Windows·Docker별로 제공된다. 인용 요청 논문은 Park & Cho(2014).
- **Java 의존**: 일부 분석기(Okt·Kkma·Komoran 등)는 Java 기반이라 JDK와 JPype가 필요하다(직접 설치해 확인). `Mecab`은 별도 MeCab 설치가 필요하다.
- **직접 실행 결과**: 문장 `"아버지가방에들어가신다"`(띄어쓰기 없음)를 `pos`로 분석.
  | 분석기 | 결과 | 로딩/실행(이 환경 1회) |
  |---|---|---|
  | Okt | 아버지/Noun, 가방/Noun, 에/Josa, 들어가신다/Verb | 0.34s / 1.34s |
  | Komoran | 아버지/NNG, 가방/NNP, 에/JKB, 들어가/VV, 시/EP, ㄴ다/EC | 1.73s / 0.008s |
  | Kkma | 아버지/NNG, 가방/NNG, 에/JKM, 들어가/VV, 시/EPH, ㄴ다/EFN | 0.00s / 2.6s |
  같은 문장도 **쪼개는 단위**(Okt는 동사를 어간·어미로 안 쪼갬)와 **품사 표기 체계**(Okt `Josa` vs Komoran `JKB` vs Kkma `JKM`)가 다르다. 참고로 별도 패키지 Kiwi(`kiwipiepy`)는 같은 문장을 아버지/가/방/에/들어가/시/ᆫ다로 분석해 "아버지가 방에"로 읽었다. 띄어쓰기가 없는 문장은 분석기마다 해석이 갈린다.
- **선택 기준(일반)**: 속도가 중요하면 Mecab 계열([MeCab-ko](#mecab-ko))이나 Komoran, 사용자 사전 편의성은 분석기별로 다르며([사용자 사전](#user-dictionary-korean)), 품사 체계가 달라 **분석기를 바꾸면 후처리 규칙도 바꿔야** 한다.
- **GPL 주의**: KoNLPy는 GPL v3 이상이므로 상용 서비스에 포함·배포할 때 라이선스 조건을 법무와 확인한다(일반 주의).
- **LLM 시대의 위치**: 임베딩·LLM은 형태소 분석 없이도 한국어를 다루지만, **키워드 검색(BM25) 색인, 감성 사전, 규칙 기반 추출**에서는 형태소 분석이 여전히 유용하다([색인-질의 동일 분석기](#index-query-same-analyzer)).

## 그림으로 보기
```mermaid
flowchart LR
  T["한국어 문장"] --> K["KoNLPy 공통 인터페이스"]
  K --> O["Okt"]
  K --> M["Mecab"]
  K --> C["Komoran"]
  K --> KK["Kkma"]
  O --> R["형태소·품사"]
  M --> R
  C --> R
  KK --> R
```
```mermaid
flowchart TD
  X["선택 기준"] --> S["속도"]
  X --> D["사용자 사전"]
  X --> L["라이선스"]
  X --> P["품사 체계 호환"]
```

## 예시
```python
from konlpy.tag import Okt
okt = Okt()
okt.pos("아버지가방에들어가신다")   # [('아버지','Noun'), ('가방','Noun'), ...]
okt.nouns("검색 엔진 색인을 만든다")
```
- 사내 문서 검색: 색인 시 명사만 추출해 BM25에 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| KoNLPy | 여러 분석기를 묶은 파이썬 래퍼 |
| [MeCab-ko](#mecab-ko) | 개별 분석기 엔진 |
| Kiwi | KoNLPy와 별개의 독립 분석기 패키지 |
| 서브워드 토크나이저 | 통계적 조각 나누기(형태소와 다름) |

## 더 읽을거리
- [KoNLPy 공식 문서](https://konlpy.org/en/latest/) — 분석기 목록·API·라이선스, 직접 읽음.
