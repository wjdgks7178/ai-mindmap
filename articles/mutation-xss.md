# mutation XSS

> 브라우저가 HTML을 **정제한 뒤 다시 해석·직렬화하는 과정에서 구조가 바뀌어** 안전해 보이던 입력이 스크립트로 변하는 XSS 유형. DOMPurify 같은 정제기가 방어 대상으로 삼는다.

## 쉽게 말하면
검수 통과한 포장을 개봉하는 과정에서 모양이 바뀌어 위험 물질이 되는 것이다.

## 자세히
(DOMPurify README 직접 확인. 문서는 mutation XSS를 방어 대상으로 언급하며 상세는 프로젝트 위키에 있다고 한다. 메커니즘 설명은 일반 설명이며 이 글에서 위키를 읽지는 않았다.)
- DOMPurify는 HTML·MathML·SVG를 위한 DOM 기반 XSS 정제기이며, mutation XSS와 DOM clobbering 같은 공격 부류에 대비한다고 안내한다.
- 핵심은 **정제 후 다른 처리를 하면 정제가 무효화**될 수 있다는 점이다. 정제된 출력을 다른 라이브러리가 가공해 마크업을 바꾸면 안 된다.
- 직접 정규식으로 태그를 걸러내는 방식은 이런 변형을 놓치기 쉬워 검증된 라이브러리를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 HTML"] --> S["정제"]
  S --> P["브라우저 재파싱"]
  P --> M["구조 변형 → 스크립트화"]
```

## 예시
사용자 입력 HTML을 `DOMPurify.sanitize()` 후 바로 삽입하고 그 사이에 문자열 가공을 넣지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| mutation XSS | 파싱 변형 이용 |
| 일반 저장형 XSS | 입력이 그대로 실행 |

## 더 읽을거리
- [GitHub: cure53/DOMPurify](https://github.com/cure53/DOMPurify) — README 직접 읽음.
