# Firebase vs Supabase

> **Firebase**(Google)와 **Supabase**는 둘 다 백엔드를 서비스로 빌려 쓰는 BaaS의 대표 주자다. 가장 큰 차이는 데이터베이스 — Firebase는 **NoSQL 문서 DB(Firestore)**, Supabase는 **PostgreSQL(SQL)**이다.

## 쉽게 말하면
둘 다 "주방·창고·경비가 딸린 레스토랑 공간 임대"다. Firebase는 구글이 다 갖춰 둔 표준 공간(편하지만 구글 규칙을 따름), Supabase는 오픈소스 부품으로 만든 공간(원하면 내 건물로 옮겨 올 수도 있음)이다.

## 자세히
(Firebase 공식 Firestore 문서와 Supabase가 쓴 비교 글 확인. **Supabase 글은 자사 제품에 유리하게 쓴 자료**라 수치·평가는 각 공식 가격표로 재확인)
- **데이터베이스**
  - Firebase **Cloud Firestore**: 문서(document)가 필드와 값을 담고 컬렉션으로 묶이며 하위 컬렉션도 가능한 NoSQL. 실시간 리스너로 바뀐 데이터만 전송, 모바일·웹은 **오프라인 캐시** 후 재연결 시 동기화(공식 문서).
  - Supabase: **Postgres**. 표·외래키·SQL 조인(Supabase 비교 글). Firestore는 스키마가 없고 네이티브 조인이 없다는 주장.
- **보안 규칙**: Firebase는 Firestore용 **Security Rules**(전용 규칙 언어, 서버 측 언어는 IAM). Supabase는 SQL 기반 [행 수준 보안(RLS)](#row-level-security).
- **인증**: 둘 다 이메일·OAuth 지원. SAML·OIDC는 Firebase는 Identity Platform 업그레이드가 필요하고 Supabase는 Pro 이상에 포함이라고 Supabase 글이 주장.
- **오픈소스·셀프호스팅**: Firebase는 구글 관리형 독점 플랫폼, Supabase는 오픈소스로 Docker 등으로 셀프호스팅 가능(Supabase 글).
- **요금 모델**: Firebase는 문서 읽기·쓰기·삭제·함수 호출 단위 과금이라 예측이 어렵다는 주장, Supabase는 저장공간·컴퓨트 중심 티어이며 API 요청당 과금이 없다고 한다(모두 Supabase 글, 가격은 수시로 바뀜).
- **종속성**: Firebase는 Google Cloud 제품과 결합이 강하고, Supabase는 Cloud↔셀프호스팅 이동이 쉽다는 주장.
- **고르는 기준**(일반 지식): 모바일 앱 + 오프라인·실시간 동기화 중심이면 Firebase, 관계형 데이터·SQL·이식성이 중요하면 Supabase. 프로토타입이면 학습 곡선과 AI 도구의 코드 생성 경험도 고려.

## 그림으로 보기
```mermaid
flowchart TD
  F["Firebase"] --> F1["Firestore: 문서·컬렉션 NoSQL"]
  F --> F2["Security Rules"]
  F --> F3["Google Cloud 관리형"]
  S["Supabase"] --> S1["PostgreSQL: 표·조인"]
  S --> S2["RLS 정책"]
  S --> S3["오픈소스·셀프호스팅 가능"]
```
```mermaid
flowchart LR
  Q{"데이터가 관계형인가?"} -->|"예: 주문·고객·재고"| SU["Supabase 유리"]
  Q -->|"아니오: 문서·실시간·오프라인 모바일"| FI["Firebase 유리"]
```

## 예시
- 할 일 앱(관계 단순, 모바일 오프라인 필요): Firestore가 편할 수 있다.
- 주문·결제·리포트가 있는 쇼핑몰: 조인과 집계가 쉬운 Postgres가 낫다.
- AI에게 "Supabase로 만들어 줘"라고 시키면 RLS 정책과 마이그레이션 SQL이 함께 나오므로 정책 검토가 필수.

## 헷갈리는 것과 비교
| 항목 | Firebase | Supabase |
|---|---|---|
| DB | Firestore(NoSQL) | Postgres(SQL) |
| 접근 규칙 | Security Rules | RLS |
| 호스팅 | Google 관리형 | 관리형 + 셀프호스팅 |
| [BaaS](#baas-backend-as-a-service) | 상위 개념 | 상위 개념 |

## 더 읽을거리
- [Cloud Firestore (Firebase 공식)](https://firebase.google.com/docs/firestore) — 데이터 모델·실시간·오프라인.
- [Supabase vs Firebase (Supabase)](https://supabase.com/alternatives/supabase-vs-firebase) — 자사 관점의 비교.
