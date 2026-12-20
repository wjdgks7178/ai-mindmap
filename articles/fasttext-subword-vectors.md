# fastText와 서브워드 벡터

> 단어를 글자 n-gram 조각들의 합으로 표현해, 학습 때 못 본 단어나 오타에도 벡터를 만들어 주는 단어 임베딩 방식(Facebook, 2016).

## 쉽게 말하면
Word2Vec은 단어를 통째로 외우는 학생이고, fastText는 단어를 어근·조각으로 분해해 이해하는 학생이다. 처음 보는 "enviroment"도 "envi", "viro", "ment" 같은 조각을 이미 알고 있어서 "environment"와 비슷하다고 짐작한다.

## 자세히
- **출처**(Bojanowski 외, arXiv 1607.04606): skipgram을 확장해 각 단어를 **글자 n-gram의 가방**으로 보고, n-gram마다 벡터를 두며 단어 벡터는 그 합이다. 형태가 풍부하고 희귀 단어가 많은 언어에서 단어별 독립 벡터의 한계를 줄인다. 학습에 없던 단어의 벡터도 계산할 수 있고, 9개 언어에서 단어 유사도·유추로 평가해 당시 형태소 기반 표현보다 우수하다고 보고한다.
- **설정**(공식 튜토리얼): `minn` 기본 3, `maxn` 기본 6, 즉 3~6글자 부분 문자열. 예 `-minn 2 -maxn 5 -dim 300`. 서브워드를 쓰면 skipgram이 cbow보다 낫다는 설명이 있다.
- **명령**: `./fasttext skipgram -input data/fil9 -output result/fil9`, 파이썬 `fasttext.train_unsupervised('data/fil9')`.
- **OOV 시연**: 학습 데이터에 없는 오타 "enviroment"도 벡터가 나오고 최근접이 "enviromental"(0.908), "environ"(0.871). 서브워드를 끄면(`maxn=0`) 오타 "accomodation"의 이웃이 대부분 무관한 단어가 된다고 튜토리얼이 보여 준다.
- 한국어처럼 조사·어미 변화가 많은 언어에서 유리하다는 기대가 있으나 이번에 연 출처에서 한국어 결과는 확인하지 못했다(주장 아님, 가능성).

## 그림으로 보기
```mermaid
flowchart LR
    W["where"] --> G["<wh, whe, her, ere, re> 등 n-gram"]
    G --> S["n-gram 벡터 합"] --> V["단어 벡터"]
```
```mermaid
flowchart TD
    O["학습에 없던 단어"] --> G2["글자 n-gram 분해"]
    G2 --> K["이미 학습된 n-gram 벡터 합"]
    K --> R["벡터 생성 가능"]
```

## 예시
```python
import fasttext
model = fasttext.train_unsupervised('corpus.txt', model='skipgram', minn=3, maxn=6)
print(model.get_nearest_neighbors('enviroment'))
```
고객 문의처럼 오타가 많은 텍스트의 유사어 검색에서 Word2Vec보다 덜 깨진다. 모델 파일은 서브워드 때문에 더 커진다(일반적으로 알려진 단점).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Word2Vec | 단어당 벡터, OOV 불가 |
| fastText | n-gram 합, OOV 가능 |
| [BPE 서브워드](#word-vs-subword-vocab) | 어휘를 쪼개는 토큰화 방식 (벡터 합이 아님) |
| [문맥 임베딩](#contextual-vs-static-embedding) | 문맥마다 벡터가 달라짐 |

## 더 읽을거리
- [Enriching Word Vectors with Subword Information](https://arxiv.org/abs/1607.04606) — 논문 초록.
- [fastText 비지도 학습 튜토리얼](https://fasttext.cc/docs/en/unsupervised-tutorial.html) — 명령어와 OOV 예.
