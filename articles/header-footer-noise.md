# 머리글·쪽번호 혼입

> PDF·문서에서 텍스트를 뽑을 때 **쪽마다 반복되는 머리글·바닥글·쪽번호·각주가 본문 문장 사이에 끼어드는** 문제. 문장이 중간에 끊기고 검색·요약에 잡음이 생긴다.

## 쉽게 말하면
책을 읽다가 쪽이 넘어갈 때마다 "제3장 · 인공지능의 역사 · 47쪽"이라는 글이 문장 한가운데 끼어든다고 상상해 보자. 사람은 건너뛰고 읽지만, 기계는 그것도 본문으로 읽는다. 그 결과 "…모델은 학습 과정에서 / 제3장 인공지능의 역사 47 / 데이터를 …" 같은 문장이 만들어진다.

## 자세히
- **왜 생기나**: PDF는 글자를 좌표로 배치한 형식이라 머리글과 본문의 구분 정보가 없다. 추출기가 쪽 위에서 아래로 읽으면 쪽의 첫·끝줄(머리글·바닥글)이 본문 흐름에 섞이고, 문단이 쪽을 넘어가는 지점에서 문장이 끊긴다.
- **도구의 분리 방식**:
  - **unstructured**(공식 문서 직접 읽음, 2026-12): 문서 요소 유형에 `Header`, `Footer`, `PageBreak`, `PageNumber`가 있어, 요소 유형으로 **쉽게 걸러낼** 수 있다(요약할 때 머리글·바닥글 제거 등). `page_number` 메타데이터는 DOCX·PDF·PPT·XLSX에 적용되며, Word의 머리글·바닥글에는 적용 쪽 범위를 뜻하는 `header_footer_type`(`primary`, `even_only`, `first_page`)이 붙는다.
  - **Docling**(공식 문서 직접 읽음): 문서 모델을 **본문(body)** 트리와 본문 밖 항목을 담는 **furniture** 트리로 나눠, 머리글·바닥글은 furniture로 분리한다. 읽기 순서는 body 트리의 자식 순서로 정해진다. 본문만 내보내는 방법은 문서에 직접 적혀 있지 않아 API 문서 확인이 필요하다(furniture를 제외하고 body만 쓰면 될 것이라는 건 이 지도의 추론).
- **직접 걸러내기**(이 지도의 정리):
  1. 쪽마다 **반복되는 줄**(상·하단 같은 문자열, 숫자만 다른 줄)을 찾아 제거한다.
  2. 쪽번호 패턴(`^\d+$`, `- 12 -`, `Page 3 of 10`)을 정규식으로 제거.
  3. 레이아웃 모델이 준 영역 라벨(header/footer/footnote)을 활용.
  4. 제거한 텍스트는 버리지 말고 **메타데이터(쪽 번호, 장 제목)** 로 보존하면 인용에 쓸 수 있다.
  5. 쪽 경계에서 끊긴 문장은 합치되 하이픈 줄바꿈을 정리한다.
- **한계**: 본문과 비슷한 짧은 각주·캡션과 머리글을 구분하기 어렵고, 장 제목이 머리글로 반복되는 경우 지우면 문맥 정보도 사라진다.

## 그림으로 보기
```mermaid
flowchart TD
  P["PDF 쪽"] --> X["텍스트 추출"]
  X --> N["본문 + 머리글 + 쪽번호 혼합"]
  N --> L["요소 유형·영역 분류"]
  L --> B["body: 본문"]
  L --> F["furniture: 머리글·바닥글·쪽번호"]
  F --> M["쪽번호·장 제목은 메타데이터로 보존"]
  B --> C["청크 분할 → 임베딩"]
```

## 예시
```python
skip = {"Header", "Footer", "PageBreak", "PageNumber"}
body = [el for el in elements if el.category not in skip]
```
쪽번호·머리글을 걸러낸 뒤 청크를 만들면, "47"이나 "제3장 …"이 검색 결과의 상위 노이즈로 올라오는 일이 줄어든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 머리글·바닥글 | 쪽마다 반복되는 정보 |
| 각주 | 본문 보충 설명. 버릴지 보존할지 정책 필요 |
| 워터마크 | 이미지·텍스트 배경 표식 |
| [읽기 순서 검출](#reading-order-detection) | 본문 흐름 복원. 머리글 제거와 함께 쓰임 |

## 더 읽을거리
- [Unstructured: Document elements](https://docs.unstructured.io/open-source/concepts/document-elements) — Header·Footer·PageNumber 요소.
- [Docling: DoclingDocument](https://docling-project.github.io/docling/concepts/docling_document/) — body와 furniture 분리.
