# 백업 가능 플래그 (BE·BS)

> WebAuthn 인증기 데이터의 **BE(백업 가능)** 는 크리덴셜을 여러 기기로 백업·동기화할 수 있는 종류인지를 **생성 때 영구히** 표시하고, **BS(백업 상태)** 는 지금 백업돼 있는지를 나타내며 바뀔 수 있다.

## 쉽게 말하면
열쇠 복사가 허용되는 종류인지(BE)는 처음 만들 때 정해지고, 지금 복사본이 실제로 있는지(BS)는 시간이 지나며 바뀐다.

## 자세히
(W3C WebAuthn Level 3 정의 부분을 직접 읽었다. 플래그 표와 허용 조합(§6.1.3)은 읽지 못했다.)
- **Backup Eligibility**: 백업 가능한 크리덴셜 소스는 **multi-device credential**, 아닌 것은 single-device credential. 가능 여부는 생성 때 정해지며 해당 크리덴셜 소스에 대해 **영구적**이다.
- **Backup State**: 인증기 데이터 flags로 신호되며 **시간이 지나며 바뀔 수 있다**. 다기기 크리덴셜의 현재 상태를 반영한다.
- RP 저장 권장 항목: `backupEligible`(크리덴셜 생성 때 BE 값), `backupState`(해당 크리덴셜을 쓴 모든 의식에서 가장 최근의 BS 값).
- 비트 위치(검색 결과, 2차 출처): BE는 flags 바이트의 3번 비트(0x08), BS는 4번(0x10).
- 해석(2차 출처, 확인 필요): BE=1,BS=1이면 동기 패스키, BE=0,BS=0이면 기기 결합. BE=0,BS=1은 무효로 본다는 설명이 있으나 W3C 본문에서 확인하지 못했다.
- 논란: 일부 플랫폼 구현이 단일 기기 크리덴셜에도 BE=1을 쓴다는 개발자 포럼 글이 있다(2차 출처).

## 그림으로 보기
```mermaid
flowchart TD
  C["크리덴셜 생성"] --> E{"BE: 백업 가능?"}
  E -->|0| S["single-device"]
  E -->|1| M["multi-device"]
  M --> B{"BS: 지금 백업됨?"}
```

## 예시
RP가 `backupEligible`과 `backupState`를 저장해 보안 정책(고위험 계정은 기기 결합만 허용 등)에 활용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BE | 종류(영구) |
| BS | 현재 상태(변동) |

## 더 읽을거리
- [W3C: Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/) — 앞부분(정의·크리덴셜 레코드)만 직접 읽음. § 6.1.3(백업 상태)은 읽지 못함.
- [passkeys.dev: Terms](https://passkeys.dev/docs/reference/terms/) — 동기·기기 결합 정의.
