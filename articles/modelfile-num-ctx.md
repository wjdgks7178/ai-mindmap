# Modelfile과 num_ctx (Ollama 컨텍스트 크기)

> Ollama를 OpenAI 호환 API로 쓸 때는 **요청에서 모델의 컨텍스트 크기를 정할 방법이 없다.** `Modelfile`에 `num_ctx`를 지정해 새 모델 이름으로 만들어 두고, 그 이름을 요청에 쓰는 것이 공식 안내하는 우회법이다.

## 쉽게 말하면
식당의 **기본 접시 크기**를 손님이 주문서에 적을 수 없다면, 주방에서 "큰 접시 세트 메뉴"를 따로 만들어 두고 그 메뉴 이름으로 주문하는 방식이다.

## 자세히
Ollama OpenAI 호환 문서(열어 확인):
- 문제: "OpenAI API에는 모델의 컨텍스트 크기를 설정할 방법이 없다."
- 해결 절차: ① `Modelfile`을 만들어 `FROM <모델>`과 `PARAMETER num_ctx <크기>`를 쓴다 ② `ollama create mymodel` 실행 ③ 요청의 모델 이름에 `mymodel`을 넣는다.
- **Modelfile 예(개념)**:
```
FROM llama3.2
PARAMETER num_ctx 16384
```
- **주의(일반 지식)**: 컨텍스트가 길수록 **메모리(KV 캐시)** 를 더 쓰고 속도가 느려진다([KV 캐시 크기](#kv-cache-size-formula)). 기본값이 작아서 긴 문서를 넣으면 앞부분이 **조용히 잘려** 엉뚱한 답이 나오는 일이 흔하다. `num_ctx`는 모델이 지원하는 최대 길이를 넘기면 안 된다.
- **확인 방법**: 긴 문서 끝에 질문의 핵심 사실을 넣고 답하는지 시험(긴 컨텍스트 시험: [긴 컨텍스트 평가](#long-context-eval)).
- 환경: 하드웨어 RAM/VRAM에 맞춰 단계적으로 늘려 본다.

## 그림으로 보기
```mermaid
flowchart LR
  M["Modelfile: FROM + num_ctx"] --> C["ollama create mymodel"]
  C --> N["새 모델 mymodel"]
  N --> R["요청에서 model=mymodel"]
```
```mermaid
flowchart TD
  X["num_ctx 작음"] --> Y["긴 입력이 잘림 → 엉뚱한 답"]
  Z["num_ctx 큼"] --> W["메모리·지연 증가"]
```

## 예시
- 사내 문서 요약을 로컬 모델로 돌릴 때: 기본 설정으로는 3장까지만 읽고 요약해도 모를 수 있다. `num_ctx 16384`로 만든 모델명으로 호출하고, 문서 끝 내용이 요약에 반영되는지 확인한다.
- 점검: 응답이 문서 뒷부분 내용을 전혀 반영하지 않으면 입력이 잘리고 있는지 의심.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| num_ctx | 로컬 모델이 한 번에 보는 토큰 수(서버 설정) |
| [base_url 교체](#base-url-swap) | 호환 서버로 요청 보내기 |
| [부분 호환](#partial-compatibility) | 컨텍스트 설정 불가도 그 사례 |
| [컨텍스트 윈도](#llm-basics) | 일반 개념 |

## 더 읽을거리
- [Ollama — OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility) — Modelfile로 num_ctx 설정(열어 확인)
