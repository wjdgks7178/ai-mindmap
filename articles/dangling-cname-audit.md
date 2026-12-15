# 떠 있는 CNAME 점검

> **떠 있는(dangling) CNAME**은 이미 삭제된 서비스(호스팅·스토리지 등)를 계속 가리키는 DNS 별칭 레코드다. **DNS 레코드 목록과 실제 서비스 목록을 정기적으로 대조**해 이런 레코드를 찾아 지우는 일이 점검이다.

## 쉽게 말하면
이사 간 가게의 간판 안내판이 아직 옛 주소 골목에 붙어 있는 상황이다. 그 빈 가게 자리에 다른 사람이 들어와 가짜 가게를 열면, 안내판을 믿은 손님이 모두 그리로 간다. 안내판(CNAME)을 주기적으로 돌며 "이 가게 아직 있나?" 확인하는 것이 점검이다.

## 자세히
(Microsoft Learn "Prevent dangling DNS entries and avoid subdomain takeover", 2026-07 갱신본 확인)
- **발생 과정**: ① `greatapp.contoso.com`을 `app-xxx.azurewebsites.net`에 CNAME으로 연결 → ② 리소스를 삭제했는데 CNAME은 남음 → ③ 공격자가 같은 이름의 리소스를 만들어 그 서브도메인 트래픽을 받음. CNAME이 특히 취약하다.
- **피해**: 서브도메인 콘텐츠 통제 상실, 상위 도메인 쿠키 수집(해당 서브도메인은 `*.도메인` 범위 쿠키에 접근 가능), 피싱, 탈취한 서브도메인으로 유효한 SSL 인증서 발급(자물쇠가 안전을 보장하지 않음), MX가 걸려 있으면 메일 수신까지.
- **점검 방법**
  1. DNS 존의 CNAME을 전부 뽑는다(`*.azurewebsites.net` 같은 외부 서비스 도메인을 가리키는 것 위주).
  2. 각 대상이 **존재하는지, 우리 소유인지** 확인한다.
  3. 서비스 카탈로그(FQDN·담당자 목록)를 자산 목록에서 주기적으로 내보내 대조한다.
  4. Microsoft는 PowerShell 도구 `Get-DanglingDnsRecords`와 Defender for App Service의 탐지를 제공한다(Azure 한정).
- **발견 후**: 레코드를 지우거나 우리 소유 리소스로 다시 연결 → 코드의 옛 서브도메인 참조 수정 → 탈취 흔적 조사(OAuth 비밀 등이 보내졌는지) → **왜 지워지지 않았는지** 원인 파악.
- **예방 보조**: Azure DNS 별칭(alias) 레코드는 리소스와 레코드 수명을 묶어 준다(Front Door, Traffic Manager, CDN, 공용 IP로 한정). App Service의 `asuid.<서브도메인>` TXT 레코드는 다른 구독이 그 도메인을 검증·탈취하지 못하게 한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["DNS 존의 CNAME 전부 추출"] --> B["대상 이름 조회"]
  B -->|"NXDOMAIN 또는 빈 서비스 페이지"| C["떠 있음 의심"]
  B -->|"정상 응답"| D["서비스 목록에 있나?"]
  D -->|"없음/모르는 소유자"| C
  D -->|"있음"| E["통과"]
  C --> F["레코드 삭제 또는 재연결"]
  F --> G["원인 기록·재발 방지"]
```
```mermaid
sequenceDiagram
  participant O as 운영자
  participant D as DNS
  participant X as 공격자
  O->>D: CNAME app → svc.host.net
  O->>O: svc 삭제 (CNAME은 방치)
  X->>X: 같은 이름 svc 생성
  D-->>X: app 트래픽이 공격자에게
```

## 예시
```bash
dig sub.example.com CNAME +short   # 대상 이름 확인
dig target.azurewebsites.net +short # 아무것도 없으면 의심
```
- 바이브코딩으로 만든 데모 사이트를 여러 번 만들고 지웠다면, 도메인 관리 화면에서 `demo1`, `test` 같은 서브도메인 CNAME 중 대상 서비스가 없는 것부터 지운다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 떠 있는 CNAME 점검 | 탈취 **전에** 찾는 예방 활동 |
| [서브도메인 탈취](#subdomain-takeover) | 점검을 놓쳤을 때 벌어지는 공격 |
| [DNS 레코드 종류](#dns-records-a-cname-mx-txt) | CNAME이 별칭이라 이런 문제가 생김 |

## 더 읽을거리
- [Prevent dangling DNS entries (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover) — 발생 과정·점검·예방.
