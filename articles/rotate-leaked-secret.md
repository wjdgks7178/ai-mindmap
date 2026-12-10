# 노출된 비밀 폐기·교체

> 저장소에 비밀(키·토큰·비밀번호)이 올라갔다면 **먼저 그 비밀을 폐기하거나 교체**한다. 이력을 지우는 것은 그다음, 그리고 폐기할 수 없는 데이터에 한해 권한다.

## 쉽게 말하면
열쇠를 잃어버렸다면 자물쇠를 먼저 바꾸는 것이 우선이다. 열쇠 사진을 지우는 건 그다음이다.

## 자세히
(GitHub 민감 데이터 제거 문서 직접 확인.)
- 문서: 비밀이라면 **먼저 폐기하거나 교체**하라. 더는 접근을 줄 수 없으면 이력 재작성은 대개 불필요하다. 이력 재작성은 개인정보·지적재산 같은 **폐기·교체가 불가능한 데이터**에만 권한다.
- 이력 재작성: `git-filter-repo` 2.47+(`--sensitive-data-removal` 플래그), 파일 제거는 `--invert-paths --path`, 문자열 치환은 `--replace-text`. 변경될 ref 목록을 검토(되돌릴 수 없음).
- 이후 `git push --force --mirror origin`. `refs/pull/`은 읽기 전용이라 실패하고 보호 브랜치는 일시 해제가 필요할 수 있다.
- 한계: 포크·클론·PR·캐시된 화면에 데이터가 남을 수 있고, 협업자가 `git pull`·`push`로 되살릴 **재오염 위험**이 높다. 커밋 해시가 바뀌고 서명이 제거되며 닫힌 PR의 diff가 안 보일 수 있다. 완전 삭제는 GitHub Support가 돕지만 자격 증명 교체로 위험을 줄일 수 없는 경우에 한한다.

## 그림으로 보기
```mermaid
flowchart TD
  L["비밀이 커밋됨"] --> R["1 비밀 폐기·교체"]
  R --> Q{"폐기 불가 데이터?"}
  Q -->|예| F["2 filter-repo로 이력 재작성"]
  Q -->|아니오| D["종료: 이력 재작성 불필요"]
```

## 예시
AI 에이전트가 .env를 커밋했다면 API 키를 즉시 재발급하고 이전 키를 비활성화.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 폐기·교체 | 접근 자체를 무효화 |
| 이력 삭제 | 포크·캐시에 남을 수 있음 |

## 더 읽을거리
- [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — 직접 읽음.
