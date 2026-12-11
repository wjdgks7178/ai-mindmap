# Docling

> IBM Research Zurich가 시작해 LF AI & Data 재단이 호스팅하는 **오픈소스 문서 변환 도구**. PDF·Word·PPT 같은 문서의 레이아웃·읽기 순서·표 구조를 이해해 Markdown·JSON 등으로 바꿔 생성형 AI(RAG)에 쓸 수 있게 해 준다. 코드는 MIT 라이선스.

## 쉽게 말하면
사진처럼 찍힌 책 페이지를 "제목은 제목, 표는 표, 순서는 읽는 순서대로" 정돈된 원고로 옮겨 적어 주는 전문 타이피스트다. 그냥 글자만 뽑는 도구는 표와 단이 뒤섞이지만, 이 타이피스트는 페이지 구조를 보고 정리한다.

## 자세히
(GitHub 저장소 README 기준, 2026-12 확인)
- **지원 형식**: PDF, DOCX, PPTX, XLSX, HTML, EPUB, Apple iWork, 이미지, 오디오, 이메일, 캘린더, LaTeX, 텍스트 등. USPTO 특허·JATS 논문·XBRL 재무 보고서 같은 특수 XML도 지원.
- **PDF 이해**: 페이지 레이아웃, [읽기 순서](#reading-order), 표 구조, 코드, 수식, 이미지 분류, 스캔본용 OCR.
- **출력**: 통합 `DoclingDocument` 표현을 Markdown, HTML, WebVTT, DocTags, DocLang, 무손실 JSON으로 내보낸다.
- **모델·배포**: GraniteDocling 같은 비전-언어 모델, 오디오용 음성 인식, 로컬 실행(민감·폐쇄망 환경 대응), CLI, MCP 서버, API 서버(docling-serve).
- **연동**: LangChain, LlamaIndex, CrewAI, Haystack.
- **설치·사용**: `pip install docling`(Python 3.10 이상, 2.70.0부터 3.9 지원 종료). CLI는 `docling <URL 또는 파일>`로 Markdown 생성. 파이썬은 `DocumentConverter().convert(경로).document.export_to_markdown()` 형태.
- **최근 추가(README)**: 비디오(ASR 전사와 키프레임), OpenDocument, XBRL/iXBRL, 이메일·캘린더, EPUB, 차트→표·코드 변환 등. 메타데이터 추출은 예정.
- **규모**: 별 약 7.18만, 포크 5.6천. 코드는 MIT이지만 모델마다 별도 라이선스가 있으니 확인한다.
- **파이프라인(기술 보고서 arXiv 2408.09869)**: ① PDF 백엔드가 텍스트 토큰·좌표를 뽑고 페이지를 비트맵으로 렌더(기본 docling-parse, 대안 pypdfium) ② 페이지별 AI 모델: **레이아웃 모델**(RT-DETR 계열 객체 탐지기를 DocLayNet 등으로 재학습, onnxruntime, 72dpi, 페이지당 CPU 1초 미만)과 **TableFormer**(표의 행·열·헤더 구조 복원, 표당 2~6초) ③ 후처리: 페이지 합치기, 언어 감지, **읽기 순서 추론·보정**, 문서 객체 조립. OCR은 선택(EasyOCR 216dpi, CPU에서 페이지당 30초 이상).
- **속도(보고서, 225쪽, OCR 끔)**: Apple M3 Max 약 1.3~2.5쪽/초, Xeon E5-2690 약 0.6~1.6쪽/초. pypdfium 백엔드가 더 빠르고 메모리가 적지만 표 구조 품질이 낮다.
- **용도**: [레이아웃 기반 청킹](#layout-aware-chunking)과 결합해 RAG 전처리, 사내 문서 디지털화. [DocLayNet](#doclaynet) 같은 데이터로 학습한 레이아웃 모델을 활용.

## 그림으로 보기
```mermaid
flowchart LR
    F["PDF·DOCX·PPTX·이미지"] --> P["Docling 파이프라인<br/>레이아웃·읽기 순서·표·OCR"]
    P --> D["DoclingDocument"]
    D --> M["Markdown"]
    D --> J["JSON"]
    D --> H["HTML"]
    M --> R["RAG·LLM 입력"]
```

## 예시
```bash
pip install docling
docling https://arxiv.org/pdf/2408.09869
```
```python
from docling.document_converter import DocumentConverter
doc = DocumentConverter().convert("report.pdf").document
print(doc.export_to_markdown())
```
수백 개 사내 PDF 매뉴얼을 Markdown으로 바꿔 벡터 DB에 넣기 전 전처리로 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Docling | 레이아웃·표 구조 이해 + 다양한 형식 변환 |
| 단순 PDF 텍스트 추출 | 글자만 뽑아 표·단이 섞임 |
| OCR | 이미지 속 글자 인식(Docling이 내부에서 활용) |
| [레이아웃 분석](#layout-analysis) | Docling이 수행하는 핵심 단계 |

## 더 읽을거리
- [docling-project/docling (GitHub)](https://github.com/docling-project/docling) — 기능·설치·최근 추가(열어서 읽음)
- [Docling Technical Report (arXiv 2408.09869)](https://arxiv.org/html/2408.09869) — 파이프라인·속도(열어서 읽음)
- [DocLayNet (arXiv 2206.01062)](https://arxiv.org/abs/2206.01062) — 레이아웃 학습 데이터(초록)
