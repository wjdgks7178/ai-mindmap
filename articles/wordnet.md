# WordNet

> 영어 단어를 뜻으로 묶고 서로 연결한 어휘 데이터베이스. 1985년 Princeton에서 시작됐고 ImageNet 범주의 뼈대가 됐다.

## 쉽게 말하면
단어가 서로 어떤 관계인지 적어 둔 거대한 족보 사전이다. "개는 갯과 동물이고, 갯과는 육식동물이고, 육식동물은 동물이다"처럼 위아래 관계가 이어진다.

## 자세히
- **기원**: 1985년 Princeton, 심리학자 George Armitage Miller 주도. 이후 Christiane Fellbaum이 이끌었다.
- **구조**: 동의어를 synset(동의어 집합)으로 묶고 짧은 정의와 용례를 단다. 명사·동사·형용사·부사를 포함.
- **규모**: 버전마다 다르다. 한 버전은 155,327 단어, 175,979 synset. 2025년판은 161,705 단어, 120,630 synset로 표기.
- **관계**: 명사·동사는 계층(dog → canine → carnivore → … → animal). 그 밖에 하위어(hyponym), 부분-전체(meronym), 동사 함의가 있고 형용사는 반의어 쌍으로 배열된다.
- **NLP 활용**: 단어 의미 중의성 해소, 정보 검색, 텍스트 분류, 요약, 기계번역, 단어 유사도 계산(Python NLTK 패키지 등).
- **ImageNet과의 관계**: [ImageNet](#imagenet)은 WordNet의 명사 계층에 맞춰 조직됐다.
- **현황**: 2026년 기준 원 프로젝트는 개발이 중단되고 온라인판은 접속이 안 되며, Open English WordNet 같은 커뮤니티 프로젝트가 데이터를 유지한다. 오늘의 [임베딩](#text-embedding)은 이런 사전 없이 데이터에서 의미 관계를 배운다(해석).

## 그림으로 보기
```mermaid
flowchart BT
    D["dog"] --> C["canine"] --> CA["carnivore"] --> A["animal"]
```

```mermaid
flowchart LR
    W["WordNet 명사 계층"] --> I["ImageNet 범주"]
```

## 예시
- NLTK에서 두 단어의 계층상 거리로 유사도를 재는 실습.
- 교육: 사전 기반 의미(WordNet)와 임베딩 기반 의미를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WordNet | 사람이 정리한 의미 관계망 |
| [임베딩](#text-embedding) | 데이터에서 배운 벡터 의미 |
| 온톨로지·지식 그래프 | 개념 간 관계를 형식화한 더 넓은 범주 |

## 더 읽을거리
- [WordNet (Wikipedia)](https://en.wikipedia.org/wiki/WordNet) — 구조·규모·활용·현황.
