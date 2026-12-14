# 호출 전 토큰 세기

> 모델에 요청을 보내기 **전에** 입력이 몇 토큰인지 미리 세어 비용·한도·컨텍스트 초과를 예방하는 습관. Anthropic은 무료 토큰 카운팅 API를 제공한다.

## 쉽게 말하면
택배를 부치기 전에 저울에 올려 무게부터 확인하는 것과 같다. 보낸 뒤에 "초과 중량입니다"라는 연락을 받는 것보다 낫다.

## 자세히
Anthropic 토큰 카운팅 문서를 확인했다.
- 용도: 속도 제한·비용 관리, **모델 라우팅 결정**, 프롬프트를 목표 길이에 맞추기.
- 엔드포인트 `messages/count_tokens`는 메시지 생성과 같은 입력(시스템 프롬프트, **도구**, **이미지**, **PDF**)을 받아 `input_tokens` 합계를 돌려준다. 예: 시스템 프롬프트+"Hello, Claude" → 14 토큰.
- **추정치**: 실제 사용량과 소량 다를 수 있고, 시스템 최적화로 붙는 토큰이 포함될 수 있으나 **그 토큰은 청구되지 않는다**.
- **무료**이며 요청 수 제한(RPM)만 있다: Start 5,000 / Build 10,000 / Scale 20,000. 메시지 생성 제한과 **별개**.
- 제한: 서버 도구(웹 검색 등)와 MCP 커넥터, URL·파일 소스 이미지/문서는 오류. 이미지·PDF는 base64로 보내야 한다. 프롬프트 캐싱은 세기에 반영되지 않는다.
- 주의: Claude 4.7 이후 모델은 새 토크나이저라 같은 텍스트가 **약 30%** 더 많은 토큰이 된다. 모델을 옮기면 **그 모델 ID로 다시 센다**.
- 생각 토큰: 현재 턴의 생각은 입력에 포함되고, 이전 턴 생각은 모델별 보존 정책에 따라 포함 여부가 다르다.

## 그림으로 보기
```mermaid
flowchart LR
  P["프롬프트 초안"] --> C["count_tokens 호출(무료)"]
  C --> D{"한도·예산 안?"}
  D -->|"예"| S["메시지 생성"]
  D -->|"아니오"| T["줄이기·분할·모델 변경"]
```
```mermaid
sequenceDiagram
  participant A as 앱
  participant API as API
  A->>API: count_tokens (모델·시스템·도구·메시지)
  API-->>A: input_tokens
  A->>API: messages.create
```

## 예시
```python
r = client.messages.count_tokens(model="claude-opus-5-5",
      system="You are a scientist",
      messages=[{"role":"user","content":"Hello, Claude"}])
print(r.input_tokens)  # 문서 예시 값: 14
```
- 긴 문서 요약 서비스에서 토큰 수가 임계값을 넘으면 먼저 청크로 나누는 분기를 넣는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 호출 전 세기 | 입력 토큰 사전 추정 |
| usage 필드 | 호출 후 실제 사용량 |
| 출력 토큰 | 카운팅으로는 알 수 없음(생성 후 확인) |
| [토큰 수 측정 실습](#token-counting-practice) | 손으로 해 보는 연습 |

## 더 읽을거리
- [Token counting (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting) — 사용법·제한.
