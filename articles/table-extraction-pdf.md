# PDF 표 추출

> PDF 속 표를 행·열 구조를 살려 Markdown·CSV·JSON으로 옮기는 일. PDF는 "표"라는 개념 없이 글자를 좌표에 찍어 둔 형식이라 구조 복원이 어렵다.

## 쉽게 말하면
엑셀 표를 인쇄해 사진으로 찍은 것을 다시 엑셀로 만드는 일이다. 칸 구분선이 없거나 칸이 합쳐져 있으면 어느 글자가 어느 칸인지 맞히기 어렵다.

## 자세히
(Docling 기술 보고서 arXiv 2408.09869와 TableFormer arXiv 2203.01017의 초록 직접 확인 2026-12)
- **왜 어려운가(이 지도의 정리)**: PDF는 글자와 선을 좌표로 배치하고 행·열 의미를 저장하지 않는다. 병합 셀, 경계선 없는 표, 다단 표가 흔하다. 일반 텍스트 추출은 표를 줄 단위로 뒤섞는다.
- **Docling의 접근(논문)**: 오픈소스 PDF 변환 패키지(MIT 라이선스)로, **레이아웃 분석에 DocLayNet**, **표 구조 인식에 TableFormer**를 쓴다. 일반 하드웨어에서 적은 자원으로 효율적으로 돈다고 주장(수치 없음).
- **TableFormer(논문)**: 이미지에서 표 구조를 인식해 기계가 읽을 수 있는 형태로 바꾼다. PubTabNet의 인코더-이중 디코더 모델에 **셀용 객체 탐지 디코더**를 더했고 LSTM 디코더를 **트랜스포머 디코더**로 대체했다. 프로그램으로 만든 PDF는 **셀 내용을 PDF 원본에서 바로** 가져와 별도 OCR 학습을 피하고 비영어 표에도 도움이 된다. 구조 정확도 지표 **TEDS가 단순 표 91% → 98.5%, 복잡 표 88.7% → 95%** 로 개선(논문 주장).
- **실무 점검표**: ① 숫자 칸이 맞는 행에 들어갔는가(합계 행 검산) ② 병합 헤더가 풀렸는가 ③ 페이지 넘어가는 표가 이어졌는가 ④ 단위·통화 기호 ⑤ 표 캡션·각주 연결. 금액 표는 합계 검산과 표본 사람 확인.
- **대안**: 표만 이미지로 잘라 비전 LLM에 읽히기([LLM 비전 기반 OCR](#ocr-llm-vision)), 스프레드시트 원본이 있으면 그것을 직접 사용.

## 그림으로 보기
```mermaid
flowchart LR
  P["PDF 페이지"] --> L["레이아웃 분석: 표 영역 찾기"]
  L --> T["표 구조 인식: 행·열·병합"]
  T --> C["셀 내용 채우기"]
  C --> M["Markdown·CSV"]
  M --> V["합계 검산"]
```

## 예시
```python
from docling.document_converter import DocumentConverter
doc = DocumentConverter().convert("report.pdf").document
md = doc.export_to_markdown()      # 표는 Markdown 표로
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 표 추출 | 행·열 구조를 복원 |
| 텍스트 추출 | 글자만 순서대로(표 구조 손실) |
| [읽는 순서 복원](#reading-order-detection) | 본문 흐름 순서 |
| 표 이해(QA) | 표를 보고 질문에 답하기 |

## 더 읽을거리
- [Docling Technical Report (arXiv 2408.09869)](https://arxiv.org/abs/2408.09869) — DocLayNet·TableFormer 사용(초록 직접 읽음).
- [TableFormer (arXiv 2203.01017)](https://arxiv.org/abs/2203.01017) — 표 구조 인식과 TEDS(초록 직접 읽음).
