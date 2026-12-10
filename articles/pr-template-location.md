# PR 템플릿 파일 위치

> PR 템플릿은 저장소 루트, `docs/`, 또는 `.github/`의 **`pull_request_template.md`** 로 둔다. 여러 개는 `PULL_REQUEST_TEMPLATE/` 폴더에 둔다.

## 쉽게 말하면
제출 서류 양식을 정해진 서랍에 넣어 두면 누구나 신청서를 쓸 때 자동으로 양식을 받는 것이다.

## 자세히
(GitHub 문서 직접 확인.)
- 위치: 루트 `pull_request_template.md`, `docs/pull_request_template.md`, `.github/pull_request_template.md`.
- 여러 템플릿: 위 폴더 중 한 곳 아래 `PULL_REQUEST_TEMPLATE/` 디렉터리. 예: `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`.
- 선택: PR 생성 URL의 `template` 쿼리 매개변수.
- 템플릿은 **기본 브랜치에 병합된 뒤** 협업자에게 제공된다. 기본 브랜치에 있다면 새 브랜치로 커밋해 PR을 만든다.
- AI PR용 확인 칸 같은 항목을 템플릿에 넣을 수 있다([AI PR의 확인 칸](#ai-pr-verification-field)).

## 그림으로 보기
```mermaid
flowchart TD
  T[".github/pull_request_template.md"] --> N["PR 생성 시 본문 자동 채움"]
  M["PULL_REQUEST_TEMPLATE/ 여러 개"] --> Q["template 쿼리로 선택"]
```

## 예시
```
## 변경 요약
## 테스트
- [ ] 단위 테스트 통과
## AI가 작성한 부분
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 단일 템플릿 | 자동 적용 |
| 폴더 + 쿼리 | 선택 적용 |

## 더 읽을거리
- [GitHub Docs: Creating a pull request template](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) — 직접 읽음.
