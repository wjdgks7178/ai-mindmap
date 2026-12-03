# GX config_variables

> Great Expectations(GX)에서 **데이터베이스 접속 문자열 같은 비밀값을 설정 파일 밖으로 빼고 `${변수}` 자리표시자로 치환**하는 방식이다. 값은 환경 변수, `config_variables.yml`, 비밀 관리 서비스 중 하나에서 가져온다.

## 쉽게 말하면
편지 양식에 "수신인: ${이름}"이라고 적어 두고 실제 이름은 발송 직전에 채워 넣는 것이다. 양식(설정 파일)은 여러 사람과 공유해도, 이름(비밀번호)은 양식에 적히지 않는다.

## 자세히
(GX 0.18 "자격증명 설정" 문서를 직접 읽었다. 치환 동작 일부는 글쓴이가 GX 0.18.22로 직접 확인했다. 최신 GX는 구조가 다를 수 있다.)
- **세 가지 방법(문서)**: ① **환경 변수**(가장 빠름): `export MY_DB_PW=...` 후 데이터소스 추가 때 `connection_string="${POSTGRES_CONNECTION_STRING}"`처럼 참조. ② **`config_variables.yml`**: `great_expectations/uncommitted/config_variables.yml`에 값을 두고 `connection_string="${my_postgres_db_yaml_creds}"`처럼 키를 참조한다. 문서 예: `my_postgres_db_yaml_creds: postgresql://localhost:${MY_DB_PW}@$localhost:5432/postgres`. 기본 위치는 `FileSystemDataContext`에 해당하며, 한 값에 **여러 치환**이 가능하다. 문자 그대로 `$`가 필요하면 `pa\$sword`처럼 **역슬래시로 이스케이프**한다. ③ **비밀 관리 서비스**: 제공자마다 접두어 키워드를 쓰며 접두어가 맞지 않는 값은 치환하지 않는다.
  - AWS: `secret|arn:aws:secretsmanager:<region>:<account>:secret:<name>`(`pip install 'great_expectations[aws_secrets]'`)
  - GCP: `secret|projects/<project_id>/secrets/<name>`(`[gcp]`)
  - Azure: `secret|https://<vault-name>.vault.azure.net/secrets/<name>`(`[azure_secrets]`)
  - 모두 기본은 **최신 버전**이며 버전 ID를 붙여 고정하고, 비밀이 JSON 문자열이면 `|key`로 한 필드를 꺼낸다.
- **치환 순서(문서 + 추론)**: 문서는 비밀 서비스 치환이 **환경 변수 치환 뒤**에 실행되고 `config_variables.yml` 값을 쓴다고 한다. 순서를 번호로 명시하지는 않아 환경 변수 → 설정 파일 → 비밀 서비스 순이라는 것은 문서의 경고에서 추론한 것이다.
- **직접 확인한 동작(GX 0.18.22 내부 치환기에 변수 사전을 직접 넘겨 실험, 공식 사용 방식은 아님)**: 키 `my`의 값 `abc`를 `${my}`로 참조하면 `abc`로 치환됐다. 값이 `pa\$sword`이면 결과가 **`pa$sword`**(이스케이프가 풀림)였다. 같은 이름이 설정 변수 사전에 있으면 그 값이 사용됐다(`${MY_DB_PW}` → `fromfile`). 환경 변수는 데이터 컨텍스트가 변수 사전에 합쳐 주는 구조로 보이며, 치환기만 단독 호출하면 환경 변수를 직접 읽지 못해 `MissingConfigVariableError`가 났다. 즉 **내부 구조에 기대지 말고 데이터 컨텍스트를 통해** 쓰는 것이 안전하다.
- **왜 `uncommitted/`인가**: 이 폴더는 버전 관리에서 제외되는 것이 기본이라 `config_variables.yml`의 값이 커밋되지 않는다. 그래도 팀 전체 설정은 환경 변수·비밀 서비스가 낫다. → [비밀을 버전 관리 밖에 두기](#secrets-out-of-version-control), [uncommitted 폴더](#gx-uncommitted-folder).
- **주의**: 치환에 실패하면 오류가 난다(`Unable to find a match for config substitution variable`). 오류 메시지에 변수 이름이 나오므로 로그에 비밀 값은 찍히지 않는지 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  T["설정 파일(커밋)<br/>connection_string: ${DB_URL}"] --> S["치환"]
  E["환경 변수"] --> S
  Y["config_variables.yml<br/>(uncommitted)"] --> S
  K["비밀 서비스<br/>secret|..."] --> S
  S --> R["실행 시 완성된 접속 문자열"]
```
```mermaid
flowchart TD
  V["값 출처 선택"] --> A["개인 로컬: 환경 변수·uncommitted 파일"]
  V --> B["CI·운영: 암호화된 CI 변수·비밀 서비스"]
```

## 예시
```yaml
# great_expectations/uncommitted/config_variables.yml  (커밋 금지)
my_postgres_db_yaml_creds: postgresql://user:${MY_DB_PW}@localhost:5432/postgres
```
```python
context.sources.add_postgres(name="warehouse", connection_string="${my_postgres_db_yaml_creds}")
```
- 업무 장면: 데이터 검증 설정은 저장소에 공유하고, DB 비밀번호는 개발자 노트북에서는 환경 변수, 운영에서는 클라우드 비밀 서비스에서 가져온다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 환경 변수 | 가장 단순. 프로세스마다 설정 |
| config_variables.yml | 로컬 파일. `uncommitted/`로 커밋 제외 |
| 비밀 서비스 | 중앙 관리·교체·감사 용이 |
| [CI에서 GX 실행](#gx-ci-run) | 파이프라인에서 비밀을 주입하는 맥락 |

## 더 읽을거리
- [How to configure credentials (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/oss/guides/setup/configuring_data_contexts/how_to_configure_credentials/) — 세 가지 자격증명 방식과 접두어(직접 읽음).
