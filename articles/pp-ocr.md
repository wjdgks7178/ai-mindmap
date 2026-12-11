# PP-OCR

> 바이두 PaddlePaddle 진영의 **경량 전용 OCR 모델 계열**. 글자 검출 → (방향 분류) → 글자 인식의 분업 파이프라인으로, 작은 모델(수 MB)로도 실용 수준의 속도와 정확도를 내도록 설계됐다. PaddleOCR 프로젝트(Apache-2.0)로 배포된다.

## 쉽게 말하면
서류 속 글자를 읽을 때 "글자가 어디 있는지 찾는 사람"과 "찾은 글자를 읽는 사람"이 나눠 일하는 작은 팀이다. 한 명이 모든 걸 하는 대형 AI와 달리 가볍고 빠르며, 읽은 내용을 지어내지 않고 보이는 글자만 옮겨 적는다.

## 자세히
- **원 논문(arXiv 2009.09941, PP-OCR)**: 전체 모델이 중국어 6,622자 인식용 **3.5MB**, 영숫자 63자 인식용 **2.8MB**로 매우 작다. 모델 능력을 높이거나 크기를 줄이는 "전략 모음"을 실제 데이터 소거(ablation) 실험으로 보였다. 중국어·영어 사전학습 모델을 제공하고 프랑스어·한국어·일본어·독일어 인식에서도 검증했다.
- **프로젝트 현황(PaddleOCR README, 2026-12 확인)**:
  - **PP-OCRv6**(3.7.0, 2026-06 발표): 50개 언어를 하나의 통합 모델로, 크기 3단계 tiny 1.5M / small 7.7M / medium 34.5M.
  - **PP-OCRv5**: 약 2M 파라미터 다국어 인식 모델.
  - **PP-StructureV3**: 복잡한 PDF·이미지를 Markdown/JSON으로 변환하고 표 셀 위치 같은 세밀한 좌표 제공.
  - **PaddleOCR-VL**(v1.8): 0.9B 비전-언어 문서 파싱 모델(Markdown/JSON 출력).
  - 언어 수는 헤드라인 100+, 릴리스 노트는 모델별로 50 또는 109~111로 표기가 엇갈린다. 라이선스 Apache-2.0, GitHub 별 약 9.4만. 하드웨어 CPU·GPU·XPU·NPU와 Linux·Windows·macOS 지원.
- **환각 측면**: 전용 OCR는 이미지 속 글자만 인식해 VLM처럼 없는 내용을 지어내는 환각이 적다. 전통 방식이 VLM보다 CER이 높게 나오는 사례도 있으나(2607.24077 연구 표 인용: PP-OCRv5 10.87% vs 일부 VLM 8.87~22.45%, 2차 요약) 오류 유형이 다르므로 교차 대조에 쓸 만하다.
- **설치·사용**: README에는 설치 명령이 없고 파이프라인별 문서로 링크한다(일반적으로 `pip install paddleocr` 형태이나 이 글에서는 문서로 직접 확인하지 못함).
- **한계**: 필기·심하게 열화된 이미지에서는 VLM 계열이 유리할 수 있다. 문서 의미 이해는 별도 단계.

## 그림으로 보기
```mermaid
flowchart LR
    I["문서 이미지"] --> D["글자 영역 검출"]
    D --> C["방향 분류<br/>필요 시"]
    C --> R["글자 인식"]
    R --> T["텍스트 + 신뢰도"]
```
```mermaid
flowchart TB
    P5["PP-OCRv5 ~2M"] --> P6["PP-OCRv6: 1.5M / 7.7M / 34.5M"]
    P5 --> S3["PP-StructureV3<br/>문서 구조"]
    P5 --> VL["PaddleOCR-VL 0.9B"]
```

## 예시
영수증·명함·간판 사진에서 글자와 좌표를 뽑아 [교차 대조](#ocr-cross-check)의 한 축으로 쓰거나, [신뢰도 분기](#ocr-confidence-routing)로 낮은 신뢰도 줄만 사람에게 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PP-OCR | 경량 전용 OCR 파이프라인 |
| PaddleOCR-VL | 같은 프로젝트의 문서 파싱 VLM |
| [VLM 표 추출](#vlm-vs-pipeline-table) | 한 모델이 통째로 해석, 환각 위험 |
| [OCR 환각](#ocr-hallucination) | 전용 OCR가 상대적으로 덜 겪는 문제 |

## 더 읽을거리
- [PP-OCR: A Practical Ultra Lightweight OCR System (arXiv 2009.09941)](https://arxiv.org/abs/2009.09941) — 초록 열어서 읽음
- [PaddlePaddle/PaddleOCR (GitHub)](https://github.com/PaddlePaddle/PaddleOCR) — 버전·크기·라이선스(열어서 읽음)
