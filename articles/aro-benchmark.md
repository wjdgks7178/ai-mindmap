# ARO 벤치마크

> 이미지-텍스트 모델(CLIP 등)이 **속성(Attribution)·관계(Relation)·어순(Order)**을 제대로 이해하는지 보는 시험이다. 모델이 문장을 "단어 주머니"처럼 처리한다는 사실을 보여 준 Yuksekgonul 등의 2023년(ICLR) 연구에서 나왔다.

## 쉽게 말하면
"말이 풀을 먹는다"와 "풀이 말을 먹는다"는 단어가 같지만 뜻이 다르다. 사진 속 장면에 어느 문장이 맞는지 고르게 했더니 많은 모델이 거의 찍는 수준이었다. 단어가 있는지만 보고 단어 사이의 관계는 못 보는 것이다.

## 자세히
(2026-12-19, 논문 arXiv 2210.01936의 초록과 본문(결과 절)을 열어 읽고 정리, 수치는 논문 기준)
- **구성(5만 건 이상)**
  - **VG-Relation**: 이미지와 문장 쌍. 예: "the horse is eating the grass" vs "the grass is eating the horse". 둘 중 맞는 것 고르기, 우연 수준 50%.
  - **VG-Attribution**: 속성이 어느 사물에 붙는지(예: 색·상태) 구분. 우연 50%.
  - **COCO-Order / Flickr30k-Order**: 원래 캡션과 단어 순서를 뒤섞은 네 가지 변형 캡션 중 원본 고르기, 우연 20%.
- **결과**: 최신 모델 다수가 관계 평가에서 우연 수준 근처 또는 그 이하였다. CLIP은 VG-Relation 약 63%, VG-Attribution 62%, COCO-Order 46%, Flickr30k-Order 59%(표기는 NegCLIP과 비교한 수치). BLIP·X-VLM은 속성에서 88%·87%로 좋았지만 어순에서는 우연에 가까웠고, Flava는 속성 73%인데 관계는 25%로 우연 이하였다. 모델마다 강한 곳이 다르다.
- **원인 해석(저자)**: 일반 검색 벤치마크는 구성·어순 정보 없이도 풀 수 있고, 대조 학습은 그 검색을 최적화하므로 구성 구조를 배울 동기가 약하다. → [대조 학습의 지름길](#contrastive-pretraining-shortcuts)
- **처방(저자)**: **구성 인식 하드 네거티브 마이닝**. 순서를 바꾼 문장을 오답 후보로 넣어 대조 학습을 미세조정한 모델이 **NegCLIP**이다. VG-Relation 63→81%, VG-Attribution 62→71%, COCO-Order 46→86%, Flickr30k-Order 59→91%로 올랐고 다른 하위 과제 성능은 크게 줄지 않았다고 보고한다(표본 1회 실험, 반복은 못 했다고 논문이 밝힘).
- **의미**: "검색이 잘 된다"와 "문장을 이해한다"는 다르다. 임베딩 기반 검색(RAG)에서 "A가 B를 인수" vs "B가 A를 인수"를 구분 못 할 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
    I["이미지: 말이 풀을 먹는다"] --> M["이미지-텍스트 모델"]
    C1["말이 풀을 먹는다"] --> M
    C2["풀이 말을 먹는다"] --> M
    M --> R["맞는 캡션 고르기<br/>우연 50%"]
```
```mermaid
flowchart LR
    T["벤치마크 3종"] --> A["속성 VG-Attribution"]
    T --> R["관계 VG-Relation"]
    T --> O["어순 COCO·Flickr-Order"]
```

## 예시
- 사내 문서 검색에 CLIP류 임베딩을 쓸 때, "왼쪽 문", "문 왼쪽" 같은 위치 관계 질의가 정확한지 소규모로 직접 시험해 본다.
- 교육 포인트: 모델 점수 하나로 이해를 말하지 말고 "문장 구조를 바꿔도 맞히는가"로 시험해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ARO | 속성·관계·어순 이해를 **진단**하는 시험 |
| 일반 검색 벤치마크 | 대략적인 의미 일치만 봐도 풀림 |
| [CLIP의 한계](#clip-limitations) | ARO가 드러낸 문제가 속한 상위 주제 |
| [속성 결합](#attribute-binding) | 속성을 올바른 개체에 연결하는 능력 |
| [구성적 평가](#compositional-evaluation) | 구조를 바꿔 이해를 확인하는 평가 방식 |

## 더 읽을거리
- [When and why vision-language models behave like bags-of-words, and what to do about it? (arXiv 2210.01936)](https://arxiv.org/abs/2210.01936) — ARO와 NegCLIP의 원 논문.
