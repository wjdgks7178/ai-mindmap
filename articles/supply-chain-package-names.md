# 패키지 이름 사칭 위험

> AI 코딩 도구가 **존재하지 않는(환각한) 패키지 이름**이나 비슷한 이름을 추천하고, 공격자가 그 이름을 먼저 등록해 악성 코드를 심어 두는 공급망 공격을 **슬롭스쿼팅(slopsquatting)**이라 한다. AI가 알려 준 패키지는 설치 전에 검증해야 한다.

## 쉽게 말하면
길 안내 앱이 존재하지 않는 "가짜 식당 주소"를 알려 줬는데, 사기꾼이 미리 그 주소에 가짜 가게를 차려 둔 것과 같다. 안내만 믿고 들어가면 속는다.

## 자세히
(The Register 기사, 검색으로 확인한 Trend Micro·InfoWorld 요약 참고. 기사 수치는 연구 인용이라 원 논문 확인 필요)
- **환각 비율**: 코드 생성 연구에서 **상용 모델 약 5.2%, 오픈 모델 약 21.7%**의 추천 패키지가 실제로 없었다(The Register). 2025년 3월 논문은 57.6만 개 코드 샘플에서 추천 패키지의 **19.7%**가 레지스트리에 없었다고 보고(검색 요약).
- **반복성이 위험의 핵심**: 같은 프롬프트를 10번 돌렸을 때 환각 이름이 **매번 같게** 나온 경우가 43%, 한 번도 안 나온 경우가 39%. 안정적으로 반복되는 이름만 골라 선점할 수 있다.
- **용어**: Python Software Foundation의 Seth Michael Larson이 slopsquatting이라 불렀다. 기존 **typosquatting**(오타 이름 선점)과 달리 오타가 아닌 **AI가 지어낸 이름**을 노린다.
- **실제 사례**: 연구자가 환각 이름을 무해한 빈 패키지로 PyPI에 올리자 3개월 만에 3만 건 넘게 다운로드(검색 요약). 2026-01 Aikido Security가 AI가 추천한 npm 패키지 `react-codeshift`(실제 `jscodeshift`와 `react-codemod`가 뒤섞인 환각 이름)를 발견(검색 요약). 악성 등록으로 이어진 사례가 얼마나 되는지는 자료마다 달라 **규모는 불확실**하다(Larson도 정량화가 어렵다고 말함).
- **대응(기사 언급)**: 설치 전에 실제 존재·유명 여부·오타 확인, 패키지 내용 검토, 조직 내 레지스트리 미러로 허용 패키지 통제, 동작 기반 보안 스캐너 사용.
- **실무 체크리스트**(일반 지식 포함): 다운로드 수·게시일·저장소 링크·유지보수자를 본다 / 이름이 방금 만들어진 것인지 / `npm view <이름>`으로 메타데이터 확인 / 락 파일로 버전 고정 / 새 패키지는 `postinstall` 스크립트 유무 확인.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as AI 코딩 도구
  participant D as 개발자
  participant X as 공격자
  participant R as npm·PyPI
  A->>D: "pip install fake-pkg 쓰세요" (환각)
  X->>R: 같은 이름으로 악성 패키지 등록
  D->>R: 설치 실행
  R-->>D: 악성 코드가 설치됨
```
```mermaid
flowchart TD
  S["AI가 패키지 추천"] --> C1{"레지스트리에 존재?"}
  C1 -->|"아니오"| X["환각: 쓰지 않음"]
  C1 -->|"예"| C2{"다운로드·게시일·저장소 신뢰?"}
  C2 -->|"의심"| X2["직접 검색해 공식 이름 확인"]
  C2 -->|"신뢰"| OK["설치 후 락 파일 커밋"]
```

## 예시
```bash
npm view some-package time.created repository.url maintainers
pip index versions some-package
```
- 프롬프트 습관: "이 기능을 쓸 수 있는 패키지를 3개 알려 주고, 각 공식 저장소 링크를 같이 달아줘"라고 요구한 뒤 링크를 직접 열어 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 슬롭스쿼팅 | AI가 지어낸 이름을 선점 |
| 타이포스쿼팅 | 사람이 틀리기 쉬운 오타 이름 선점 |
| 의존성 혼동 | 사내 패키지 이름을 공개 레지스트리에 올려 가로챔 |
| [package-lock.json](#package-lock) | 버전 고정이지 패키지 신뢰성 검증은 아님 |

## 더 읽을거리
- [LLMs can't stop making up software dependencies (The Register)](https://www.theregister.com/2025/04/12/ai_code_suggestions_sabotage_supply_chain/) — 비율·반복성·대응.
