# 이전 전 TTL 낮추기

> 호스팅·서버를 옮기기 **며칠 전에 DNS 레코드의 TTL을 미리 짧게** 바꿔 두는 절차다. 캐시에 남은 옛 주소가 빨리 사라져서, 전환 당일 접속자가 옛 서버로 가는 시간이 줄어든다.

## 쉽게 말하면
이사 전에 "곧 이사하니 다음 주부터 새 주소로 보내 주세요"라고 우편물 보관 기간을 줄여 두는 일이다. 이사 당일 급하게 안내하면 이미 옛 주소로 나간 우편물이 한참 돌아다닌다. 미리 줄여 두면 당일엔 빠르게 바뀐다.

## 자세히
- **TTL**은 리졸버가 레코드를 캐시하는 시간(초)이다. 길면 조회가 빠르지만 변경이 늦게 퍼진다. Cloudflare 문서: DNS 전용 레코드는 Auto가 300초, 설정 가능 범위는 최소 60초(Enterprise 30초)~최대 1일.
- **핵심 순서** (검색으로 확인한 여러 가이드의 공통점):
  1. 전환 24~72시간 전에 TTL을 낮춘다(300초가 흔한 값).
  2. **이전 TTL만큼 기다린다**(예: 86,400초였다면 24시간+여유). 이미 캐시된 사본은 옛 TTL로 만료되기 때문이다.
  3. 공개 리졸버에 조회해 새 TTL이 보이는지 확인한다(Akamai 가이드).
  4. 레코드를 새 주소로 바꾸고 동작을 확인한다.
  5. 안정되면 TTL을 원래대로 올린다.
- **주의**: TTL을 낮춘다고 이미 캐시된 사본이 줄지는 않는다. TTL이 낮아졌다고 옛 서버를 바로 끄면 안 된다(NameSilo). 네임서버 변경은 별도 규칙(NS·DS TTL)이라 더 오래 걸릴 수 있다. 한 번도 조회된 적 없는 새 이름이면 기다릴 옛 TTL이 없다.
- 낮은 TTL은 조회가 늘어 약간의 비용·지연을 만들므로 영구 설정으로는 잘 쓰지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  A["D-3: TTL 86400→300"] --> B["옛 TTL만큼 대기"]
  B --> C["dig로 새 TTL 확인"]
  C --> D["D-day: 레코드를 새 IP로"]
  D --> E["검증 후 옛 서버 종료"]
  E --> F["TTL 원복"]
```
```mermaid
sequenceDiagram
  participant O as 운영자
  participant R as 리졸버 캐시
  O->>R: (전) TTL 300으로 변경
  Note over R: 옛 사본은 기존 TTL 끝까지 유지
  O->>R: (전환) 새 IP 등록
  R-->>R: 300초 후 새 값 조회
```

## 예시
```bash
dig example.com A +noall +answer   # 숫자 TTL이 300 이하로 보이면 준비 완료
```
- 바이브코딩으로 만든 사이트를 Vercel에서 다른 호스팅으로 옮길 때: 전날 TTL을 300으로 → 다음 날 A/CNAME 교체 → 확인 후 옛 배포 삭제.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TTL 낮추기 | 전환 **전에** 미리. 전환 후에 낮추면 효과 없음 |
| [DNS 전파와 TTL](#dns-propagation-ttl) | 전파는 캐시 만료의 결과일 뿐, 실제 "전파"는 없다 |
| [dig와 nslookup](#dig-nslookup) | TTL 확인 도구 |

## 더 읽을거리
- [Cloudflare: TTL](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/) — 기본값·최소·최대.
- [Akamai: Lower your DNS TTL](https://techdocs.akamai.com/delivery-mgr/docs/lower-your-dns-time-to-live-ttl) — 낮춘 뒤 확인 절차.
- [NameSilo: When should I lower DNS TTL](https://www.namesilo.com/questions/dns-and-email/when-should-i-lower-dns-ttl-before-a-planned-migration) — 시점과 주의.
