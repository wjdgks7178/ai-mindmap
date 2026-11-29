# 리눅스 extra_hosts

> 도커 컨테이너 안에서 호스트 컴퓨터에 접속하려고 `host.docker.internal`을 쓸 때, 도커 데스크톱 밖(예: 리눅스)에서는 호스트 이름을 직접 매핑해 줘야 할 수 있다. 이때 `--add-host`의 특수 값 `host-gateway`를 쓴다.

## 쉽게 말하면
회사 건물 안내 데스크가 "본관"이라는 이름을 알아서 풀어 주는 건물(도커 데스크톱)이 있고, 그런 안내가 없는 건물(리눅스)도 있다. 후자에서는 "본관 = 이 주소"라고 출입증에 직접 적어 줘야 한다.

## 자세히
(Docker 공식 `docker container run` 문서의 `--add-host` 설명을 직접 읽고 확인. 컨테이너를 실제로 띄워 보지는 않았다.)
- **`--add-host`**: 컨테이너의 `/etc/hosts`에 사용자 지정 `호스트:IP` 항목을 추가한다. 여러 번 쓸 수 있다.
- **`host-gateway` 특수 값**: 문서에 따르면 호스트의 내부 IP 주소로 해석된다. 컨테이너가 호스트에서 돌고 있는 서비스에 접속하고 싶을 때 유용하다고 설명한다.
- **권장 호스트 이름**: `host.docker.internal`. 도커 데스크톱은 이 이름을 자동으로 해석한다고 문서가 말하고, 그 외 환경은 dockerd 레퍼런스의 "Configure host gateway IP"를 참고하라고 한다.
- **문서의 예**: `docker run --add-host host.docker.internal=host-gateway curlimages/curl -s host.docker.internal:8000/hello`
- **이번에 확인하지 못한 것**: 문서 페이지는 `--add-host`·`host-gateway`의 최소 도커 버전이나 리눅스 전용 요구사항을 적지 않았고, 리눅스에서 `host.docker.internal`이 자동 해석되는지도 말하지 않는다. `docker-compose.yml`의 `extra_hosts` 문법은 이 글에서 별도 문서로 확인하지 않았다(미확인).
- **Label Studio ML 백엔드에 적용(제안)**: LS 컨테이너에서 ML 백엔드(호스트 9090)에 접속해야 하는데 `host.docker.internal`이 안 풀리면 `--add-host host.docker.internal=host-gateway`를 붙여 시험하고, 안 되면 호스트 IP를 직접 쓴다([Docker 네트워킹과 host.docker.internal](#docker-host-networking-ls)). 연결 확인은 LS 컨테이너 안에서 `curl http://host.docker.internal:9090/health`로 한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["컨테이너"] -->|"host.docker.internal"| H["/etc/hosts 항목"] -->|"host-gateway"| IP["호스트 내부 IP"] --> S["호스트의 서비스 9090"]
```
```mermaid
flowchart TD
  D["도커 데스크톱"] --> A["이름 자동 해석"]
  L["리눅스"] --> M["--add-host로 직접 매핑 필요할 수 있음<br/>문서 미확인 부분"]
```

## 예시
- 리눅스 서버에서 Label Studio를 도커로 띄우고 호스트에서 돌리는 ML 백엔드(9090)에 연결할 때 `--add-host host.docker.internal=host-gateway`를 추가해 접속을 시험한다.
- 교육 활용: "컨테이너 안의 localhost는 컨테이너 자신"임을 `curl`로 직접 확인해 보는 네트워크 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `localhost` | 컨테이너 자신 |
| `host.docker.internal` | 호스트를 가리키는 권장 이름 |
| `host-gateway` | `--add-host`에서 호스트 내부 IP로 풀리는 특수 값 |

## 더 읽을거리
- [docker container run 문서](https://docs.docker.com/reference/cli/docker/container/run/) — `--add-host`와 `host-gateway`.
