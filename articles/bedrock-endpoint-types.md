# Bedrock 엔드포인트 종류

> Amazon Bedrock은 API 성격별로 **엔드포인트를 나눠** 제공한다(컨트롤 플레인, 런타임, 에이전트 빌드/런타임, Mantle, FIPS). VPC에 사설로 붙이려면 쓰는 API에 맞는 엔드포인트를 각각 만든다.

## 쉽게 말하면
건물에 정문, 화물 입구, 직원 전용 출입구가 따로 있듯이, Bedrock도 "관리용", "모델 호출용", "에이전트용"으로 문이 나뉜다. 사설 통로를 만들 때도 쓸 문마다 따로 연결해야 한다.

## 자세히
(AWS 문서 "Bedrock VPC interface endpoints" 기준, 2026-12 확인)
- **엔드포인트 접미사와 API 범주**:

| 접미사 | 범주 |
|---|---|
| `bedrock` | 컨트롤 플레인 API(모델 관리 등) |
| `bedrock-runtime` | 런타임 API(모델 호출) |
| `bedrock-mantle` | Mantle API |
| `bedrock-agent` | Agents 빌드 타임 API |
| `bedrock-agent-runtime` | Agents 런타임 API |

- **서비스 이름**: `com.amazonaws.{region}.bedrock`, `...bedrock-runtime`, `...bedrock-mantle`, `...bedrock-agent`, `...bedrock-agent-runtime`, 그리고 FIPS용 `...bedrock-fips`, `...bedrock-runtime-fips`.
- **FIPS**: `bedrock-fips`, `bedrock-runtime-fips`는 us-east-1, us-east-2, us-west-2, ca-central-1, us-gov-east-1, us-gov-west-1에서 제공(문서 기준).
- **가용 영역**: Bedrock과 Agents 엔드포인트는 여러 AZ에서 제공된다.
- **DNS 이름**: 프라이빗 DNS를 켜면 `bedrock.{region}.amazonaws.com`, `bedrock-runtime.{region}.amazonaws.com`, `bedrock-agent.{region}.amazonaws.com`, `bedrock-agent-runtime.{region}.amazonaws.com`, `bedrock-mantle.{region}.api.aws`가 사설로 풀린다([프라이빗 DNS](#private-dns-endpoint)).
- **정책도 엔드포인트별**: 예를 들어 `bedrock:InvokeModel`은 런타임용, `bedrock-mantle:CreateInference`는 Mantle용([엔드포인트 정책](#vpc-endpoint-policy)).
- **실무 구성 예(일반)**: 추론만 하는 서비스는 `bedrock-runtime` 하나, 에이전트를 쓰면 `bedrock-agent-runtime`을 추가, 모델 관리·평가 작업이 VPC 안에서 일어나면 `bedrock`을 추가한다. 필요한 만큼만 만들어 비용·공격면을 줄인다.

## 그림으로 보기
```mermaid
flowchart LR
    V["VPC"] --> E1["bedrock<br/>컨트롤 플레인"]
    V --> E2["bedrock-runtime<br/>모델 호출"]
    V --> E3["bedrock-agent<br/>에이전트 빌드"]
    V --> E4["bedrock-agent-runtime<br/>에이전트 실행"]
    V --> E5["bedrock-mantle"]
    E1 --> B["Amazon Bedrock"]
    E2 --> B
    E3 --> B
    E4 --> B
    E5 --> B
```

## 예시
사내 챗봇은 `com.amazonaws.ap-northeast-2.bedrock-runtime`만 생성해 인터넷 없이 모델을 호출한다. 모델 목록 조회(`list_foundation_models`)는 컨트롤 플레인 API라 `bedrock` 엔드포인트가 따로 필요하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| bedrock | 관리 API(컨트롤 플레인) |
| bedrock-runtime | 추론 호출 |
| bedrock-agent | 에이전트 구성 |
| bedrock-agent-runtime | 에이전트 실행 |
| FIPS 엔드포인트 | FIPS 규정 준수 요건용, 일부 리전만 |

## 더 읽을거리
- [AWS: Bedrock VPC interface endpoints](https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html) — 엔드포인트 표·FIPS 리전(열어서 읽음)
