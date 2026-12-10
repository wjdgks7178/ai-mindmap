# 충돌 표지 읽기

> 같은 부분을 양쪽이 바꾸면 Git이 파일에 `<<<<<<<`, `=======`, `>>>>>>>` 표지를 넣는다. **위쪽이 내 쪽(HEAD), 아래쪽이 상대 쪽(MERGE_HEAD)** 이다.

## 쉽게 말하면
두 사람이 같은 문장을 서로 다르게 고쳤을 때 편집자가 "A안/B안"을 나란히 보여 주고 고르게 하는 것이다.

## 자세히
(git-merge 매뉴얼 직접 확인.)
```
<<<<<<< yours:sample.txt
Conflict resolution is hard;
=======
Git makes conflict resolution easy.
>>>>>>> theirs:sample.txt
```
- `<<<<<<<`~`=======`: **내 쪽(HEAD)**, `=======`~`>>>>>>>`: **상대 쪽(MERGE_HEAD)**.
- 인덱스에는 충돌 파일의 세 버전이 있다: `git show :1:file`(공통 조상), `:2:`(HEAD), `:3:`(MERGE_HEAD). `git ls-files -u`로 충돌 항목 확인.
- 해결 후 `git add <파일>` → `git merge --continue`(또는 `git commit`).
- AI가 만든 충돌 해결은 표지가 남았는지, 양쪽 의도가 모두 반영됐는지 [검증](#ai-conflict-resolution-check)해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  M["git merge"] --> C["충돌 파일에 표지"]
  C --> R["수동 편집으로 해결"]
  R --> A["git add"]
  A --> D["git merge --continue"]
```

## 예시
표지를 지우지 않고 커밋하면 코드에 `<<<<<<<` 줄이 남아 빌드가 깨진다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 위쪽 블록 | 내 쪽 HEAD |
| 아래쪽 블록 | 상대 쪽 MERGE_HEAD |

## 더 읽을거리
- [Git: git-merge](https://git-scm.com/docs/git-merge) — 직접 읽음.
