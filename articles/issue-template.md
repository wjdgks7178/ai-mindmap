# 이슈 템플릿

> 저장소에 **이슈 작성 양식을 미리 정해 두어** 재현 방법·환경 같은 필수 정보를 받게 하는 GitHub 기능. PR 템플릿과 같은 계열의 도구다.

## 쉽게 말하면
병원 접수 양식에 증상·시작 시점을 미리 칸으로 만들어 두는 것이다.

## 자세히
(GitHub 문서 페이지의 제목에서 이슈 템플릿이 PR 템플릿과 함께 다뤄진다는 점을 확인했다. 이슈 템플릿의 세부 문법과 위치는 이 글에서 읽지 못했다.)
- 관련 문서 제목: "Using templates to encourage useful issues and pull requests". PR 템플릿은 `pull_request_template.md`를 루트·`docs/`·`.github/`에 두고, 여러 개는 `PULL_REQUEST_TEMPLATE/` 폴더에 둔다.
- 이슈 템플릿의 구체적 설정은 GitHub 문서의 이슈 템플릿 절을 확인해야 한다.
- 일반 활용: 버그 보고에 재현 단계·기대 결과·실제 결과·환경을 칸으로 요구.

## 그림으로 보기
```mermaid
flowchart LR
  T["이슈 템플릿"] --> F["필수 정보 칸"]
  F --> B["재현 가능한 버그 보고"]
```

## 예시
AI 코딩 에이전트에 이슈를 맡기기 전 재현 단계·완료 조건을 템플릿으로 채운다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 템플릿 있음 | 정보 누락 감소 |
| 자유 형식 | 정보 부족 위험 |

## 더 읽을거리
- [GitHub Docs: Pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) — 직접 읽음.
