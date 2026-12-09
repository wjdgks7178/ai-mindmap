# 깨지는 변경과 SemVer

> 데이터 계약에서 **깨지는 변경(breaking change)** 은 소비자가 의존하던 보장을 어기는 변경(열 삭제 등)이고, **SemVer(MAJOR.MINOR.PATCH)** 는 그런 변경을 메이저 버전 숫자로 미리 알리는 버전 규칙이다.

## 쉽게 말하면
편의점 도시락 포장이 바뀌어도 맛과 구성이 같으면 "리뉴얼"이지만, 밥 대신 면을 넣으면 "다른 상품"이다. 버전 번호의 맨 앞자리가 바뀌면 "열어 보기 전에 확인하세요"라는 신호다.

## 자세히
(SemVer 공식 사이트와 datacontract-cli의 버전 비교 페이지를 직접 읽었다. 열 삭제가 깨지는 변경인지의 구체 규칙표는 CLI 페이지에서 확인하지 못했다.)
- **SemVer 규칙**: 형식은 MAJOR.MINOR.PATCH. 호환되지 않는 변경은 MAJOR, 하위 호환 기능 추가는 MINOR, 하위 호환 버그 수정은 PATCH를 올린다. 공개 API의 일부 기능을 폐기 예정으로 표시할 때도 MINOR를 올린다. `0.y.z`는 초기 개발용이라 언제든 바뀔 수 있고 `1.0.0`부터 공개 API가 정해진다. 공개된 버전의 내용은 바꾸지 않고 수정은 새 버전으로 낸다. `1.0.0-alpha.1`처럼 하이픈 뒤 식별자는 사전 배포 표시다. 데이터 계약의 `version` 필드에 같은 방식을 쓰는 것은 일반적인 관행이며(해석), ODCS 문서는 `version`의 형식을 정하지 않는다.
- **`datacontract breaking`의 판정**: 두 계약 버전을 비교해 항목별 심각도를 매긴다. `ERROR`는 선택한 관점에서 깨지는 변경이며 종료 코드 1, `WARNING`은 깨질 수 있어 검토가 필요(종료 코드 0), `INFO`는 깨지지 않는 변경(종료 코드 0). 상세 항목 중 `ERROR`가 하나라도 있어야 깨지는 변경으로 본다.
- **관점(perspective)**: `consumer`(기본)는 소비자 기대가 깨지는지, `producer`는 다음 계약 시험이 실패하는지를 본다. 같은 변경도 관점에 따라 판정이 다를 수 있다. 출력은 `summary`·`entries`·`perspective`·`is_breaking`을 담는다.
- **운영 팁(일반 원칙)**: 열 삭제·이름 변경·자료형 변경·필수화는 소비자를 깨는 후보다. 먼저 폐기 예정 표시 후 유예 기간을 두고 메이저 버전을 올린다. 변경 통보는 [데이터 계약 변경 통보](#data-contract-notification)와 연결한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["계약 변경"] --> Q{"소비자 보장을<br/>깨는가?"}
  Q -->|"예"| M["MAJOR 올림 + 통보"]
  Q -->|"아니오, 기능 추가"| N["MINOR 올림"]
  Q -->|"아니오, 버그 수정"| P["PATCH 올림"]
```
```mermaid
flowchart LR
  V1["v1.odcs.yaml"] --> B["datacontract breaking"]
  V2["v2.odcs.yaml"] --> B
  B --> E["ERROR → 종료 코드 1"]
  B --> W["WARNING·INFO → 종료 코드 0"]
```

## 예시
- `customer_phone` 열 삭제 → 메이저 `2.0.0`으로 올리고 CI의 `breaking`이 실패해 배포를 멈춘다.
- 새 열 `nickname` 추가(선택) → 보통 하위 호환이므로 `1.3.0`.
- 교육 소재: 변경 10건을 주고 MAJOR/MINOR/PATCH로 분류해 보기. 애매한 사례(열 이름 변경)를 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 깨지는 변경 | 소비자 보장을 어김 |
| 호환 변경 | 열 추가 등 기존 사용에 영향 없음 |
| [데이터 계약](#data-contract) | 변경 규칙이 적용되는 대상 |
| [계약 CI 테스트](#contract-ci-testing) | 변경을 배포 전에 자동으로 걸러냄 |

## 더 읽을거리
- [Semantic Versioning 2.0.0](https://semver.org/) — 버전 규칙(직접 읽음).
- [datacontract CLI: Compare contract versions](https://cli.datacontract.com/compare-contract-versions) — breaking 심각도와 관점(직접 읽음).
