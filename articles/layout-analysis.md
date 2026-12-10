# 레이아웃 분석

> 레이아웃 분석(layout analysis)은 **문서 이미지·PDF의 한 페이지를 제목·본문·표·그림·각주 같은 영역으로 나누고 읽는 순서를 정하는 단계**다. 글자를 읽기(OCR) 전후에 구조를 잡아 주는 문서 AI의 뼈대다.

## 쉽게 말하면
신문 한 면을 받았을 때 "이건 머리기사, 이건 사진 설명, 이건 광고, 읽는 순서는 왼쪽 단부터"라고 먼저 구획을 나누는 일이다. 구획을 모르고 글자만 왼쪽 위부터 쭉 읽으면 두 단이 섞인 엉터리 문장이 된다.

## 자세히
(Docling 기술 보고서 초록과 공식 README 직접 확인, 2026-12-10.)
- 하는 일: 영역 검출(제목·본문·표·그림·수식·코드 등 분류) + 읽는 순서(reading order) 결정. 이후 영역별로 OCR, 표 구조 인식, 그림 설명을 따로 적용한다.
- **Docling**(MIT 라이선스 오픈소스 PDF 변환 패키지): 레이아웃 분석에 **DocLayNet** 모델, 표 구조 인식에 **TableFormer**를 쓰고, 일반 컴퓨터에서도 작은 자원으로 돈다(기술 보고서 v1, arXiv 2408.09869). README 기준으로 페이지 레이아웃·읽기 순서·표 구조·코드·수식·이미지 분류를 지원하고, Markdown·HTML·JSON 등으로 내보내며 로컬 실행도 가능하다.
- 필요한 이유: RAG에서 PDF를 그대로 텍스트로 뽑으면 머리말·쪽번호·표가 본문에 섞여 검색 품질이 떨어진다. 레이아웃을 알면 청크를 제목 단위로 자르고 표를 따로 다룬다.
- 다른 접근: VLM이 페이지 이미지를 보고 한 번에 구조화 결과를 내는 방식([OCR과 문서 이해](#ocr-doc-ai)). 단계가 줄지만 환각 위험이 있어 검증이 필요하다.
- 한계(일반론): 다단 편집, 회전·스캔 품질 불량, 손글씨, 복잡한 도표에서 영역 경계 오류가 난다. 샘플 문서로 직접 평가한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["페이지 이미지·PDF"] --> L["레이아웃 모델<br/>영역 검출"]
  L --> T["텍스트 영역 → OCR"]
  L --> B["표 영역 → 표 구조 인식"]
  L --> F["그림 영역 → 캡션·분류"]
  T --> O["읽기 순서로 조립"]
  B --> O
  F --> O
  O --> M["Markdown·JSON"]
```
```mermaid
flowchart TD
  X["2단 논문 페이지"] --> A["좌측 단 위→아래"]
  A --> B["우측 단 위→아래"]
  B --> C["각주·쪽번호 제외"]
```

## 예시
```python
from docling.document_converter import DocumentConverter
doc = DocumentConverter().convert("report.pdf").document
print(doc.export_to_markdown())
```
사내 보고서 PDF를 레이아웃 보존 Markdown으로 바꾼 뒤 제목 단위로 나눠 RAG 인덱스에 넣는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 레이아웃 분석 | 영역 나누기와 읽는 순서 |
| OCR | 영역 안의 글자 인식 |
| [표 추출](#table-extraction) | 표 영역의 행·열·병합 셀 복원 |
| [구조화 출력 추출](#structured-output-extraction) | 이후 단계, 필드를 스키마로 뽑기 |

## 더 읽을거리
- [Docling Technical Report (arXiv 2408.09869)](https://arxiv.org/abs/2408.09869) — DocLayNet·TableFormer 기반 변환, 초록 직접 읽음.
- [Docling README (GitHub)](https://github.com/docling-project/docling) — 기능·내보내기 형식, 직접 읽음.
