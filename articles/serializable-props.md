# 직렬화 가능한 props

> Next.js(React 서버 컴포넌트)에서 **서버 컴포넌트가 클라이언트 컴포넌트에 넘기는 props는 직렬화(문자열 같은 전송 형태로 변환)할 수 있는 값**이어야 한다.

## 쉽게 말하면
서울 본사(서버)가 부산 지사(브라우저)에 택배로 물건을 보낼 때, 상자에 담을 수 있는 것(숫자·글자·목록)은 보낼 수 있지만 "본사 사무실의 열쇠 뭉치(함수, 연결된 DB 객체)" 같은 건 보낼 수 없다.

## 자세히
Next.js *Server and Client Components*(nextjs.org, 최종 갱신 2026-11-25 표기, 열람 2026-12):
- 서버 컴포넌트는 props로 데이터를 클라이언트 컴포넌트에 전달한다. 이 props는 **RSC 페이로드(React Server Component Payload)**에 **직렬화되어 들어간다**. 첫 로드에서는 페이지 HTML에 인라인되고, 클라이언트 내비게이션에서는 따로 가져온다.
- 문서의 한 줄 요약: "클라이언트 컴포넌트에 넘기는 props는 React가 직렬화할 수 있어야 한다."
- **필요한 필드만 넘겨라**: 예를 들어 `post` 전체가 아니라 `post.likes`만. 넘긴 모든 값이 페이로드에 들어가 브라우저에 노출되고 크기도 커진다. 비밀 값이 든 객체를 통째로 넘기면 유출 위험.
- 대안: `use` API로 서버 컴포넌트가 만든 약속(promise)을 클라이언트로 스트리밍.
- **자주 막히는 경우(제안, React 일반 지식)**: 서버에서 만든 함수·클래스 인스턴스·DB 연결 객체를 props로 넘기면 오류. 서버 동작은 서버 액션('use server')처럼 허용된 형태로 전달.
- 확인 못 한 부분: "직렬화 가능한 값 목록"의 상세는 이 문서가 아닌 React 문서(use-server)에 있고 이 글에서 직접 열어 확인하지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
  S["서버 컴포넌트<br/>데이터 조회"] --> P["props 직렬화<br/>RSC 페이로드"]
  P --> C["클라이언트 컴포넌트"]
```
```mermaid
flowchart TD
  OK["숫자·문자열·배열·객체 등"] --> Y["전달 가능"]
  NG["함수·DB 연결 객체"] --> X["전달 불가·오류"]
```

## 예시
```tsx
// 서버 컴포넌트
<LikeButton likes={post.likes} />   // 필요한 값만
// <LikeButton post={post} />        // 전체 객체는 지양
```
- 교육 활용: "택배로 보낼 수 있는 물건" 비유로 서버/클라이언트 경계 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 직렬화 가능한 props | 서버→클라이언트 전달 조건 |
| [use client 지시어](#use-client-directive) | 클라이언트 경계 선언 |
| RSC 페이로드 | 직렬화된 서버 렌더 결과 |
| 서버 액션 | 서버 함수를 호출 가능하게 노출하는 방식 |

## 더 읽을거리
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — props 직렬화·페이로드.
