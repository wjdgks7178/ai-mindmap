# LLM용 PDF → Markdown 변환

> PDF·워드·슬라이드 같은 문서를 제목·목록·표 구조를 살린 Markdown 텍스트로 바꿔, LLM이 읽고 검색·요약할 수 있게 만드는 전처리 단계.

## 쉽게 말하면
PDF는 "종이를 그대로 찍은 사진"에 가까워서 글자가 어디 있는지만 알 뿐 어디가 제목이고 표인지 모른다. LLM에게 주기 전에 이를 "구조가 있는 메모"로 정리해 주는 일이다. 정리가 엉망이면 LLM이 표를 잘못 읽는다.

## 자세히
- **왜 필요한가**: RAG·요약에 넣을 문서가 대부분 PDF·Office 파일이고, 열 순서가 섞이거나 표가 깨지면 답 품질이 떨어진다(일반적 경험).
- **MarkItDown (Microsoft, GitHub 문서 기준)**: 가벼운 Python 도구. PDF·PowerPoint·Word·Excel, 이미지·오디오(메타데이터·캡션·음성 전사), HTML, CSV/JSON/XML, ZIP, YouTube URL, EPUB 지원. 제목·목록·표·링크 구조 보존을 목표로 하되 출력은 기계 소비용이라 사람이 보기 좋은 고품질 변환용은 아니라고 밝힌다. 설치 `pip install 'markitdown[all]'`, 사용 `markitdown file.pdf -o document.md`. OCR은 내장이 아니며 `markitdown-ocr` 플러그인에 LLM 클라이언트를 넘겨야 한다. 보안: 실행 프로세스와 같은 파일·네트워크 권한을 가지므로 신뢰할 수 없는 입력은 검증하라고 경고한다.
- **Docling (오픈소스, MIT)**: PDF·DOCX·PPTX·XLSX·HTML·이미지 등을 `DoclingDocument`로 통합하고 Markdown·HTML·JSON으로 내보낸다. 페이지 레이아웃·읽는 순서·표 구조·코드·수식 이해, 스캔 PDF용 OCR, 로컬 실행(민감·폐쇄망), LangChain·LlamaIndex 연동, MCP 서버를 제공한다. 설치 `pip install docling`, 사용 `docling <url 또는 파일>`. 모델별 라이선스는 따로 확인해야 한다.
- **선택 감각**(해석): 텍스트 위주 문서를 빠르게 훑는다면 MarkItDown류, 표·레이아웃이 중요한 보고서는 Docling처럼 레이아웃 분석을 하는 도구가 낫다. 반드시 샘플로 결과를 눈으로 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    F["PDF / DOCX / PPTX"] --> P["변환 도구<br/>MarkItDown · Docling"]
    P --> M["구조 있는 Markdown"]
    M --> C["청크 나누기"] --> E["임베딩·검색 · LLM 입력"]
```
```mermaid
flowchart TD
    S["스캔 PDF"] --> O{"OCR 필요"}
    O --> D["Docling OCR / markitdown-ocr 플러그인"]
    T["텍스트 PDF"] --> L["레이아웃·표 분석"]
```

## 예시
```bash
pip install 'markitdown[pdf]'
markitdown 계약서.pdf -o 계약서.md
```
변환 결과에서 표가 깨졌는지 눈으로 점검한 뒤 청크로 나눠 RAG에 넣는다. 사내 보고서 100건을 일괄 변환하는 스크립트에서는 실패 파일 목록을 따로 남긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MarkItDown | 가볍고 다양한 포맷, 기계용 출력 |
| Docling | 레이아웃·표 이해, OCR, 통합 문서 모델 |
| [OCR](#ocr-document-understanding) | 이미지의 글자를 읽는 기술. 변환 파이프라인의 한 부분 |
| 단순 텍스트 추출 | 구조(제목·표)를 잃음 |

## 더 읽을거리
- [microsoft/markitdown](https://github.com/microsoft/markitdown) — 지원 포맷과 사용법.
- [docling-project/docling](https://github.com/docling-project/docling) — 레이아웃 이해와 내보내기 옵션.
