# 프롬프트 룩업 디코딩

> 투기적 디코딩의 변형으로, 별도의 작은 "초안 모델" 대신 **프롬프트 안에서 같은 구절을 찾아 그 뒤 토큰을 후보로 제안**하고 본 모델이 한 번에 검증해 속도를 높이는 방법(PLD).

## 쉽게 말하면
받아쓰기를 하는데 선생님이 읽어 준 글을 거의 그대로 옮겨 적는 상황이다. 방금 쓴 단어 몇 개가 원문에 있으면 "다음 열 단어도 원문에 이어진 그대로겠지" 하고 한꺼번에 쓰고, 틀린 곳만 고친다. 새로 지어 쓰는 글에선 소용없지만, 베껴 쓰는 글에선 훨씬 빠르다.

## 자세히
(원 저자 apoorvumang의 GitHub README 기준)
- **방법**: 매 단계에서 지금까지 생성한 마지막 n개 토큰(n-gram)을 입력 프롬프트에서 찾는다. 긴 n-gram부터 시도해 1토큰까지 줄여 간다. 일치하면 그 뒤에 이어진 토큰들을 후보로 삼고, 본 모델이 한 번의 순전파로 검증한다. 맞은 만큼은 여러 토큰을 한 번에 얻는다.
- **파라미터**: `max_ngram_size`(실험 3), `num_pred_tokens`(실험 10). 저자는 이 값을 많이 튜닝하지 않았다고 밝힘.
- **장점**: 추가 모델·모델 수정·외부 데이터 저장소가 필요 없다. 
- **성능(저자 실험, Mistral-7B-Instruct-v0.1, A100 40GB, 그리디)**: 요약(CNN/DailyMail)·문맥 질의응답(HAGRID)에서 평균 약 2.4배. 입력 의존 작업 전반에서 2~4배라고 정리. 멀티턴 챗(MT-Bench)은 이득이 작고, 롤플레이는 반복 구절이 적어 가장 적었으며, 코딩은 코드 복사 때문에 2턴에서 큰 이득, 추출은 1턴에서 최대.
- **미검증(저자가 열린 질문으로 적음)**: 샘플링 디코딩, FLOPs 대비 이득. 다만 Transformers 문서(llm_optims)는 `do_sample=True, temperature=0.7`와 함께 쓰는 예를 싣고 있어 샘플링도 지원된다.
- **사용**: Hugging Face transformers에 내장 — `model.generate(**inputs, prompt_lookup_num_tokens=10)`. vLLM에서는 `speculative_model="[ngram]"`(README 기준, 현재 문법은 버전별 확인).
- 출력은 검증을 거치므로 그리디 기준으로 본 모델 단독 결과와 같아야 한다는 것이 투기적 디코딩의 기본 성질이다.

## 그림으로 보기
```mermaid
flowchart LR
    A["지금까지 생성한<br/>마지막 n토큰"] --> B{"프롬프트에<br/>같은 구절?"}
    B -->|있음| C["뒤따르는 10토큰을<br/>후보로 제안"]
    B -->|없음| G["평소처럼 1토큰 생성"]
    C --> V["본 모델이 한 번에 검증"]
    V -->|맞은 만큼 채택| O["여러 토큰 한 번에 전진"]
```

## 예시
- 긴 계약서를 요약하며 조항 이름을 그대로 인용하는 작업, 코드 한 줄만 고치고 나머지는 그대로 다시 출력하는 편집 작업에서 효과가 크다.
- `model.generate(**inputs, prompt_lookup_num_tokens=10, max_new_tokens=256)` 한 줄 추가로 시험한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 투기적 디코딩(초안 모델) | 작은 모델이 후보를 만듦. PLD는 프롬프트 문자열 매칭 |
| [TTFT](#ttft-metric) | PLD는 디코딩 속도(ITL)를 줄이지 TTFT는 못 줄임 |
| [정적 KV 캐시와 compile](#static-kv-cache-compile) | 다른 축의 가속. 함께 쓸 수 있음 |

## 더 읽을거리
- [prompt-lookup-decoding (GitHub)](https://github.com/apoorvumang/prompt-lookup-decoding) — 원 저자 README, 실험 수치(열어서 읽음)
- [Transformers: Generation strategies](https://huggingface.co/docs/transformers/generation_strategies) — 열어 봤으나 PLD 항목은 못 찾음, 기본 디코딩 전략 참고용
