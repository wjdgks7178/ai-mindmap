# 개인정보 마스킹

> 텍스트·로그·체크포인트에 들어간 **이름·카드번호·전화번호 같은 개인식별정보(PII)를 찾아 가리거나 대체**해 저장하는 처리.

## 쉽게 말하면
서류를 복사해 외부에 줄 때 이름과 주민번호 칸을 검은 펜으로 지우는 것과 같다. 에이전트 대화 기록·체크포인트에 개인정보가 쌓이기 전에 가려서 저장한다.

## 자세히
- 도구 예: Microsoft이 만든 오픈소스 **Presidio**(현 Data Privacy Stack 소속, 2026-12-16 확인). **Analyzer**는 이름 인식(NER)·정규식·규칙·체크섬·문맥으로 텍스트의 PII를 찾고 외부 탐지 모델도 연결할 수 있다. **Anonymizer**는 찾은 항목을 여러 연산자로 비식별화한다(공식 첫 페이지에 연산자 이름은 없음). 이미지 내 PII 제거(OCR), 정형·반정형 데이터 모듈도 있다. 지원 엔터티 예: 카드번호, 이름, 위치, 주민/사회보장번호, 비트코인 지갑, 미국 전화번호 등.
- 한계: 자동 탐지는 **모든 민감정보를 찾는다고 보장할 수 없어** 다른 안전장치와 같이 써야 한다(Presidio 문서).
- GDPR 원칙과 연결: 개인정보는 목적에 "적절하고 관련 있으며 필요한 것으로 제한"되어야 하고(5조 1항 c, 데이터 최소화), 식별 가능한 형태는 필요한 기간 이상 보관하지 않는다(5조 1항 e, 보관 제한). 그래서 [데이터 최소화](#data-minimization)와 같이 설계한다.
- LangGraph 맥락: 체크포인트(상태 저장)에 PII가 들어가면 삭제 대상이 늘어난다. 저장 전 마스킹, 보관 정책에 따른 삭제 작업이 필요하다.
- 마스킹 방식 종류(일반 개념): 가림(`***`), 치환(`<PERSON>`), 해시, 암호화(복원 필요 시).

## 그림으로 보기
```mermaid
flowchart LR
  I["원문 텍스트"] --> A["Analyzer<br/>PII 탐지"]
  A --> N["Anonymizer<br/>가림·치환"]
  N --> S["저장·로그·체크포인트"]
  A -. 누락 가능 .-> R["추가 방어 필요"]
```

## 예시
```python
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
text = "김민수 카드 4111-1111-1111-1111"
res = AnalyzerEngine().analyze(text=text, language="en")
print(AnonymizerEngine().anonymize(text=text, analyzer_results=res).text)
```
- 한국어 이름·주민번호는 별도 인식기가 필요할 수 있다(기본 인식기는 영어 중심; 사용 전 확인).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 마스킹 | 가려서 표시·저장 |
| 익명화 | 되돌릴 수 없게 식별 불가 |
| 가명화 | 별도 정보 없이는 식별 불가, 복원 가능 |
| [데이터 최소화](#data-minimization) | 애초에 덜 모으기 |

## 더 읽을거리
- [Presidio](https://presidio.dataprivacystack.org/) — PII 탐지·비식별화 도구.
- [GDPR Art. 5](https://gdpr-info.eu/art-5-gdpr/) — 데이터 최소화·보관 제한 원문.
