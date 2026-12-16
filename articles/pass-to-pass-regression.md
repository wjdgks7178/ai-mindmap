# PASS_TO_PASS 회귀 검사

> 코딩 에이전트 평가(SWE-bench)에서 **수정 전에도 통과했고 수정 후에도 통과해야 하는 테스트**. 고친 코드가 **기존 기능을 망가뜨리지 않았는지** 확인한다.

## 쉽게 말하면
수도꼭지를 고쳤더니 부엌 불이 나가면 안 된다. 고친 곳(FAIL_TO_PASS)만 확인하지 않고, 원래 잘 되던 것(PASS_TO_PASS)이 계속 되는지도 확인해야 "제대로 고쳤다"고 말할 수 있다.

## 자세히
(OpenAI "Introducing SWE-bench Verified", 2026-12-16 확인.)
- **FAIL_TO_PASS**: 원 PR에서 가져온 테스트로, 수정 전 실패하고 수정 후 통과한다. 이슈가 해결됐다는 증거.
- **PASS_TO_PASS**: 수정 전후 모두 통과하는 테스트. 관련 없는 코드가 깨지지 않았는지 본다.
- 패치가 이슈를 **완전히 해결**한 것으로 인정되려면 **두 집합 모두 통과**해야 한다. 에이전트는 이 테스트들을 보지 못한다.
- 의미: FAIL_TO_PASS만 보면 "이슈는 고치고 다른 걸 부순" 패치도 통과시킨다. 실무 코드 리뷰에서 전체 테스트 스위트를 돌리는 것과 같은 안전망이다.

## 그림으로 보기
```mermaid
flowchart TD
  P["에이전트 패치"] --> F{"FAIL_TO_PASS 통과?"}
  F -->|"아니오"| X["실패"]
  F -->|"예"| R{"PASS_TO_PASS 통과?"}
  R -->|"아니오"| X2["회귀 발생 실패"]
  R -->|"예"| OK["해결로 인정"]
```

## 예시
- 날짜 파싱 버그를 고친 패치가 해당 테스트는 통과시켰지만 다른 형식 파싱 테스트를 깨면 PASS_TO_PASS에서 걸린다.
- 내 팀 에이전트 평가: "새 테스트 통과"와 "기존 테스트 전부 통과"를 따로 집계한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FAIL_TO_PASS | 고쳐야 할 것이 고쳐졌는가 |
| PASS_TO_PASS | 안 고쳐야 할 것이 안 깨졌는가 |
| [지나치게 좁은 테스트](#overly-narrow-tests) | 테스트 자체가 불공정한 문제 |

## 더 읽을거리
- [Introducing SWE-bench Verified (OpenAI)](https://openai.com/index/introducing-swe-bench-verified/) — 두 테스트 집합의 정의와 Verified 500문항.
- [SWE-bench 사이트](https://www.swebench.com/SWE-bench/) — Docker 기반 평가 하네스 소개.
