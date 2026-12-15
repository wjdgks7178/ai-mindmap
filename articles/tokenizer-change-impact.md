# 토크나이저 변경의 영향

> 모델을 새 세대로 바꾸면 토크나이저가 달라져 **같은 글이 더 많은(또는 적은) 토큰**으로 세어질 수 있다. 이전 모델에서 잰 토큰 수로 비용·컨텍스트 적합성을 추정하면 어긋난다.

## 쉽게 말하면
같은 책이라도 번역본마다 쪽수가 다르듯, 토크나이저가 바뀌면 같은 문장이 다른 개수의 "조각"으로 쪼개진다. 요금표는 조각 수로 매겨지므로 모델을 바꾸면 청구서가 달라진다.

## 자세히
Anthropic 토큰 카운팅 문서를 직접 열어 확인했다(2026-12-15).
- **문서의 서술**: "Claude 4.7 이후 모델과 Claude Mythos Preview는 새 토크나이저를 쓴다. **같은 입력 텍스트가 이전 모델보다 약 30% 더 많은 토큰**을 만든다. 정확한 증가폭은 내용과 작업 형태에 따라 다르다. 이전 모델에서 잰 값을 재사용하지 말고 쓰려는 모델로 다시 세어라."
- **적용 범위**: Fable 5.2·5.1·5, Mythos 5.2·5.1·5는 Opus 4.7에서 도입된 토크나이저를 공유한다. 이 여섯 모델에서 같은 프롬프트는 같게 세어지고, Opus 4.7 이전 모델보다 대략 30% 많다. 카운팅 엔드포인트는 `model`에 지정한 모델의 토크나이저로 센다.
- **청구**: 이 모델들의 사용량과 청구는 이 토크나이저의 카운트를 반영한다. Opus 4.7 이전에서 이전할 때 이전 모델의 토큰 수로 비용이나 컨텍스트 적합성을 추정하지 말고, 쓰려는 모델 ID로 센다.
- **측정법**: 같은 요청을 현재 모델과 이전하려는 모델로 각각 `count_tokens`에 넣고 두 `input_tokens`를 비교한다.
- **영향 받는 것**: ① 월 비용 예측 ② 컨텍스트 윈도우 안에 들어가는지(특히 긴 문서) ③ 레이트 리밋(토큰 기준) ④ `max_tokens`와 작업 예산 값 ⑤ 캐시 임계 길이.
- **주의**: 약 30%는 문서가 말한 어림이며 한국어 같은 언어별 증가폭은 이 문서에 없다. 직접 측정해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  T["같은 입력 텍스트"] --> O["구 토크나이저: N 토큰"]
  T --> W["신 토크나이저: 약 1.3N 토큰"]
  W --> C["비용·한도·컨텍스트 재계산"]
```
```mermaid
flowchart TD
  M["모델 교체 계획"] --> A["현 모델로 count_tokens"]
  M --> B["새 모델로 count_tokens"]
  A --> D["비교: 증가율"]
  B --> D
  D --> E["예산·max_tokens 조정"]
```

## 예시
```python
old = client.messages.count_tokens(model=OLD, messages=msgs).input_tokens
new = client.messages.count_tokens(model=NEW, messages=msgs).input_tokens
print(new/old)   # 예: 1.28
```
- 대표 프롬프트 50개(시스템 프롬프트 포함)로 증가율 분포를 보고 월 비용 추정에 곱한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 토크나이저 | 글을 토큰으로 자르는 규칙, 모델 세대마다 다를 수 있음 |
| 단가 | 토큰당 가격. 토큰 수가 늘면 같은 글도 비용 증가 |
| [토큰 카운팅](#count-tokens-limits) | 쓰려는 모델로 직접 세는 수단 |
| 컨텍스트 윈도우 | 토큰 단위 한도, 토크나이저가 바뀌면 들어가는 글자 수가 달라짐 |

## 더 읽을거리
- [Token counting (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/token-counting) — 새 토크나이저와 이전 시 유의사항.
- [Context windows (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows) — 토큰으로 한도 관리.
