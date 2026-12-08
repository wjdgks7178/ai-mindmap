# 채팅 템플릿

> 채팅 모델에 넣는 `role`·`content` 메시지 목록을, 그 모델이 학습 때 본 **특수 토큰이 섞인 하나의 글자열**로 바꾸는 규칙. 템플릿이 틀리면 같은 모델도 성능이 크게 떨어진다.

## 쉽게 말하면
회의록에 "발언자: 내용" 형식이 정해져 있는데 다른 회사 양식으로 적어 건네면 읽는 사람이 헷갈린다. 모델마다 정해 둔 "대화 양식"이 있고, 채팅 템플릿은 그 양식에 맞춰 대화를 적어 주는 도구다.

## 자세히
(Hugging Face Transformers "Chat templates" 문서 기준)
- **핵심 통찰**: 채팅용으로 튜닝됐든 아니든 모든 인과 언어 모델은 토큰열을 *이어서 쓴다*. 채팅 모델은 메시지 목록으로 구성된 데이터로 미세조정([SFT](#sft))했을 뿐이고, 그 대화도 결국 토큰열이다. 역할 구조는 `<|user|>`, `<|assistant|>`, `<|end_of_message|>` 같은 제어 토큰으로 모델에게 보인다.
- **모델마다 다르다**: 같은 Mistral-7B 기반이어도 Mistral-7B-Instruct는 `[INST] … [/INST]`, Zephyr-7B는 `<|user|>`·`<|assistant|>`를 쓴다. 문서는 "잘못된 제어 토큰이면 성능이 훨씬 나빠진다"고 경고한다.
- **`apply_chat_template`**: `{role, content}` 딕셔너리 리스트를 받아 포맷된 시퀀스를 돌려준다. 흔한 역할은 `user`, `assistant`, `system`(행동 지시, 보통 맨 앞). `tokenize=True`면 토큰화까지.
- **`add_generation_prompt=True`**: 끝에 "이제 어시스턴트 차례" 토큰(ChatML이면 `<|im_start|>assistant`)을 붙인다. 없으면 모델이 답하지 않고 사용자 메시지를 *이어 쓰는* 이상한 동작을 할 수 있다. 일부 모델(예: Llama)은 어시스턴트 앞 특수 토큰이 없어 효과가 없다.
- **`continue_final_message`**: 마지막 메시지를 닫지 않고 이어 쓰게 한다. 응답의 첫머리를 미리 채우는 *프리필*(예: JSON 시작 `{"name": "`)에 쓰며 `add_generation_prompt`와 함께 쓰면 오류다.
- **특수 토큰 이중 추가 주의**: 템플릿은 이미 필요한 `<bos>`·`<eos>`를 포함한다. `tokenize=False`로 포맷한 뒤 다시 토큰화할 때는 `add_special_tokens=False`로 중복을 막는다(`tokenize=True`가 더 안전).
- **학습할 때**: 같은 템플릿을 데이터셋 전처리에 적용해 모델이 본 토큰과 맞춘다. 이때는 `add_generation_prompt=False`.
- **직접 확인**: 문서의 ChatML 형식을 따라 쓴 15줄짜리 함수로 3턴 대화를 렌더링하면 `<|im_start|>user\nHi there!<|im_end|>\n…<|im_start|>assistant\n`으로 끝나는 문서와 같은 문자열이 나온다.
- **연결**: 시스템 프롬프트와 역할 구분의 실체가 이것이다. API를 쓸 때는 서비스가 이 변환을 대신해 숨겨 준다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    M["메시지 목록<br/>role + content"] --> T["채팅 템플릿"]
    T --> S["제어 토큰이 든 문자열"]
    S --> K["토크나이저"] --> L["모델: 이어 쓰기"]
```

```mermaid
flowchart TD
    U["…user 메시지<|im_end|>"] --> G{"add_generation_prompt?"}
    G -->|"예"| A["<|im_start|>assistant → 답변 시작"]
    G -->|"아니오"| X["사용자 문장을 이어 쓸 위험"]
```

## 예시
```python
tok.apply_chat_template(
    [{"role":"system","content":"해적처럼 말해"},
     {"role":"user","content":"안녕?"}],
    tokenize=False, add_generation_prompt=True)
```
- 교육 포인트: "챗봇은 대화가 아니라 긴 글의 다음 단어 맞히기" — 템플릿이 그 간극을 메운다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 채팅 템플릿 | 메시지→토큰열 변환 규칙(모델별) |
| 시스템 프롬프트 | 템플릿 안의 `system` 역할 내용 |
| 프롬프트 엔지니어링 | 내용 설계, 템플릿은 형식 |
| 프리필 | 어시스턴트 응답의 시작부를 미리 채움 |

## 더 읽을거리
- [Hugging Face: Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — 템플릿, `add_generation_prompt`, 프리필, 학습 시 사용.
