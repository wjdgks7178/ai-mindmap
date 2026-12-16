# DNS 전환 체크리스트

> 서비스를 새 서버·호스팅으로 옮기며 도메인이 가리키는 주소(DNS 레코드)를 바꾸는 **전환(cutover) 전·중·후 순서표**. 핵심은 TTL을 미리 낮추고, 확인한 뒤 다시 올리는 것이다.

## 쉽게 말하면
이사 갈 때 우체국에 주소 변경을 신고해도 한동안 옛집으로 우편이 간다. 우편물 정보가 여기저기 "기억(캐시)"돼 있기 때문이다. 이 기억 유효기간(TTL)을 이사 전에 짧게 줄여 두면 이사 당일 새 주소로 빨리 바뀐다.

## 자세히
**근거**(열람 2026-12):
- **AWS Route 53 문서**: TTL은 재귀 DNS 리졸버가 레코드를 캐시하는 시간(초). **긴 TTL**(예: 172800초=2일)은 질의 수를 줄여 지연과 요금을 낮추지만 **변경이 반영되는 데 오래 걸린다**. 이미 쓰는 도메인을 바꿀 때는 **먼저 짧은 값(예: 300초)**으로 설정하고 새 설정이 맞는지 확인한 뒤 **값을 다시 올리라**고 한다.
- **Cloudflare 문서**: 프록시된 레코드의 TTL은 Auto(300초 고정). DNS 전용 레코드는 60초(Enterprise는 30초)~1일 범위. 로컬 DNS 캐시가 5분보다 오래 걸릴 수 있다고 덧붙인다.

**체크리스트(위 원칙에서 구성한 제안)**
- **전환 며칠 전**: ① 현재 TTL 확인(기존 TTL만큼 기다려야 캐시가 줄어듦) ② TTL을 300초 정도로 인하(원래 TTL 이상 전에) ③ 새 환경 준비·검증(호스트 파일·임시 주소로 접속 시험) ④ 인증서(HTTPS)·메일 레코드(MX/SPF) 점검 ⑤ 롤백 계획과 옛 값 기록
- **전환 중**: ⑥ 레코드 변경 ⑦ `dig`/`nslookup`으로 여러 리졸버에서 새 값 확인 ⑧ 양쪽 환경 동시 운영 유지(옛 서버 끄지 않기) ⑨ 오류·트래픽 모니터링
- **전환 후**: ⑩ 새 환경 정상 확인 ⑪ TTL을 원래 값으로 상향 ⑫ 옛 환경 종료는 충분히 기다린 뒤 ⑬ 변경 기록
- 주의: 일부 리졸버는 TTL을 무시하거나 오래 보관할 수 있어 즉시 100% 전환을 가정하지 않는다(일반 경험).

## 그림으로 보기
```mermaid
flowchart LR
  A["TTL 인하<br/>예: 300초"] --> B["원래 TTL 만큼 대기"]
  B --> C["레코드 변경"]
  C --> D["여러 리졸버에서 확인"]
  D --> E["정상이면 TTL 상향"]
  C -.->|"문제 시"| R["옛 값으로 롤백"]
```
```mermaid
flowchart TD
  L["긴 TTL"] --> S["요금·지연 ↓, 변경 반영 느림"]
  Sh["짧은 TTL"] --> F["변경 빠름, 질의 ↑"]
```

## 예시
```bash
dig +noall +answer example.com @8.8.8.8
dig +noall +answer example.com @1.1.1.1
```
- 바이브코딩: 사이트를 Vercel에서 다른 호스팅으로 옮길 때 전날 TTL부터 낮추기.
- 교육 활용: 이사 주소 변경 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TTL | 캐시 유효기간 |
| 전파(propagation) | 변경이 전 세계 캐시에 퍼지는 현상 |
| [이전 전 TTL 낮추기](#ttl-lowering-before-migration) | 체크리스트의 첫 단계 |
| 롤백 | 옛 값으로 되돌리기 |

## 더 읽을거리
- [Route 53: Values for simple records — TTL](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-values-basic.html) — TTL 선택 가이드.
- [Cloudflare DNS: TTL](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/) — 범위와 Auto TTL.
