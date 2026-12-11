# 프라이빗 DNS

> 인터페이스 엔드포인트를 만들 때 **프라이빗 DNS 이름을 켜면** 기본 지역 서비스 주소(`bedrock-runtime.<region>.amazonaws.com`)가 VPC 안에서 사설 엔드포인트로 풀려, **코드 변경 없이** 사설 경로로 호출된다.

## 쉽게 말하면
회사 안에서 "택배실"이라고 부르면 자동으로 사내 전용 택배실로 연결해 주는 내선 전화번호부와 같다. 외부 주소로 전화하는 것처럼 똑같이 걸어도, 사내 교환기가 알아서 사설 회선으로 돌려 준다.

## 자세히
(AWS 문서 "Bedrock VPC interface endpoints" 기준)
- **설정**: 엔드포인트를 만들 때 VPC 콘솔에서 **Enable Private DNS Name**을 선택한다.
- **켠 경우**: 기본 지역 DNS 이름으로 API 요청을 보내면 VPC 안에서 자동으로 엔드포인트를 거친다. **코드 변경이 필요 없다.** 이름 형식 예: `bedrock.{region}.amazonaws.com`, `bedrock-runtime.{region}.amazonaws.com`, `bedrock-agent.{region}.amazonaws.com`, `bedrock-agent-runtime.{region}.amazonaws.com`, Mantle은 `bedrock-mantle.{region}.api.aws`.
- **끈 경우**: API 호출에 **VPC 엔드포인트 URL을 명시**해야 한다.
  - CLI: `--endpoint-url https://{vpce-id}.bedrock-runtime.{region}.vpce.amazonaws.com`
  - boto3: `boto3.client("bedrock-runtime", region_name="us-east-1", endpoint_url="https://{vpce-id}.bedrock-runtime.us-east-1.vpce.amazonaws.com")` — Lambda 등 AWS SDK를 쓰는 어떤 애플리케이션에도 적용.
  - `vpce-id`는 VPC 콘솔 Endpoints에서 확인.
- **무엇이 사설이 되나**: PrivateLink 덕분에 인터넷 게이트웨이·NAT·VPN·Direct Connect 없이, 인스턴스에 공인 IP가 없어도 Bedrock에 접근한다. 엔드포인트가 서브넷마다 요청자 관리형 네트워크 인터페이스(ENI)를 만든다.
- **주의(일반)**: 프라이빗 DNS는 해당 VPC 안에서만 효과가 있으며, 엔드포인트를 만들지 않은 지역·서비스 이름은 여전히 공용 경로로 간다. VPC에서 DNS 호스트 이름·DNS 확인이 켜져 있어야 한다(PrivateLink 일반 요건 — 이 글에서 문서로 재확인 안 함).
- 엔드포인트 접근 제한은 [엔드포인트 정책](#vpc-endpoint-policy).

## 그림으로 보기
```mermaid
flowchart TB
    subgraph ON["프라이빗 DNS 켬"]
      A1["앱: bedrock-runtime.region.amazonaws.com"] --> A2["VPC DNS → 엔드포인트 ENI"] --> A3["Bedrock"]
    end
    subgraph OFF["프라이빗 DNS 끔"]
      B1["앱: endpoint_url=vpce 주소 명시"] --> B3["Bedrock"]
    end
```

## 예시
```python
import boto3
client = boto3.client("bedrock-runtime", region_name="us-east-1")  # 프라이빗 DNS면 이대로 사설 경로
```
프라이빗 DNS를 끈 환경이라면 같은 코드에 `endpoint_url=...vpce...`를 추가해야 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프라이빗 DNS | 기본 주소가 사설 경로로 풀림(코드 변경 없음) |
| 엔드포인트 URL 지정 | 코드에서 주소를 직접 지정 |
| [VPC 엔드포인트 정책](#vpc-endpoint-policy) | 접근 허용 범위 제한 |
| 퍼블릭 엔드포인트 | 인터넷 경로 |

## 더 읽을거리
- [AWS: Bedrock VPC interface endpoints](https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html) — 프라이빗 DNS와 연결 방법(열어서 읽음)
