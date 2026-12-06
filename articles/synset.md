# synset

> WordNet에서 **같은 뜻을 가진 단어들의 묶음**(동의어 집합). 단어 자체가 아니라 "뜻"이 기본 단위이며, 각 synset에 짧은 정의와 예문이 붙는다.

## 쉽게 말하면
"자동차"와 "차", "car"와 "automobile"처럼 같은 물건을 가리키는 말들을 한 상자에 담고, 상자에 "바퀴 달린 탈것"이라는 설명서를 붙인 것이다. 단어가 아니라 상자(뜻)를 기준으로 관계를 맺는다.

## 자세히
(위키피디아 WordNet, Open English WordNet GitHub 기준)
- **정의**: WordNet은 단어를 synset으로 묶고 각 synset에 짧은 정의와 용례를 붙이며 상위어·하위어·부분어 등의 관계로 연결한다.
- **다의어**: 한 단어가 여러 뜻을 가지면 여러 synset에 속한다(예: bank가 은행과 둑의 두 synset에). 이 구조가 단어 의미 중의성 해소(WSD)의 기반이 된다(해석).
- **구조**: 명사와 동사는 계층 구조, 형용사는 반의어 쌍 중심. 품사별로 synset이 따로 있다. 전치사 같은 기능어는 제외.
- **규모**: 위키피디아 정보상자 기준 161,705단어·120,630 synset, 본문 DB 절 기준 155,327단어·175,979 synset으로 출처 내 수치가 다르다. Princeton WordNet 3.1은 117,791 synset(Open English WordNet 저장소 서술).
- **Open English WordNet 2025판**: 2025-12-31 공개. 2025+ 자원 120,564 synset, 핵심 2025 자원 107,519 synset. 라이선스 CC-BY 4.0. Princeton WordNet의 포크이며 수동 검증된 변경만 받는다.
- **한계**: 추상 개념보다 구체적 개념이 잘 정리됨, 뜻 구분이 지나치게 세분되기도 함, 비하·공격적 단어 포함.
- **현재 AI에서**: 임베딩 시대에도 평가·어휘 자원·지식 그래프에 쓰인다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    W1["car"] --> S["synset: 바퀴 달린 탈것<br/>정의·예문"]
    W2["automobile"] --> S
    W3["motorcar"] --> S
```

```mermaid
flowchart TD
    B["단어 bank"] --> S1["synset: 금융 기관"]
    B --> S2["synset: 강둑"]
```

## 예시
```python
from nltk.corpus import wordnet as wn
wn.synsets("bank")   # bank의 여러 뜻(synset) 목록
```
- 교육 포인트: 같은 단어가 다른 맥락에서 다른 뜻이라는 것을 보여 주고 임베딩 시각화와 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| synset | 같은 뜻의 단어 묶음 |
| 사전 표제어 | 한 단어 아래 여러 뜻 |
| 동의어 사전 | 단어 단위로 유사어를 나열 |
| [WordNet](#wordnet) | synset으로 이루어진 어휘 DB |

## 더 읽을거리
- [WordNet (Wikipedia)](https://en.wikipedia.org/wiki/WordNet) — synset, 관계, 규모, 한계.
- [Open English WordNet (GitHub)](https://github.com/globalwordnet/english-wordnet) — 2025판과 라이선스.
