# system_fingerprint

> OpenAI Chat Completions 응답에 들어 있는 필드로, 그 출력을 만든 **백엔드 구성(모델 가중치·인프라·설정의 조합)을 식별하는 값**. 값이 바뀌면 `seed`를 같게 해도 출력이 달라질 수 있다는 **변화 감지 신호**다.

## 쉽게 말하면
식당에 "오늘의 레시피 버전 번호"가 적힌 영수증이 붙는 것과 같다. 같은 메뉴를 시켰는데 맛이 달라졌다면 영수증의 버전 번호가 바뀌었는지부터 본다. 번호가 같은데도 맛이 약간 다를 수는 있지만, 번호가 바뀌었다면 다른 이유가 있다고 의심할 수 있다.

## 자세히
(OpenAI 개발자 문서 "Advanced usage"의 Reproducible outputs 절과 OpenAI cookbook을 2026-12-14에 읽었다. 현재 이 필드의 폐지 여부는 확인하지 못했고, 사용하는 API 문서를 직접 확인해야 한다.)
- **기본 비결정성(문서)**: Chat Completions는 기본적으로 비결정적이라 같은 요청에도 출력이 다를 수 있다.
- **`seed`(문서)**: 정수 하나를 정해 같은 요청들에 재사용하면 결과가 "대부분(mostly)" 같아진다. 프롬프트·`temperature` 등 나머지 파라미터를 모두 같게 해야 한다. **보장은 아니다.**
- **`system_fingerprint`(문서)**: 응답에 포함된 백엔드 구성 식별자다. 요청 사이에 값이 바뀌면 OpenAI 쪽 변경으로 출력이 달라졌을 수 있다. 문서는 OpenAI가 모델 구성을 필요에 따라 바꾸므로 결정성이 영향받을 수 있다고 명시한다. cookbook은 값이 같아도 응답이 달라질 작은 가능성이 있다고 덧붙인다.
- **쓰는 법(이 지도의 정리)**
  1. 평가 실행마다 `seed`, `temperature`, 모델명과 함께 응답의 `system_fingerprint`를 **기록**한다([평가 메타데이터](#eval-run-metadata-log)).
  2. 두 실행의 점수가 달라졌을 때, fingerprint가 같은지 먼저 본다. 다르면 "백엔드 변화가 원인일 수 있음"으로 표시하고, 같으면 샘플링 변동·프롬프트 변경을 의심한다.
  3. fingerprint가 바뀐 날의 결과는 이전과 직접 비교하지 말고 [같은 날 짝지은 비교](#same-day-paired-comparison)로 확인한다.
- **한계**: 다른 제공사에는 같은 필드가 없을 수 있고, 모델 버전 고정 별칭(snapshot)을 쓰는 것이 더 근본적인 대책이다. 필드 존재 여부는 쓰는 SDK 문서를 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["요청 + seed"] --> A["응답 + system_fingerprint"]
  A --> C{"이전 값과 같은가?"}
  C -- "같음" --> S["대체로 같은 출력 기대"]
  C -- "다름" --> D["백엔드 변경<br/>출력 달라질 수 있음"]
```
```mermaid
flowchart LR
  L["평가 로그"] --> M["모델명·seed·temperature·fingerprint"] --> N["점수 변화 원인 추적"]
```

## 예시
```python
resp = client.chat.completions.create(model=MODEL, messages=msgs, seed=1234, temperature=0)
log = {"model": MODEL, "seed": 1234, "fingerprint": resp.system_fingerprint}
```
- 업무: 주간 자동 평가에서 점수가 갑자기 떨어졌을 때 fingerprint가 바뀌었는지 확인해 "모델 변경 vs 프롬프트 변경"을 구분.
- 교육 소재: "같은 질문, 같은 설정인데 왜 답이 다를까"를 설명하는 재현성 입문.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `seed` | 샘플링을 고정하려는 입력 파라미터. 보장 아님 |
| `system_fingerprint` | 백엔드 구성 식별. 변화 감지용 출력 값 |
| 모델 스냅샷 이름 | 모델 버전을 명시적으로 고정 |
| [평가 재현성](#eval-reproducibility) | 상위 개념 |

## 더 읽을거리
- [Advanced usage (OpenAI)](https://developers.openai.com/api/docs/guides/advanced-usage.md) — seed와 system_fingerprint(직접 읽음).
- [Reproducible outputs with the seed parameter (OpenAI cookbook)](https://developers.openai.com/cookbook/examples/reproducible_outputs_with_the_seed_parameter) — 값이 달라지면 출력이 달라질 수 있음(직접 읽음, 값이 같아도 소규모 차이 가능).
