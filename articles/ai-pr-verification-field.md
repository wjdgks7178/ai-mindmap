# AI PR의 확인 칸

> AI가 만든 PR에는 **무엇을 AI가 작성했고 어떻게 검증했는지 적는 칸**을 템플릿에 넣어 리뷰어가 확인 범위를 알게 한다.

## 쉽게 말하면
수습이 쓴 보고서에 "어떤 자료로, 무엇을 직접 확인했는지"를 적게 해 팀장이 검토할 곳을 정하게 하는 것이다.

## 자세히
(GitHub PR 템플릿 문서가 템플릿 위치와 적용 방식을 설명한다. 확인 칸의 항목은 일반 운영 제안이다.)
- 템플릿은 `.github/pull_request_template.md` 등에 두고 **기본 브랜치에 병합된 뒤** 협업자에게 제공된다([위치](#pr-template-location)).
- 제안 항목: AI가 작성·수정한 범위, 실행한 테스트와 결과, 사람이 직접 읽은 파일, 알려진 한계, 비밀·권한 변경 여부.
- [draft PR](#agent-pr-as-draft)과 함께 쓰면 사람이 ready로 전환하기 전에 확인 칸을 채운다.

## 그림으로 보기
```mermaid
flowchart LR
  T["PR 템플릿: AI 확인 칸"] --> A["작성자: 검증 기록"]
  A --> R["리뷰어: 확인 범위 파악"]
```

## 예시
```
## AI 사용
- [ ] AI가 작성한 파일: ...
- [ ] 테스트 실행: ...
- [ ] 사람이 직접 검토한 부분: ...
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 확인 칸 있음 | 검증 범위 명확 |
| 없음 | 리뷰어 추측 |

## 더 읽을거리
- [GitHub Docs: Pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) — 직접 읽음.
