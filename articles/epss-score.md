# EPSS 점수

> FIRST의 EPSS는 **공개된 CVE가 향후 30일 안에 실제로 악용될 확률(0~1)** 을 머신러닝으로 추정해 매일 공개하는 점수다.

## 쉽게 말하면
날씨 예보의 강수 확률처럼, 취약점이 실제로 공격에 쓰일 가능성을 숫자로 알려 주어 한정된 인력을 가장 급한 곳에 쓰게 한다.

## 자세히
(FIRST EPSS 페이지 직접 확인.)
- **EPSS(Exploit Prediction Scoring System)**: 공개된 CVE가 **향후 30일 내 실제 악용될 가능성**을 추정하는 머신러닝 모델.
- 점수는 **0~1 확률**이며 모든 CVE에 대해 **매일 갱신**된다. **백분위**도 함께 제공한다(페이지는 더 정의하지 않음).
- 주관적 판단이 아니라 **관측된 악용 활동의 경험적 신호**에 기반한다. CSV·API·GitHub 저장소로 무료 제공.
- 용도: 제한된 조치 노력을 공격 가능성이 높은 곳에 집중. CVSS·KEV와의 결합 방법은 FIRST의 "Using EPSS" 페이지를 참조하라고 한다(이 글에서 읽지 않음).
- GitHub Dependabot 문서는 EPSS를 심각도·도달 가능성·의존성 범위·관계와 함께 고려할 입력으로 언급한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["CVE"] --> E["EPSS: 30일 내 악용 확률"]
  S["CVSS: 심각도"] --> P["우선순위 판단"]
  E --> P
```

## 예시
CVSS가 높아도 EPSS가 매우 낮으면 급하지 않다고 판단하고, EPSS가 높은 것부터 패치(판단 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| EPSS | 악용 가능성 |
| CVSS | 영향 심각도 |

## 더 읽을거리
- [FIRST: EPSS](https://www.first.org/epss/) — 직접 읽음.
- [GitHub Docs: About Dependabot alerts](https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts) — 직접 읽음.
