# Open English WordNet

> Princeton WordNet을 포크해 커뮤니티가 계속 유지·개선하는 영어 어휘 네트워크. 라이선스는 CC-BY 4.0이며 수동으로 검증된 변경만 받는다.

## 쉽게 말하면
원조 사전 편찬실이 문을 닫은 뒤, 애독자들이 사본을 이어받아 오타를 고치고 새 단어를 더하며 계속 개정판을 내는 것과 같다. 누구나 제안할 수 있지만 검토를 통과해야 반영된다.

## 자세히
(Open English WordNet GitHub 저장소, 위키피디아 WordNet 기준)
- **무엇인가**: 영어용 어휘 네트워크로, 단어를 synset으로 묶고 상위·반의·부분 관계 등으로 잇는다. 자연어 처리용으로 설계되었다([synset](#synset), [상위어 계층](#hypernym-hierarchy)).
- **Princeton WordNet과의 관계**: 저장소는 이를 Princeton WordNet의 **포크**라고 밝힌다. 품질이 Princeton과 다를 수 있고 기여가 장래 Princeton 판에 흡수될 수도 있다고 서술한다. 위키피디아는 2026년 기준 원 프로젝트가 더 이상 개발되지 않고 온라인판이 이용 불가이며 Open English WordNet 같은 커뮤니티 프로젝트가 데이터를 유지한다고 적는다.
- **최신판**: 2025 Edition, 2025-12-31 공개. 2025+ 자원 120,564 synset, 핵심 2025 자원 107,519 synset. Princeton 3.1은 117,791 synset.
- **라이선스**: CC-BY 4.0(출처 표시). Princeton WordNet은 BSD 유형 라이선스로 알려져 있다.
- **기여 방식**: 기여 지침을 읽고 풀 리퀘스트를 낸다. 자동 생성 결과가 아니라 수동 검증된 변경만 받는다.
- **의미**: 오픈 언어 자원은 한 기관이 중단해도 커뮤니티가 이어받을 수 있어 연구 재현성과 도구 호환성을 지킨다(해석).
- 이 글이 확인 못 한 것: 파일 형식 상세(WN-LMF 등)와 공식 웹사이트의 내용(접속이 되지 않았다).

## 그림으로 보기
```mermaid
flowchart LR
    P["Princeton WordNet 3.1"] --> F["Open English WordNet: 포크"]
    C["커뮤니티 기여: PR"] --> R["수동 검증"] --> F
    F --> E["2025 Edition: 2025-12-31"]
```

```mermaid
flowchart TD
    A["원 프로젝트 개발 중단"] --> B["커뮤니티가 데이터 유지"] --> D["도구·연구 지속"]
```

## 예시
- NLP 실습에서 `nltk`의 WordNet 대신 Open English WordNet 데이터를 불러와 단어 관계를 탐색한다. 교육에서는 "오픈 라이선스 데이터가 왜 중요한가"를 논의한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Princeton WordNet | 원조, 개발 중단 서술 |
| Open English WordNet | 포크, CC-BY 4.0, 커뮤니티 유지 |
| [WordNet](#wordnet) | 상위 개념 |

## 더 읽을거리
- [Open English WordNet (GitHub)](https://github.com/globalwordnet/english-wordnet) — 2025판, 라이선스, 기여 방식.
- [WordNet (Wikipedia)](https://en.wikipedia.org/wiki/WordNet) — 원 프로젝트 상태와 한계.
