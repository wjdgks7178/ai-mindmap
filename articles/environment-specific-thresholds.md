# 환경별 임계값 주입

> 개발·스테이징·운영처럼 **환경마다 허용 기준이 다를 때**, 검증 규칙을 복제하지 않고 **같은 규칙에 환경별 값을 주입**하는 방법이다. 규칙은 하나, 숫자만 바뀐다.

## 쉽게 말하면
자동차 검사 기준표는 하나인데, 시험 주행(개발)은 "속도 90 이상이면 합격", 출고 검사(운영)는 "99 이상"으로 합격선만 다르게 적용하는 것이다. 기준표를 두 벌 만들면 한쪽만 고치다 어긋나기 쉽다.

## 자세히
(GX 0.18.22 pandas 백엔드에서 글쓴이가 직접 실행해 확인했다. `$PARAMETER` 문법은 앞 노드에서 다뤘다.)
- **직접 실험**: 100행 중 93행이 통과하는 데이터에 `expect_column_values_to_be_in_set`을 걸고 `mostly`를 `{"$PARAMETER": "pass_ratio"}`로 두었다. 개발은 `pass_ratio=0.90`, 운영은 `0.99`를 주입하자 **개발은 `success: True`, 운영은 `success: False`**였고 두 경우 모두 `unexpected_percent`는 **7.0**으로 같았다. 규칙 정의는 하나인데 환경 값만 달라 결과가 갈렸다. 실제 위반 비율이 같다는 점이 중요한데, 운영에서는 같은 데이터를 **불합격**으로 본다는 뜻이다.
- **구성 방법(제안)**: ① 규칙에는 숫자 대신 `$PARAMETER` 이름을 쓴다([$PARAMETER 표기](#dollar-parameter-syntax)) ② 환경별 값을 **설정 파일이나 환경 변수**에서 읽어 주입한다(예: `thresholds.dev.yaml`, `thresholds.prod.yaml`) ③ 같은 스위트를 개발·CI·운영에서 공유하고 값만 바꾼다 ④ 운영 값은 **엄격하게**, 개발·CI는 샘플 데이터 특성에 맞춰 완화. 최신 문서 방식에서는 체크포인트 `run()`의 `expectation_parameters`로 값을 넘긴다([이름 변경](#expectation-parameters-naming)).
- **무엇을 환경별로 바꿀 만한가**: `mostly` 허용치, 행 수 범위, 지연 허용 시간처럼 **데이터 규모·품질이 환경마다 다른** 값. 반대로 **필수 열 존재·키 유일성·형식** 같은 규칙은 환경별로 풀지 않는다. 개발에서 통과한 것이 운영에서 깨지는 것을 막는 것이 목적이기 때문이다.
- **함정(해석)**: ① 개발 기준이 너무 느슨하면 운영 직전에야 위반이 드러난다 ② 값의 출처·변경 이력을 남기지 않으면 누가 임계를 완화했는지 추적할 수 없다 ③ 환경별 값이 한 곳(저장소)에 모여 있어야 리뷰할 수 있다 ④ 비밀값이 아니므로 저장소에 커밋해도 되지만 **운영 값 변경은 리뷰 필수**로 한다 ⑤ 환경 이름 묶음(`dev/staging/prod`)은 늘어날수록 조합이 폭증하니 변수를 독립 관리하라는 12-Factor의 지적을 참고한다([비밀을 버전 관리 밖에 두기](#secrets-out-of-version-control)).

## 그림으로 보기
```mermaid
flowchart LR
  R["규칙: mostly = $PARAMETER pass_ratio"] --> D["개발: 0.90"]
  R --> P["운영: 0.99"]
  D --> DR["같은 데이터 → success True"]
  P --> PR["같은 데이터 → success False"]
```
```mermaid
flowchart TD
  C["규칙의 성격"] --> L["환경별 조정 가능: mostly·행 수 범위"]
  C --> F["환경별로 풀지 않음: 필수·유일·형식"]
```

## 예시
```python
import yaml
th = yaml.safe_load(open(f"thresholds.{ENV}.yaml"))      # dev: 0.90 / prod: 0.99
v.set_evaluation_parameter("pass_ratio", th["pass_ratio"])
v.expect_column_values_to_be_in_set("email_ok", [1], mostly={"$PARAMETER": "pass_ratio"})
```
- 업무 장면: CI의 샘플 데이터에서는 90%만 통과해도 PR을 통과시키고, 운영 야간 검증은 99% 미만이면 경보를 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 환경별 임계값 주입 | 같은 규칙, 환경별 값 |
| 환경별 규칙 복제 | 규칙을 여러 벌 관리(어긋나기 쉬움) |
| [$PARAMETER 표기](#dollar-parameter-syntax) | 값 자리를 변수로 만드는 문법 |
| [mostly 파라미터](#mostly-parameter) | 환경별로 바꾸는 대표 값 |

## 더 읽을거리
- [The Twelve-Factor App — III. Config](https://12factor.net/config) — 환경 묶음 대신 변수를 독립 관리(앞 노드에서 직접 읽음).
- 이 노드의 동작은 GX 0.18.22를 직접 실행해 확인한 것이다.
