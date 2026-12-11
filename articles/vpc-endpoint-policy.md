# VPC 엔드포인트 정책

> VPC 인터페이스 엔드포인트에 붙이는 **IAM 리소스 정책**. 그 엔드포인트를 통해 **어떤 주체가, 어떤 동작을, 어떤 자원에** 할 수 있는지 제한한다. 기본 정책은 전부 허용이다.

## 쉽게 말하면
회사 건물에 전용 출입구(엔드포인트)를 만들어도 기본은 누구나 어디든 들어갈 수 있다. 출입구에 "이 사람은 이 층까지만, 이 일만"이라고 적은 출입 규칙(엔드포인트 정책)을 달아야 통제가 된다.

## 자세히
(AWS 문서 "Use interface VPC endpoints (AWS PrivateLink) with Amazon Bedrock" 기준, 2026-12 확인)
- **기본값**: 기본 엔드포인트 정책은 엔드포인트를 통한 Bedrock 접근을 **전부 허용**한다. VPC에서 허용 범위를 줄이려면 **사용자 지정 엔드포인트 정책**을 붙인다.
- **정책이 지정하는 것**: ① 동작을 수행할 수 있는 **주체**(AWS 계정, IAM 사용자·역할) ② 수행할 수 있는 **동작** ③ 동작 대상 **자원**.
- **예시(문서)**: `Principal: "*"`, `Effect: Allow`, `Action: ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"]`, `Resource: "*"` — 모든 주체가 모든 자원에 대해 모델 호출 동작만 허용. Bedrock Mantle용은 `bedrock-mantle:CreateInference`.
- **강화 방법(일반 권고)**: `Principal`을 특정 계정·역할로 좁히고, `Resource`를 특정 모델 ARN으로 제한, 관리·학습 동작은 제외. 문서 예시는 예시일 뿐 `*`를 그대로 쓰면 범위가 넓다.
- **역할**: 엔드포인트 정책은 IAM 정책과 **함께** 평가되는 추가 방어선이다(PrivateLink 문서 참조). 엔드포인트가 막으면 IAM이 허용해도 이 경로로는 안 된다(일반적 동작 설명).
- **적용 범위**: 엔드포인트별(`bedrock`, `bedrock-runtime`, `bedrock-agent` 등)로 정책이 따로이므로 서비스 종류마다 설정한다([엔드포인트 종류](#bedrock-endpoint-types)).

## 그림으로 보기
```mermaid
flowchart LR
    V["VPC 안 애플리케이션"] --> E["인터페이스 엔드포인트"]
    E --> P{"엔드포인트 정책<br/>주체·동작·자원"}
    P -->|허용| B["Amazon Bedrock"]
    P -->|거부| X["차단"]
```

## 예시
```json
{
  "Statement": [{
    "Principal": {"AWS": "arn:aws:iam::111122223333:role/app-inference"},
    "Effect": "Allow",
    "Action": ["bedrock:InvokeModel"],
    "Resource": "arn:aws:bedrock:us-east-1::foundation-model/지정모델"
  }]
}
```
(위 JSON은 문서 예시를 좁힌 개념 예시이며 값은 자리표시자다.) 추론 서버 역할만, 승인된 모델 하나만 호출하도록 제한한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 엔드포인트 정책 | 엔드포인트를 통과하는 요청을 제한 |
| IAM 정책 | 주체(사용자·역할)에 붙는 권한 |
| 보안 그룹 | 네트워크 수준 접근 제어 |
| [프라이빗 DNS](#private-dns-endpoint) | 어떤 주소가 엔드포인트로 가는지 |

## 더 읽을거리
- [AWS: Bedrock VPC interface endpoints](https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html) — 엔드포인트 정책 절(열어서 읽음)
