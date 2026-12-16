# 평가 실행 스크립트

> 프롬프트나 모델을 바꿀 때마다 **평가 세트를 한 번에 돌려 점수표를 만들어 주는 도구·스크립트**. 오픈소스 예: promptfoo.

## 쉽게 말하면
시험지 100장을 매번 손으로 채점하지 않고 채점기에 넣으면 점수표가 나오게 하는 것이다. 프롬프트를 고칠 때마다 버튼 하나로 "좋아졌나 나빠졌나"를 알 수 있다.

## 자세히
promptfoo 문서(promptfoo.dev, 열람 2026-12):
- **구성 파일**(`promptfooconfig.yaml`)에 프롬프트·모델·테스트(입력 변수와 기대 조건)를 적고 `npx promptfoo@latest eval`로 실행.
- **검사 유형(assertions)**: `equals`(정확 일치), `contains`/`icontains`(포함, [문자열 포함 채점](#string-match-grading)), `javascript`(사용자 함수), `similar`(임베딩 코사인 유사도 임계값), `llm-rubric`(LLM이 루브릭으로 채점, [루브릭 심판](#llm-judge-rubric)).
- **가중치·통과 기준**: 각 검사 `weight`(기본 1.0)의 가중 평균이 테스트 점수. 테스트에 `threshold`를 주면 점수가 그 이상일 때 통과. 없으면 가중치가 0이 아닌 모든 검사가 통과해야 한다.
- **출력**: JSON(프로그램 처리), HTML(사람이 보는 보고서), JUnit XML(CI 보고서 뷰어). `-o`를 여러 번 써서 한 번에 생성.
- **재사용**: `PROMPTFOO_CACHE_PATH`·`PROMPTFOO_CACHE_TTL`로 캐시해 반복 호출 비용을 줄이고, 속도 제한은 `-j 1`(동시성 낮춤)로 완화.
- **직접 만들 때 최소 구성(제안)**: 평가 세트 파일(JSONL) → 모델 호출 함수 → 채점 함수 → 결과 표(CSV) → 이전 실행과 비교. 같은 입력에 프롬프트 버전 A·B를 돌려 열을 나란히 비교.

## 그림으로 보기
```mermaid
flowchart LR
  C["설정: 프롬프트·모델·테스트"] --> R["평가 실행"]
  R --> G["검사: contains·similar·llm-rubric"]
  G --> T["점수표 JSON·HTML"]
  T --> D["이전 실행과 비교"]
```
```mermaid
flowchart TD
  P["프롬프트 수정"] --> R2["평가 재실행"]
  R2 --> S["점수 변화 확인"]
```

## 예시
```yaml
tests:
  - vars: {question: "환불 기간은?"}
    assert:
      - type: icontains
        value: "7일"
      - type: llm-rubric
        value: "정중하고 정확한 안내인가"
```
- 교육 활용: 프롬프트 두 버전의 점수표를 나란히 보는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평가 실행 스크립트 | 평가를 자동 실행·점수표화 |
| [병합 차단 임계값](#eval-score-threshold) | 점수로 배포를 막는 규칙 |
| 유닛 테스트 | 코드 로직 검사 |
| 모니터링 | 운영 중 지표 |

## 더 읽을거리
- [promptfoo: Expected outputs](https://www.promptfoo.dev/docs/configuration/expected-outputs/) — 검사 유형·가중치·임계값.
- [promptfoo: CI/CD](https://www.promptfoo.dev/docs/integrations/ci-cd/) — CI 연동.
