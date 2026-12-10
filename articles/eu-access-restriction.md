# EU 사용자 접근 제한

> 게이트된 데이터셋은 **`extra_gated_eu_disallowed: true`** 로 EU 국가 사용자의 접근을 제한할 수 있다. 데이터셋 라이선스·약관이 EU 배포를 금지할 때 쓰며 위치는 IP로 판별한다.

## 쉽게 말하면
특정 국가에는 판매할 수 없는 상품에 국가 제한 스티커를 붙이는 것이다.

## 자세히
(Hugging Face 문서 직접 확인.)
```yaml
license: mit
gated: true
extra_gated_eu_disallowed: true
```
- **이미 gated일 때만** 동작한다(`gated: false`이거나 속성이 없으면 적용 안 됨).
- 사용자 위치는 **IP 주소**로 식별한다. IP 기반이라 VPN 등으로 부정확할 수 있다(일반 지식).
- 법적 판단은 별도다: 이 옵션은 접근 통제 도구일 뿐 라이선스 준수 자체를 보증하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 IP"] --> E{"EU 국가?"}
  E -->|예| X["접근 제한"]
  E -->|아니오| N["일반 절차"]
```

## 예시
라이선스상 EU 배포가 금지된 데이터는 이 옵션과 법무 검토를 병행.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| EU 제한 | IP 기반 지역 제한 |
| 라이선스 | 법적 조건 |

## 더 읽을거리
- [Hugging Face Hub: Gated datasets](https://huggingface.co/docs/hub/datasets-gated) — 직접 읽음.
