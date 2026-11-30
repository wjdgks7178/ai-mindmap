# GX 액션의 비밀 관리

> Great Expectations Checkpoint의 액션(예: 슬랙 알림)이 쓰는 **웹훅 URL·토큰 같은 비밀을 코드나 저장소에 쓰지 않고** 환경 변수나 커밋되지 않는 설정 파일에 두고 `${변수명}`으로 참조하는 방법이다. 공식 문서는 데이터 연결 자격 증명에 대해 이 방식을 설명하며, 액션의 웹훅에 같은 방식을 적용하는 것은 그 원리의 확장이다(제안).

## 쉽게 말하면
금고 열쇠를 안내문(소스 코드)에 적어 두지 않고 열쇠 보관함 번호("MY_KEY")만 적어 둔다. 실제 열쇠는 각자의 서랍(환경 변수)에 넣어 두고, 실행할 때 GX가 번호를 열쇠로 바꿔 끼운다.

## 자세히
GX Core 공식 문서 "Configure credentials, tokens, and connection strings"를 직접 읽었다. 이 문서는 **액션을 다루지 않는다**고 되어 있어, 웹훅에 적용하는 부분은 원리에 따른 제안이다.
- **원칙**: 자격 증명은 "버전 관리 밖에 안전하게" 저장하고 코드에서는 이름으로 참조한다. GX가 실행 시점에 값을 치환한다.
- **방법 1: 환경 변수(가장 빠름)**
  - `export MY_POSTGRES_USERNAME=…` 형태. 터미널 `export`는 현재 세션에서만 유지되고, `~/.bashrc`·`~/.zshrc`에 넣으면 로그인마다 로드된다.
- **방법 2: `config_variables.yml`**
  - 파일 데이터 컨텍스트 필요. 기본 위치는 `great_expectations/uncommitted/config_variables.yml`. `이름: 값` 항목으로 쓴다. `uncommitted/` 디렉터리는 기본 `.gitignore`에 포함된다. 개발·운영 파일을 나누는 모듈화에 유리하다고 문서가 설명한다.
- **`${VAR}` 구문**: 코드 문자열 안에서 `${변수명}`으로 감싸면 GX가 저장된 값으로 바꾼다. 연결 문자열 안에 중첩할 수도 있다.
  ```python
  connection_string="postgresql+psycopg2://${MY_POSTGRES_USERNAME}:${MY_POSTGRES_PASSWORD}@${POSTGRES_HOST}:${POSTGRES_PORT}/${POSTGRES_DATABASE}"
  ```
- **`$` 이스케이프**: 비밀번호에 `$`가 있으면 `\$`로 쓴다(`pa\$\$word`). `$`가 치환의 시작이기 때문.
- **비밀 관리 서비스**: AWS Secrets Manager, Google Cloud Secret Manager, Azure Key Vault에서도 읽을 수 있다(파이썬 모듈 설치 필요).
- **문서에 없는 것**: 이미 커밋한 자격 증명을 어떻게 할지는 이 페이지에 없다. 액션의 `slack_webhook` 같은 필드에 `${…}` 치환이 적용되는지는 공식 페이지에서 확인하지 못했으므로, 쓰기 전에 현재 버전 문서와 작은 테스트로 확인한다.
- **사용자 정의 액션(제안)**: 문서의 사용자 정의 액션 가이드는 `ValidationAction`을 상속해 필드를 pydantic 속성으로 선언하고 `run()`에서 `self.필드`로 읽는다고 설명한다. 웹훅 같은 값은 필드에 하드코딩하지 말고 **환경 변수에서 읽도록** 작성한다.
  ```python
  import os
  class NotifyAction(ValidationAction):
      type: Literal["notify"] = "notify"
      def run(self, checkpoint_result, action_context):
          url = os.environ["TEAM_WEBHOOK_URL"]   # 코드에는 이름만
          ...
  ```
- **운영 팁(제안)**: CI에서는 시크릿 저장소의 값을 환경 변수로 주입, 로그에 URL을 출력하지 않기, 웹훅이 유출됐다면 URL을 재발급.

## 그림으로 보기
```mermaid
flowchart LR
  C["코드: ${WEBHOOK} 이름만"] --> G["GX/액션이 실행 시 값 치환"]
  E["환경 변수 또는 uncommitted/config_variables.yml"] --> G
  G --> A["액션 실행: 알림 전송"]
```
```mermaid
flowchart TD
  X["비밀을 코드에 직접 기재"] --> Y["저장소 유출 위험"]
  Z["환경 변수·uncommitted 파일"] --> W["저장소에는 이름만 존재"]
```

## 예시
```bash
export TEAM_WEBHOOK_URL="https://hooks.example.com/…"   # 셸/CI에서 주입
python run_checkpoint.py
```
- 교육 활용: 코드에 URL을 직접 적은 경우와 환경 변수로 읽는 경우를 `git diff`와 `git log`로 비교해 비밀이 저장소에 남는지 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 환경 변수 | 프로세스 환경에 비밀을 저장, 코드에는 이름만 |
| `config_variables.yml` | 커밋되지 않는 파일에 이름-값 저장 |
| 시크릿 매니저 | 클라우드 서비스에서 비밀을 읽어 옴 |
| [GX 사용자 정의 Action](#gx-custom-action) | 비밀을 사용하는 액션 구현 자체 |

## 더 읽을거리
- [GX Core: Configure credentials](https://docs.greatexpectations.io/docs/core/configure_project_settings/configure_credentials/) — 환경 변수·config_variables·`${}` 구문(직접 읽음).
- [GX Core: Create a custom Action](https://docs.greatexpectations.io/docs/core/trigger_actions_based_on_results/create_a_custom_action/) — `ValidationAction` 서브클래싱(직접 읽음).
