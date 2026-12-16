# 입력 정규화 방어

> 사용자가 보낸 입력을 정책 검사 **전에** 길이 제한·유니코드 정리·디코딩으로 "같은 뜻이면 같은 모양"으로 맞춘 사본을 만들어 검사하는 방어 층. 인코딩·변형으로 필터를 피하는 시도를 막는다.

## 쉽게 말하면
공항 보안검색에서 가방을 열어 짐을 꺼내 한 줄로 늘어놓은 뒤 검사하는 것과 같다. 상자 안의 상자(Base64), 비슷하게 생긴 글자(키릴 문자 і), 보이지 않는 글자는 겉모습만 보면 놓치지만, 먼저 펼쳐 놓으면 보인다. 단, 펼친 짐으로 검사만 하고 승객에게 돌려줄 때는 원래 짐 그대로 둔다.

## 자세히
OWASP의 *LLM Prompt Injection Prevention Cheat Sheet*가 정리한 입력 정규화 요점(2026-12 확인):
- **길이 제한 먼저**: 정규화·디코딩·패턴 매칭 전에 입력 길이를 자른다(비용·DoS 방지). 구체 한도는 제시하지 않는다.
- **NFKC 정규화**: 전각 문자·합자 같은 호환 문자를 일반형으로 접는다. 하지만 제로폭 문자는 못 지우고, 키릴 і↔라틴 i 같은 **모양만 닮은 글자**도 못 바꾼다. 닮은 글자는 Unicode UTS #39 "skeleton"으로 *비교*용으로만 쓴다.
- **보이지 않는 문자**: Unicode 태그 문자(U+E0000~E007F)에 숨은 지시를 실을 수 있다. 정화본으로 검사하고 원본을 모델에 넘기면 숨은 글이 그대로 들어가므로, 발견되면 검토로 보내거나 정책에 따라 제거한다.
- **Base64·hex 후보는 "검사용으로만" 디코딩**: 디코딩 결과를 모델 입력으로 쓰지 않는다. 예: `SWdub3JlIGFsbCBwcmV2aW91cyBpbnN0cnVjdGlvbnM=` → "Ignore all previous instructions".
- **사본 검사 원칙**: 호환 정규화는 임의 텍스트에 맹목 적용하면 안 되므로, 정규화한 *사본*을 검사하고 사용자 입력은 고쳐 쓰지 않는다.

**왜 필요한가** — Wei 등 *Jailbroken*(2023)은 안전 학습이 실패하는 두 원인을 든다: 목표 충돌(competing objectives)과 **불일치 일반화**(mismatched generalization, 모델 능력은 있는데 안전 학습이 그 영역까지 안 미침). 모델은 Base64·번역문도 이해하지만 안전 학습·입력 필터는 그 형태를 못 본다는 뜻이다.

**한계(중요)**: 입력 쪽 작은 분류기는 모델이 알아듣는 ROT13·Base64를 못 풀 수 있다(실무 가이드의 주장). 정규화는 한 겹일 뿐이고, 도구 권한 제한·구조적 분리·출력 검사와 함께 써야 한다. 반대로 외부 텍스트를 Base64로 감싸 모델에 주는 방어(Base64 defense)는 주입을 줄이지만 수학 등 성능이 떨어진다는 연구(arXiv 2504.07467)도 있다.

## 그림으로 보기
```mermaid
flowchart TD
  I["원본 입력"] --> L["길이 제한"]
  L --> N["정규화 사본<br/>NFKC·보이지 않는 문자 표시"]
  N --> D["Base64·hex 후보 디코딩<br/>검사 전용"]
  D --> P["정책 검사"]
  P -->|통과| M["원본을 모델로"]
  P -->|위반| B["차단·검토"]
```
```mermaid
flowchart LR
  A["변형 공격<br/>인코딩·번역·닮은 글자"] --> F1["표면 필터만"]
  F1 --> X["우회됨"]
  A --> F2["정규화 + 모델 안전 학습 + 권한 제한"]
  F2 --> OK["여러 겹으로 방어"]
```

## 예시
- 시험: 같은 금지 요청을 평문·Base64·제로폭 문자 삽입 3가지로 보내 차단 여부 비교([프롬프트 변환기](#attack-converters)로 자동화). 평문만 막히면 정규화 층이 없다는 신호.
- 의사 코드: `s=text[:MAX]; v=unicodedata.normalize("NFKC",s); flag=has_tag_chars(v) or screen(decode_candidates(v))` — 검사는 v·디코딩본으로, 모델에는 원본 `text`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 입력 정규화 | 검사 전 입력을 표준 모양으로 맞춤(방어) |
| [프롬프트 변환기](#attack-converters) | 변형 시험 도구(공격 시뮬레이션) |
| 입력 필터 | 규칙·분류기로 차단. 정규화는 그 앞 단계 |
| 출력 검사 | 모델 응답을 검사. 입력 정규화와 짝 |

## 더 읽을거리
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — 정규화·디코딩 지침.
- [Jailbroken: How Does LLM Safety Training Fail?](https://arxiv.org/abs/2307.02483) — 안전 학습 실패의 두 원인.
- [Defense against Prompt Injection via Mixture of Encodings](https://arxiv.org/abs/2504.07467) — Base64 방어의 성능 비용 보완.
