# MeCab-ko

> MeCab-ko는 일본어용 형태소 분석기 MeCab을 한국어에 맞게 고친 **빠른 형태소 분석기 엔진**이다. 한국어 분석 사전 mecab-ko-dic(은전한닢 프로젝트)과 함께 쓰며, KoNLPy의 `Mecab` 클래스나 `python-mecab-ko` 같은 파이썬 바인딩으로 호출한다.

## 쉽게 말하면
한국어 문장을 단어 조각으로 쪼개는 가장 가벼운 기계다. 일본어 문장을 쪼개던 기계 구조(엔진)를 가져다 한국어 사전을 끼워 넣은 것이다. 엔진이 빠르고 사전만 바꾸면 되어 검색·대량 처리에 많이 쓰인다.

## 자세히
(KoNLPy 공식 문서, 은전한닢 블로그의 사전 추가 글, PyPI `python-mecab-ko` 페이지 직접 읽음, 2026-12-11. **이 환경에서는 MeCab 바인딩 빌드가 실패해 직접 실행해 보지 못했다.** 속도 서술은 일반적 평가이며 이번에 측정하지 않았다.)
- **구성**: ① 분석 엔진 mecab-ko(MeCab 0.996 기반) ② 한국어 사전 mecab-ko-dic ③ 파이썬 래퍼. 사전 추가 글은 "mecab-ko-0.996-ko-0.9.1 이상"과 "mecab-ko-dic-1.6 형식"을 요구한다고 적는다.
- **파이썬 래퍼**: KoNLPy는 `Mecab` 클래스를 제공한다([KoNLPy](#konlpy)). 별도 패키지 `python-mecab-ko`(PyPI, 버전 1.3.7, 2024-07-14 확인)는 KoNLPy에서 영감을 받은 API로 `morphs()`·`nouns()`·`pos()`·`parse()`를 제공하고, Python 3.7 이상, 윈도우·리눅스·macOS의 사전 빌드 휠(CPython 3.7~3.12), 라이선스 BSD 3-Clause다. 휠이 없는 최신 파이썬에서는 소스 빌드가 필요해 실패할 수 있다(이 환경의 설치 실패 경험).
- **분석 방식**: MeCab은 사전과 연결 비용을 이용해 문장 전체에서 가장 비용이 낮은 형태소 열을 고르는 방식이다(일반 설명). 그래서 **사전 품질이 곧 결과 품질**이며, 사전에 없는 신조어·고유명사는 잘못 쪼개진다. 해결은 [사용자 사전](#user-dictionary-korean).
- **언제 쓰나**: 대량 텍스트의 빠른 전처리, 검색엔진 색인(예: Elasticsearch의 은전한닢 계열 분석기), 명사 추출. 반대로 설치(사전·빌드)가 번거롭고 환경별 이슈가 있어, 설치 편의가 중요하면 Kiwi 같은 pip 설치형 대안도 있다.
- **주의**: 분석기를 바꾸면 품사 태그 체계가 달라 후처리 규칙을 점검해야 한다([KoNLPy](#konlpy)의 비교 참조). 색인과 질의에는 **같은 분석기·사전**을 써야 한다([색인과 질의의 동일 분석기](#index-query-same-analyzer)).

## 그림으로 보기
```mermaid
flowchart LR
  T["한국어 문장"] --> E["mecab-ko 엔진"]
  D["mecab-ko-dic 사전"] --> E
  U["사용자 사전<br/>선택"] --> E
  E --> R["형태소·품사"]
```
```mermaid
flowchart TD
  M["MeCab 엔진<br/>일본어용"] --> K["한국어 사전 결합"]
  K --> MK["mecab-ko"]
  MK --> P1["KoNLPy Mecab"]
  MK --> P2["python-mecab-ko"]
```

## 예시
```python
from konlpy.tag import Mecab     # MeCab과 사전이 설치되어 있을 때
Mecab().pos("검색 엔진 색인을 만든다")
# 또는
import mecab; mecab.MeCab().morphs("검색 엔진 색인을 만든다")
```
- 사내 문서 검색: 색인과 질의 모두 mecab-ko로 명사만 뽑아 BM25에 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MeCab-ko | 엔진+한국어 사전의 분석기 |
| [KoNLPy](#konlpy) | 여러 분석기를 묶은 파이썬 래퍼 |
| Kiwi·Okt | 다른 분석기(설치·사전 방식이 다름) |
| mecab-ko-dic | 사전 데이터(품질의 핵심) |

## 더 읽을거리
- [KoNLPy 공식 문서](https://konlpy.org/en/latest/) — Mecab 클래스 포함 분석기 목록, 직접 읽음.
- [은전한닢 프로젝트: 새로운 사전 추가 방법](http://eunjeon.blogspot.com/2014/03/blog-post.html) — mecab-ko·dic 버전과 사전 형식, 직접 읽음.
- [python-mecab-ko (PyPI)](https://pypi.org/project/python-mecab-ko/) — 래퍼 API·플랫폼, 직접 읽음.
