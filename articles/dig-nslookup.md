# dig와 nslookup

> `dig`와 `nslookup`은 **DNS 서버에 직접 질문을 던져 응답을 눈으로 확인하는 명령줄 도구**다. 도메인이 어떤 IP·레코드로 연결됐는지, TTL이 얼마 남았는지 볼 수 있다.

## 쉽게 말하면
전화번호부 앞에서 "이 이름 번호가 뭐예요?"라고 안내원에게 직접 묻는 일이다. 브라우저는 이 과정을 몰래 하지만, 두 도구는 질문과 답을 그대로 보여 준다. 사이트가 안 열릴 때 "이름 풀이가 문제인가?"를 가려내는 첫 도구다.

## 자세히
- **nslookup** (Microsoft Learn 문서 확인, 2026-10 갱신본): Windows 기본 제공. 두 모드가 있다.
  - 비대화형: `nslookup 이름 [DNS서버]` — 한 번 묻고 끝. 스크립트에 적합.
  - 대화형: 그냥 `nslookup` 입력 → `>` 프롬프트에서 `set type=MX`, `server 1.1.1.1`, `exit` 등.
  - 옵션: `-type=AAAA`(레코드 종류), `-debug`(패킷 정보).
  - 오류 메시지: `Nonexistent domain`(없는 이름), `No records`(이름은 있으나 그 종류 레코드 없음), `timed out`, `Server failure`, `Refused`.
- **dig** (man 페이지 확인): `dig @서버 이름 종류` 형식. 종류 기본값은 A, `@서버`를 빼면 `/etc/resolv.conf`의 서버에 묻는다.
  - `+short`: 답만 한 줄로.
  - `+noall +answer`: Answer 섹션만 출력(레코드·TTL 확인에 편함).
  - `+trace`: 루트 서버부터 위임을 따라 내려가며 각 단계 응답을 보여 줌.
  - 출력은 question·answer·authority·additional 섹션으로 나뉜다.
- **TTL 읽기**: Answer 줄의 숫자(초)가 캐시가 그 레코드를 더 들고 있을 시간이다. 같은 질문을 반복하면 캐시 서버에서 줄어드는 값이 보이고, 권한 서버에 직접 묻는 값이 설정한 원래 TTL이다(일반 지식, 이 글에서 별도 출처로 확인하진 않음).
- 환경: dig는 macOS·Linux 기본 또는 BIND 유틸리티 패키지, Windows엔 기본 없음.

## 그림으로 보기
```mermaid
flowchart LR
  U["내 PC: dig 실행"] --> R["리졸버 (기본 서버)"]
  R -->|"캐시 있음"| A["응답 + 남은 TTL"]
  R -->|"없음"| N["권한 네임서버"]
  N --> A
  A --> U
```
```mermaid
flowchart TD
  P["사이트가 안 열린다"] --> Q["dig 이름 로 조회"]
  Q -->|"NXDOMAIN"| X["레코드 미등록·오타"]
  Q -->|"IP 나옴"| Y["IP가 맞나 확인"]
  Y -->|"틀림"| Z["TTL 만큼 기다리거나 레코드 수정"]
  Y -->|"맞음"| W["서버·방화벽·TLS 점검"]
```

## 예시
```bash
dig example.com +short            # IP만
dig example.com MX +noall +answer # 메일 서버와 TTL
dig @1.1.1.1 example.com A        # 특정 DNS로 질의
dig example.com +trace            # 루트부터 추적
nslookup -type=TXT example.com    # Windows에서 TXT 확인
```
- 도메인을 새 호스팅에 연결한 뒤 `dig @1.1.1.1 www.내도메인.com CNAME +short`로 안내받은 값이 나오는지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| dig | 자세한 섹션별 출력, 스크립트·분석에 강함 |
| nslookup | 간단·Windows 기본, 대화형 모드 |
| ping | IP 도달 여부 확인, DNS 상세는 못 봄 |
| [DNS 레코드 종류](#dns-records-a-cname-mx-txt) | 조회 대상이 되는 레코드 |
| [DNS 전파와 TTL](#dns-propagation-ttl) | 조회 결과가 바뀌는 시점 |

## 더 읽을거리
- [nslookup (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) — 모드·옵션·오류 메시지.
- [dig(1) man page](https://linux.die.net/man/1/dig) — 옵션 전체.
