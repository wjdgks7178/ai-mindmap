# TEDS 표 구조 점수

> Tree-Edit-Distance-based Similarity. 표를 HTML 트리로 보고, 정답 트리와 예측 트리가 **트리 편집 거리**로 얼마나 비슷한지 0~1로 재는 표 인식 평가 지표. PubTabNet 논문(2019)에서 제안됐다.

## 쉽게 말하면
두 표를 "행→열→칸"이라는 가계도로 그려 놓고 한 쪽을 다른 쪽으로 바꾸는 데 고쳐야 할 칸 수를 센다. 적게 고칠수록 비슷하다. 칸의 위치가 어긋나거나 글자가 틀리면 점수가 깎인다.

## 자세히
(PubTabNet, arXiv 1911.10683 초록 기준)
- **PubTabNet**: 표 이미지 56.8만 장과 구조를 나타낸 HTML 주석을 짝지은 데이터셋. PubMed Central Open Access 부분집합의 논문 XML과 PDF를 매칭해 만들었다.
- **EDD 모델**: 어텐션 기반 인코더-듀얼 디코더로 표 이미지를 HTML로 변환한다. 구조 디코더가 레이아웃을 복원하고 셀 디코더가 셀 내용 인식을 돕는다. 이전 최고 대비 TEDS **절대 9.7%p** 향상(논문 주장).
- **TEDS의 의의**: 초록은 이 지표가 이전에 쓰던 지표보다 **여러 칸에 걸친 셀 정렬 오류와 OCR 오류를 더 잘 포착**한다고 말한다. 초록에는 정식 정의가 나오지 않는다.
- **일반적 정의(논문 본문 통용, 이 글에서는 재확인 안 함)**: TEDS(Ta, Tb) = 1 − EditDist(Ta, Tb) / max(|Ta|, |Tb|). 트리 노드는 표 태그(tr, td 등)와 colspan·rowspan, 셀 내용 텍스트를 포함하며 셀 내용은 문자 단위 편집 거리를 쓴다. **S-TEDS**는 내용 없이 구조만 비교하는 변형.
- **쓰임**: Docling의 TableFormer 같은 표 구조 인식 모델의 평가. 표가 많은 재무·논문 PDF 변환 품질을 비교할 때 쓴다.
- **한계**: 표를 HTML로 표현하는 방식에 의존하고, 내용 오류와 구조 오류가 한 점수에 섞인다.

## 그림으로 보기
```mermaid
flowchart LR
    G["정답 표 → HTML 트리"] --> E["트리 편집 거리"]
    P["예측 표 → HTML 트리"] --> E
    E --> N["정규화<br/>1 − 거리 / 최대 크기"]
    N --> S["TEDS 0~1"]
```
```mermaid
flowchart TB
    T["table"] --> R1["tr"]
    T --> R2["tr"]
    R1 --> C1["td: 매출"]
    R1 --> C2["td: 2025"]
    R2 --> C3["td: 합계"]
    R2 --> C4["td: 100"]
```

## 예시
표 추출 도구 A·B를 같은 논문 100개 표로 시험해 TEDS 평균을 비교한다. 병합 셀이 많은 재무제표에서만 점수가 갈린다면 병합 처리 품질 차이임을 알 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TEDS | 구조+내용을 트리 편집 거리로 평가 |
| S-TEDS | 구조만 평가 |
| 셀 단위 정확도 | 칸별 일치율, 구조 어긋남에 둔감 |
| [DocLayNet](#doclaynet) | 영역 탐지 데이터 — 표 위치는 찾아도 내부 구조는 별개 |

## 더 읽을거리
- [Image-based table recognition: data, model, and evaluation (arXiv 1911.10683)](https://arxiv.org/abs/1911.10683) — PubTabNet·EDD·TEDS(초록 열어서 읽음)
- [Docling Technical Report](https://arxiv.org/html/2408.09869) — TableFormer 표 구조 모델
