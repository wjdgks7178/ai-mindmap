# 평가 재현성

> 같은 모델·같은 평가 세트로 **다시 돌렸을 때 같은 점수를 얻을 수 있는가.** LLM은 샘플링·서버 변경·환경 설정 때문에 완전한 재현이 어려우므로, 온도·시드·모델 버전·환경을 기록하고 여러 번 돌려 평균과 변동을 보고한다.

## 쉽게 말하면
같은 레시피로 요리해도 불 세기, 재료 상태, 오븐에 따라 맛이 조금 달라진다. 그래서 "오븐 온도와 재료 구매일까지 적어 두고 세 번 만들어 평균을 낸 맛"으로 비교해야 공정하다.

## 자세히
(OpenAI Cookbook의 "How to make your completions outputs consistent with the new seed parameter"와 Anthropic의 인프라 잡음 글을 2026-12-13에 읽었다. seed 관련 설명은 해당 글 시점의 일부 모델에 대한 것이다.)
- **시드는 최선 노력(OpenAI 글)**: `seed` 파라미터는 **결정성을 보장하지 않는다.** 같은 시드와 파라미터로 요청하면 보통 같은 출력이 나오지만 "결정성은 보장되지 않으며 `system_fingerprint`로 백엔드 변화를 모니터링해야 한다"고 한다.
- **`system_fingerprint`(OpenAI 글)**: 응답을 만든 **백엔드 구성(모델 가중치, 인프라 등)** 의 식별자. 요청 파라미터가 바뀌면 변하고, 제공자가 서빙 인프라를 업데이트할 때(1년에 몇 번)도 변한다. 시드·파라미터·fingerprint가 모두 같으면 출력이 거의 같아야 하지만 모델 고유의 미세한 비결정성이 남을 수 있다.
- **실험(글)**: 시드 없이 5번 요청하면 출력이 눈에 띄게 달랐고, 시드 123·온도 0으로 5번 요청하면 훨씬 비슷했다(평균 임베딩 거리 약 0.045 대 0.114). fingerprint는 모든 실행에서 같았다. 당시 기능은 베타로 `gpt-4-1106-preview`와 `gpt-3.5-turbo-1106`에서만 지원됐다.
- **인프라도 변수다(Anthropic 글)**: 자원·시간 제한 설정만으로 Terminal-Bench 2.0 점수가 최대 6%p 달랐다. 자원 설정을 통제된 변수로 기록해야 한다. → [인프라 잡음](#infrastructure-noise)
- **재현성을 높이는 기록 목록(제안)**
  1. **모델 ID와 버전(스냅샷 날짜)**, 가능하면 응답의 fingerprint 같은 백엔드 식별자.
  2. **온도·top-p·시드·최대 토큰** 등 샘플링 설정.
  3. **프롬프트 전문과 템플릿 버전**, 평가 세트 버전·해시.
  4. **하네스·도구·자원 설정**(CPU·메모리·시간 제한).
  5. **실행 날짜와 횟수**.
- **보고 방식(제안)**: 한 번의 점수가 아니라 **여러 번(예: 3~5회) 실행의 평균과 범위**를 쓴다. 차이가 변동 범위보다 작으면 "차이 없음"으로 본다. 모델이 조용히 업데이트되는 API는 비교 실험을 **같은 날 같은 설정으로** 묶어 돌리는 편이 안전하다.

## 그림으로 보기
```mermaid
flowchart TD
  R["평가 결과"] --> A["모델 버전·fingerprint"]
  R --> B["샘플링 설정·시드"]
  R --> C["프롬프트·평가 세트 버전"]
  R --> D["자원·하네스 설정"]
  R --> E["실행 횟수·날짜"]
```
```mermaid
flowchart LR
  S["시드 고정"] --> N["더 비슷한 출력"]
  S -.->|"보장은 아님"| V["백엔드 업데이트 시 달라짐"]
```

## 예시
```python
resp = client.chat.completions.create(model=MODEL, messages=msgs,
                                      temperature=0, seed=123)
log({"fingerprint": resp.system_fingerprint, "params": {"temperature": 0, "seed": 123}})
```
- 같은 평가를 3번 돌려 정확도 71.2, 70.5, 72.0이 나왔다면 평균 71.2, 범위 1.5%p. 다른 모델과의 차이가 1%p면 의미 없는 차이일 수 있다.
- 교육 소재: 같은 프롬프트를 시드 유무로 5번씩 돌려 출력 차이를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [샘플링 온도와 평가](#sampling-temperature-eval) | 온도 설정이 평가에 미치는 영향 |
| [인프라 잡음](#infrastructure-noise) | 환경 설정이 점수를 바꾸는 현상 |
| [리더보드 읽는 법](#leaderboard-reading) | 점수 해석 체크리스트 |
| 결정적(deterministic) 시스템 | 같은 입력이면 항상 같은 출력. LLM API는 보통 아님 |

## 더 읽을거리
- [Reproducible outputs with the seed parameter (OpenAI Cookbook)](https://developers.openai.com/cookbook/examples/reproducible_outputs_with_the_seed_parameter) — seed·system_fingerprint·실험(직접 읽음).
- [Quantifying infrastructure noise in agentic coding evals (Anthropic)](https://www.anthropic.com/engineering/infrastructure-noise) — 환경 설정이 점수를 흔듦(직접 읽음).
