# 도커 내부 네트워크

> `docker network create --internal`로 만든 네트워크는 **그 안의 컨테이너끼리만 통신**하고 바깥으로 나가는 길(기본 경로)이 없다. 자체 호스팅 도구의 외부 송신을 막는 간단한 방법이다. 단 게이트웨이 IP와 호스트 쪽 접근은 예외다.

## 쉽게 말하면
창문과 외부 전화선이 없는 회의실이다. 방 안 사람끼리는 이야기할 수 있지만 밖과는 연락이 안 된다. 다만 문 옆 안내 데스크(게이트웨이)에는 말을 걸 수 있고, 건물 관리자(호스트)는 방에 들어올 수 있다.

## 자세히
(Docker 공식 문서 `network create` 레퍼런스와 bridge 드라이버 페이지를 직접 열어 확인.)
- `--internal` 옵션 설명은 "네트워크 외부 접근 제한". 내부 네트워크의 컨테이너는 서로는 닿지만 **다른 네트워크에는 닿지 않는다**. 기본 경로가 설정되지 않고 방화벽 규칙이 다른 네트워크와의 트래픽을 막기 때문이다.
- **예외**: 컨테이너는 여전히 **게이트웨이 IP에는 접근**할 수 있고, 호스트는 컨테이너 IP에 직접 접근할 수 있다. 따라서 호스트 서비스를 게이트웨이 주소에 열어 두면 컨테이너에서 보일 수 있다.
- **기본 브리지 vs 사용자 정의 브리지**: 기본 `bridge`는 문서가 "운영에는 권장하지 않는다"고 하며 컨테이너끼리 IP로만 접근한다(`--link` 제외). 사용자 정의 네트워크는 컨테이너 이름으로 서로를 찾는다.
- **일반 브리지의 외부 접근**: `enable_ip_masquerade`(기본 `true`) 때문에 컨테이너가 외부로 나갈 수 있고 외부에는 호스트 IP로 보인다. 격리하려면 `--internal`을 쓰거나 이 옵션을 꺼야 한다. (후자는 문서 목록에서 확인한 옵션 이름이고, 이 옵션만으로 충분한지는 직접 시험해 보지 않았다.)
- **포트 공개**: 같은 사용자 정의 네트워크 안에선 모든 포트가 서로 열려 있다. 다른 네트워크·호스트에서 접속하려면 `--publish`로 공개해야 하는데, 호스트 주소를 안 적으면 모든 IPv4·IPv6 주소에 바인딩된다.
- 라벨링 도구 구성(제안): 라벨링 서버와 DB를 `--internal` 네트워크에 두고, 사내 사용자 접속용 **리버스 프록시**만 내부 네트워크와 일반 네트워크 양쪽에 연결한다(`docker network connect`). 프록시를 사내 IP에만 바인딩한다([라벨링 도구 네트워크 격리](#labeling-tool-network-isolation)).

## 그림으로 보기
```mermaid
flowchart LR
  U["사내 사용자"] --> RP["리버스 프록시<br/>두 네트워크에 연결"]
  subgraph IN["internal 네트워크"]
    RP --> LS["라벨링 서버"]
    LS --> DB["DB"]
  end
  LS -.->|"기본 경로 없음"| NET["외부 인터넷"]
```
```mermaid
flowchart TD
  A["일반 bridge"] --> A1["마스커레이딩으로 외부 접근 가능"]
  B["internal 네트워크"] --> B1["외부 접근 제한"]
  B --> B2["게이트웨이 IP·호스트는 예외"]
```

## 예시
```console
$ docker network create --internal labeling-net
$ docker run -d --name ls --network labeling-net heartexlabs/label-studio
$ docker network connect bridge nginx-proxy   # 프록시만 외부 접점
```
- 위 이름·이미지는 예시이며 실제 이미지·옵션은 배포 문서를 확인한다. 컨테이너 안에서 `ping`·`curl`로 외부가 막혔는지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `--internal` 네트워크 | 컨테이너의 외부 송신 차단(게이트웨이·호스트 예외) |
| 일반 사용자 정의 bridge | 이름 해석은 되지만 마스커레이딩으로 외부 접근 가능 |
| [외부 송신 기본 차단](#egress-default-deny) | 같은 원칙의 일반형. 도커에선 `--internal`이 한 구현 |

## 더 읽을거리
- [docker network create (Docker Docs)](https://docs.docker.com/reference/cli/docker/network/create/) — `--internal` 설명과 기본 브리지 옵션.
- [Bridge network driver (Docker Docs)](https://docs.docker.com/engine/network/drivers/bridge/) — 기본 vs 사용자 정의, 마스커레이딩, 포트 공개.
