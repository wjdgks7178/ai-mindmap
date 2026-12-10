# 프라이빗 엔드포인트

> 프라이빗 엔드포인트는 **AI 모델 API를 인터넷을 거치지 않고 회사의 가상 네트워크(VPC) 안에서 사설 연결로 호출하게 해 주는 접속 지점**이다. AWS에서는 PrivateLink 기반 인터페이스 VPC 엔드포인트가 이에 해당한다.

## 쉽게 말하면
회사 건물 안에 외부 업체 전용 사내 전화선을 끌어온 것이다. 직원은 외부 공중 전화망(인터넷)을 쓰지 않고 내선으로만 그 업체에 연결되므로 도청·무단 접속 위험이 줄고, 누가 어느 번호로만 걸 수 있는지도 통제할 수 있다.

## 자세히
(AWS "Use interface VPC endpoints (AWS PrivateLink) to create a private connection between your VPC and Amazon Bedrock" 직접 확인, 2026-12-10. 다른 클라우드도 비슷한 개념의 사설 연결을 제공한다.)
- **효과**: VPC 안에서 Bedrock을 마치 VPC 안의 서비스처럼 접근한다. **인터넷 게이트웨이·NAT·VPN·Direct Connect 없이** 가능하고 인스턴스에 공인 IP가 필요 없다. 활성화한 서브넷마다 엔드포인트 네트워크 인터페이스가 생성돼 진입점이 된다.
- **엔드포인트 종류(서비스 접미사)**: `bedrock`(컨트롤 플레인), `bedrock-runtime`(런타임 호출), `bedrock-mantle`, `bedrock-agent`(에이전트 빌드), `bedrock-agent-runtime`(에이전트 런타임). FIPS용 `bedrock-fips`, `bedrock-runtime-fips`는 일부 리전(us-east-1/2, us-west-2, ca-central-1, GovCloud)에서만 제공된다.
- **프라이빗 DNS**: 켜면 기본 리전 DNS 이름(`bedrock-runtime.<region>.amazonaws.com`)이 사설 경로로 풀려 **코드 변경이 필요 없다**. 끄면 코드에서 엔드포인트 URL을 직접 지정해야 한다.
- **엔드포인트 정책(IAM 리소스)**: 기본 정책은 전체 접근 허용. 사용자 지정 정책으로 **누가(주체) 어떤 동작을 어떤 자원에** 할 수 있는지 제한한다. 예: `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`만 허용해 모델 관리 동작은 막는다.
- **언제 필요한가**: 규제·보안상 AI 호출 트래픽을 공용 인터넷에 내보내지 못하거나, 사내망에서만 접속하게 하고 싶을 때. 자체 호스팅(셀프호스트)과 달리 **모델은 클라우드가 운영**하고 **네트워크 경로만 사설화**하는 중간 선택지다.
- 주의: 사설 연결은 전송 경로 보호일 뿐 데이터 보존·학습 사용 정책은 별도로 확인해야 한다([데이터 거주](#data-residency), [제로 데이터 보존](#zero-data-retention)).

## 그림으로 보기
```mermaid
flowchart LR
  subgraph V["회사 VPC"]
    A["앱 서버<br/>공인 IP 없음"] --> E["인터페이스 엔드포인트<br/>PrivateLink"]
  end
  E --> M["클라우드 모델 서비스<br/>Bedrock"]
  A -. "인터넷 경로 없음" .-> I["공용 인터넷"]
```
```mermaid
flowchart TD
  P["엔드포인트 정책"] --> P1["주체: 허용된 역할만"]
  P --> P2["동작: InvokeModel만"]
  P --> P3["자원: 지정 모델만"]
```

## 예시
- 금융사 내부 챗봇: 앱 서버를 사설 서브넷에 두고 `bedrock-runtime` 엔드포인트로만 호출, 엔드포인트 정책으로 InvokeModel만 허용.
- 교육 실습: 퍼블릭 호출과 사설 엔드포인트 호출의 경로 차이를 그림으로 그려 보고, 어떤 위협이 줄었는지 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프라이빗 엔드포인트 | 클라우드 모델을 사설 경로로 호출(운영은 클라우드) |
| 셀프호스트 | 모델 자체를 내 인프라에서 운영 |
| 공개 API | 인터넷으로 호출, 설정 간단 |
| VPN | 사내망과 클라우드망 연결, 서비스별 사설 접근과는 다른 계층 |

## 더 읽을거리
- [Bedrock와 VPC 인터페이스 엔드포인트 (AWS 문서)](https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html) — 서비스 이름·프라이빗 DNS·엔드포인트 정책, 직접 읽음.
