# 정규식 출력 필터

> LLM의 응답이 사용자에게 가기 전에 **정규식(패턴 매칭)으로 키·토큰·개인정보 모양의 문자열을 찾아 막거나 가리는** 단순하고 빠른 검사. 모양이 정해진 비밀(API 키, 카드번호 등)에 특히 잘 맞는다.

## 쉽게 말하면
우체국에서 소포를 내보내기 전에 "주민번호처럼 생긴 숫자 배열이 있으면 멈춤"이라는 기계 검색을 거치는 것과 같다. 빠르고 값이 싸지만, 모양이 다르게 변형된 것은 놓치고 비슷하게 생긴 정상 숫자는 잘못 잡는다.

## 자세히
(OWASP LLM02:2025와 gitleaks 저장소 README를 2026-12-13에 읽었다. 정규식 필터를 AI 응답 검사에 쓰는 구조는 이 지도의 정리이다.)
- **OWASP의 권고**: 민감 정보를 처리 전에 가리기 위해 **토큰화와 삭제(redaction)** 에서 패턴 매칭을 쓰라고 한다(LLM02:2025의 고급 기법 항목).
- **gitleaks가 보여 주는 규칙 구성(README)**: gitleaks는 git 저장소·파일·표준 입력에서 비밀을 찾는 도구이며 `gitleaks.toml`의 각 `[[rules]]`에 다음이 들어간다.
  - `regex`(패턴), `secretGroup`(비밀이 들어 있는 캡처 그룹), `entropy`(최소 섀넌 엔트로피), `keywords`(빠른 사전 거름), `path`, `tags`.
  - 오탐 관리: 규칙별·전역 **allowlist**(`paths`, `regexes`, `stopwords`, `commits`), 줄 끝 주석 `gitleaks:allow`, `--baseline-path`.
  - 프로젝트는 "feature complete"라 보안 패치만 하고 개발자가 Betterleaks로 관심을 옮긴다고 밝혔다(README 기준, 이 시점).
  이 구성은 **응답 필터를 만들 때도 그대로 참고**할 수 있다: 키워드로 먼저 거르고, 정규식으로 후보를 찾고, 엔트로피로 진짜 비밀인지 판단하고, 허용 목록으로 오탐을 줄인다(해석).
- **장점**: 빠르고(밀리초), 비용이 거의 없고, 결과가 결정적이라 테스트하기 쉽다.
- **한계(일반 원칙)**
  - 모양이 정해지지 않은 정보(이름, 주소, 기밀 문장)는 못 잡는다 → 이 경우는 [LLM 출력 필터](#llm-output-filter)나 분류기.
  - 모델이 값을 쪼개 출력하거나 인코딩(예: 글자 사이에 공백, base64)하면 우회된다.
  - 오탐: 비슷한 형식의 정상 문자열을 막는다.
  - 방어의 유일한 층으로 쓰지 말고 [최소 컨텍스트](#minimal-context-principle) 같은 예방과 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  M["LLM 응답"] --> K["키워드 사전 거름"]
  K --> R["정규식 후보 탐지"]
  R --> E["엔트로피·허용 목록 확인"]
  E -->|"비밀로 판단"| B["차단·마스킹"]
  E -->|"정상"| U["사용자에게 전달"]
```
```mermaid
flowchart TD
  S["응답 필터 선택"] --> A["모양 있는 비밀: 정규식"]
  S --> B["모양 없는 정보: LLM·분류기"]
```

## 예시
```python
import re
PATTERNS = {
  "aws_key": re.compile(r"AKIA[0-9A-Z]{16}"),
  "email":   re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
}
def mask(text):
    for name, p in PATTERNS.items():
        text = p.sub(f"[{name} 가림]", text)
    return text
```
- 고객 응답에 이메일·키 패턴이 있으면 `[email 가림]`으로 치환한 뒤 전송. 로그에는 마스킹 사실만 남긴다.
- 교육 소재: 비슷한 숫자열(전화번호와 주문번호)을 넣어 오탐·미탐을 직접 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [LLM 출력 필터](#llm-output-filter) | 의미를 이해해 미묘한 유출을 판단. 느리고 비쌈 |
| [PII 마스킹](#pii-masking) | 개인정보를 가리는 처리 전반. 정규식은 그 한 방법 |
| [차단·마스킹·재생성 정책](#block-mask-regenerate) | 걸린 뒤 무엇을 할지 |
| [출력 인코딩](#output-encoding) | 응답을 특정 환경에 안전하게 표시하는 변환. 비밀 가리기와 목적이 다름 |

## 더 읽을거리
- [OWASP LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/) — 토큰화·삭제 권고(직접 읽음).
- [gitleaks (GitHub)](https://github.com/gitleaks/gitleaks) — 정규식·엔트로피·허용 목록 규칙 구성(직접 읽음).
