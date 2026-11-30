# DVC params

> `params.yaml`(또는 JSON·TOML·Python 파일)에 학습률·에폭 같은 **하이퍼파라미터를 모아 두고**, `dvc.yaml`의 각 단계가 **자기가 쓰는 키만** 의존성으로 선언하게 하는 기능이다. 그 키의 값이 바뀌면 해당 단계만 다시 실행된다.

## 쉽게 말하면
요리 레시피의 "소금 1스푼" 같은 숫자들을 한 장의 메모에 모아 두고, 각 요리 단계가 "나는 소금과 불 세기만 본다"고 적어 둔다. 소금 양을 바꾸면 소금을 쓰는 단계만 다시 만들고, 포장 단계는 그대로 둔다.

## 자세히
DVC 문서(`params` 명령 페이지, `dvc.yaml` 파일 문서)를 직접 읽었다.
- **파일과 형식**: 매개변수는 YAML 1.2, JSON, TOML 1.0, Python 파일의 키-값. 기본 파일은 `params.yaml`.
- **단계에서 선언(`dvc.yaml`)**
  ```yaml
  stages:
    learn:
      cmd: python deep.py
      params:
        - epochs                 # params.yaml의 키
        - tuning.learning-rate   # 점(.) 표기로 중첩 키
        - paths                  # 그룹 전체
        - myparams.toml:         # 다른 파일의 특정 키
            - batch_size
        - config.json:           # 이 파일의 모든 매개변수를 동적 추적
  ```
  `dvc stage add -p epochs,tuning.learning-rate`처럼 `-p/--params`로도 선언한다.
- **세분화된 의존성**: 문서는 params가 "더 세분화된 단계 의존성"이며 "특정 값만 단계 상태에 영향을 준다"고 말한다. 여러 단계가 같은 파일을 공유해도 각 단계는 **자기가 나열한 값**에만 영향을 받는다.
- **변경 감지**: 매개변수 이름과 값이 `dvc.lock`에 저장된다. `dvc repro`/`dvc status`는 저장된 값을 현재 파일과 비교해 단계가 오래됐는지 판단한다. (추론: 추적 중인 키가 바뀌면 단계가 stale이 되어 재실행되고, 같은 파일의 추적하지 않는 키가 바뀌면 재실행되지 않는다. 문서는 이 결론을 직접 단정하지 않는다.)
  ```yaml
  # dvc.lock 발췌
  params:
    params.yaml:
      lr: 0.0041
      train.epochs: 70
  ```
- **변경 보기**: `dvc params diff`는 작업 공간과 직전 커밋의 값을 비교한다(`Path / Param / HEAD / workspace` 표).
- **Python 파라미터 파일**: 단순 상수·딕셔너리·리스트·클래스 속성은 읽지만 `dict(a=1, b=2)`나 `1+2` 같은 복잡한 식은 무시한다.
- **기타 쓰임**: `dvc.yaml`을 매개변수로 템플릿화할 수 있고, 파이썬에서 `dvc.api.params_show()`로 불러올 수 있다.
- **실무 팁(제안)**: 한 단계가 의존하는 키를 최소로 선언해 불필요한 재실행을 막는다. 모든 키를 한꺼번에 의존(전체 파일 추적)하면 사소한 변경에도 전체 재실행이 일어난다.

## 그림으로 보기
```mermaid
flowchart LR
  P["params.yaml: epochs, lr, batch_size"] --> D["dvc.yaml 단계가 쓰는 키만 선언"]
  D --> L["dvc.lock에 키와 값 기록"]
  L --> R{"dvc repro: 값이 바뀜?"}
  R -->|"추적 키 변경"| Y["해당 단계만 재실행"]
  R -->|"무관한 키 변경"| N["건너뜀"]
```
```mermaid
flowchart TD
  A["learn: epochs, tuning.learning-rate"] --> X["epochs 변경 → learn 재실행"]
  B["evaluate: paths.labels"] --> Z["epochs 변경 → evaluate 건너뜀"]
```

## 예시
```yaml
# params.yaml
train:
  epochs: 70
  lr: 0.0041
```
```bash
dvc stage add -n train -p train.epochs,train.lr -d src/train.py -o model.pkl python src/train.py
dvc repro            # 처음 실행
# params.yaml에서 train.lr만 바꾼 뒤
dvc params diff      # 바뀐 값 확인
dvc repro            # train 단계만 재실행
```
- 교육 활용: 같은 params 파일에 키 3개를 두고 단계 2개가 각각 다른 키를 의존하게 해, 어떤 키를 바꿀 때 어떤 단계가 도는지 예측해 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| params | 값(키 단위)에 의존, 변경 시 재실행 |
| deps | 파일 내용(해시)에 의존 |
| 명령행 인자 하드코딩 | 변경 이력 추적 불가 |
| [DVC 파이프라인](#dvc-pipelines) | params를 의존성으로 쓰는 단계 정의 전체 |

## 더 읽을거리
- [DVC params 문서](https://doc.dvc.org/command-reference/params) — 형식, `dvc params diff`(직접 읽음).
- [dvc.yaml 파일 문서](https://doc.dvc.org/user-guide/project-structure/dvcyaml-files) — 단계의 params 의존성(직접 읽음).
