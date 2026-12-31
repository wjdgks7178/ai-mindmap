# ExtractBench

> PDF 문서에서 JSON 스키마에 맞게 정보를 뽑아내는 능력을 재는 오픈소스 벤치마크. 스키마가 커질수록 최신 모델도 크게 무너진다는 점을 보여 줬다.

## 쉽게 말하면
계약서 PDF를 주고 "당사자, 금액, 날짜, 조항 목록을 이 양식 칸에 맞춰 채워 줘"라고 시켰을 때 AI가 얼마나 정확히 채우는지 채점하는 시험입니다. 양식이 3칸일 때와 300칸일 때 난이도 차이가 아주 큽니다.

## 자세히
- **논문**: ExtractBench: A Benchmark and Evaluation Methodology for Complex Structured Extraction(arXiv 2602.12247).
- **규모(초록)**: 경제적 가치가 큰 여러 도메인의 PDF 35개를 JSON 스키마와 사람이 주석한 정답과 짝지었고, 평가 가능한 필드가 12,867개입니다. 스키마는 수십~수백 필드. 저장소(ContextualAI)는 5개 스키마·4개 도메인(재무·학술·채용·스포츠)이라고 소개합니다.
- **핵심 발견**: GPT-5/5.2, Gemini-3 Flash/Pro, Claude 4.5 Opus/Sonnet 같은 최신 모델도 현실적인 스키마에서 신뢰하기 어려웠고, 필드가 늘수록 성능이 급락, 369개 필드의 재무 보고 스키마에선 테스트한 모든 모델이 유효한 출력을 한 건도 내지 못했습니다(0%).
- **평가 방법**: 스키마를 실행 가능한 명세로 보고, 필드마다 채점 방식을 선언합니다. 식별자는 정확히 일치, 수량은 허용 오차, 이름은 의미적 동등성. 배열은 항목 정렬이 필요하고, **값이 누락된 경우와 지어낸 경우(환각)를 구분**합니다([null과 누락 오류](#null-vs-missing-errors), [필드 단위 F1](#field-level-f1)).
- **같은 이름의 다른 버전 주의**: LlamaIndex의 ExtractBench 저장소는 370개 문서·8개 업무 도메인·67개 문서 유형으로 더 크고, ExtractBench Pro(arXiv 2611.33791)는 별개 벤치마크입니다. 수치를 비교할 때 어느 버전인지 확인해야 합니다. 서드파티 프로젝트가 낸 점수는 검증하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    P["PDF 문서"] --> M["모델"]
    S["JSON 스키마"] --> M
    M --> J["예측 JSON"]
    J --> E["필드별 채점"]
    G["사람 주석 정답"] --> E
    E --> R["필드 단위 지표"]
```

```mermaid
flowchart TD
    F["스키마 필드 수 증가"] --> D["성능 급락"]
    D --> Z["369개 필드: 유효 출력 0%"]
```

## 예시
- 재무 보고서 PDF에서 수백 개 항목을 한 번에 JSON으로 추출할 때, 한 번에 시키지 말고 스키마를 나눠 여러 번 호출하는 설계가 필요하다는 근거.
- 교육: 업무 자동화에서 "AI가 문서를 읽고 표를 채운다"를 도입할 때 정확도 기대치를 현실적으로 잡게 하는 자료.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ExtractBench | 복잡한 스키마의 PDF→JSON 추출 벤치마크 |
| [추출 평가셋](#extraction-eval-set) | 자기 업무용 평가셋을 만드는 방법론 |
| [필드 단위 F1](#field-level-f1) | ExtractBench류에서 쓰는 채점 지표 중 하나 |
| [JSON 스키마](#json-schema) | 추출 목표를 정의하는 명세 |

## 더 읽을거리
- [ExtractBench (arXiv 2602.12247)](https://arxiv.org/abs/2602.12247) — 초록: 규모·핵심 발견·평가 방법.
- [ContextualAI/extract-bench (GitHub)](https://github.com/ContextualAI/extract-bench) — 저장소(검색 결과 요약으로 확인).
- [run-llama/ExtractBench (GitHub)](https://github.com/run-llama/ExtractBench/blob/main/README.md) — 더 큰 별도 버전(검색 결과 요약으로 확인).
