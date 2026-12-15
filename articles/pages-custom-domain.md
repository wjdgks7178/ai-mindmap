# Pages 사용자 지정 도메인

> GitHub Pages 사이트를 `username.github.io` 대신 **내 도메인**(`example.com`, `blog.example.com`)으로 접속되게 연결하는 절차다. GitHub 설정과 DNS 레코드를 둘 다 맞춰야 한다.

## 쉽게 말하면
우체국에 "이 집 주소로 온 편지는 내 새 이름으로 받겠습니다"를 신고(GitHub 설정)하고, 전화번호부(DNS)에도 새 이름을 올리는 두 단계다. 하나만 하면 연결이 안 되거나 남이 가로챌 수 있다.

## 자세히
(GitHub Docs "Managing a custom domain for your GitHub Pages site" 확인)
1. **GitHub에 도메인 추가**: 저장소 **Settings → Pages → Custom domain**에 입력 후 Save. 브랜치에서 게시하면 GitHub가 루트에 `CNAME` 파일을 커밋한다. **커스텀 Actions 워크플로로 게시하면 `CNAME` 파일이 만들어지지 않는다.**
2. **DNS 레코드 설정**
   - **루트(apex) 도메인** `example.com`: GitHub Pages의 **IP 4개를 가리키는 `A` 레코드**(IPv6는 `AAAA`도 가능, `A`와 함께 두기 권장). 또는 `ALIAS`/`ANAME` 하나로 `USERNAME.github.io`를 가리키기.
   - **서브도메인** `www.example.com`·`blog.example.com`: **`CNAME` → `USERNAME.github.io`**(저장소 이름은 붙이지 않음).
   - 루트 도메인을 쓰면 `www` CNAME도 같이 두면 GitHub가 둘 사이를 리디렉션한다.
   - DNS 업체가 자동으로 만든 기본 레코드는 지운다.
3. **전파 대기**: 최대 24시간. `dig`로 레코드가 GitHub의 IP·도메인과 맞는지 확인(Windows는 `Resolve-DnsName`). → [dig와 nslookup](#dig-nslookup)
4. **Enforce HTTPS**: 사용 가능해지면(최대 24시간) Pages 설정에서 체크.
- **보안 경고(공식 문서)**: ① 도메인을 **GitHub에서 먼저 인증/추가한 뒤** DNS를 설정한다. DNS를 먼저 설정하면 다른 사람이 그 서브도메인에 사이트를 올릴 수 있다. ② **와일드카드 DNS(`*.example.com`)는 쓰지 말라**고 강하게 권고한다 — 인증해도 탈취 위험이 생긴다. → [서브도메인 탈취](#subdomain-takeover)
- 정적 사이트 생성기로 로컬에서 빌드해 푸시하는 경우 `CNAME` 커밋을 로컬로 pull해 동기화한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["1 GitHub에 Custom domain 추가"] --> B["2 DNS 레코드 등록"]
  B --> B1["apex: A 4개 또는 ALIAS"]
  B --> B2["서브도메인: CNAME → user.github.io"]
  B1 --> C["3 dig로 확인, 최대 24시간 대기"]
  B2 --> C
  C --> D["4 Enforce HTTPS 체크"]
```
```mermaid
flowchart LR
  U["방문자: www.example.com"] --> DNS["DNS CNAME"]
  DNS --> GH["user.github.io (GitHub Pages)"]
  GH --> S["내 사이트"]
```

## 예시
```bash
dig www.example.com CNAME +noall +answer   # user.github.io. 가 보여야 함
dig example.com A +short                   # GitHub Pages IP 4개
```
- 이 지도처럼 `wjdgks7178.github.io/ai-mindmap/` 프로젝트 사이트에 `map.example.com`을 연결하려면 `CNAME map → wjdgks7178.github.io`를 만들고 Pages 설정에 도메인을 입력한다(가정 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| apex(루트) | `A`/`ALIAS`/`ANAME`(CNAME 불가가 일반적, 일반 지식) |
| 서브도메인 | `CNAME` |
| `CNAME` 파일 | 저장소 안 파일(브랜치 게시), DNS CNAME 레코드와 다름 |
| [DNS 레코드 종류](#dns-records-a-cname-mx-txt) | 각 레코드의 의미 |
| [GitHub Pages 호스팅](#github-pages-hosting) | 상위 개념 |

## 더 읽을거리
- [Managing a custom domain for your GitHub Pages site (GitHub Docs)](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) — 단계와 보안 경고.
