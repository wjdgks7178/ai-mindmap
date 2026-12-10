# git rm --cached

> 이미 커밋된 파일을 **작업 폴더에서는 그대로 두고 Git 추적에서만 제외**하는 명령. `.gitignore`와 함께 쓴다.

## 쉽게 말하면
장부에서 이름을 지우되 물건은 방에 그대로 두는 것이다. 이후 장부에 다시 안 올라가게 규칙(.gitignore)을 적는다.

## 자세히
(git-rm 매뉴얼 직접 확인.)
- `--cached`는 **인덱스에서만** 제거한다. 작업 트리 파일은 그대로다.
```bash
git rm --cached secret.env
git rm -r --cached logs/      # 디렉터리는 -r 필요
git rm -n --cached secret.env # 드라이런
```
- `.gitignore`는 **추적되지 않는 파일**에만 적용되므로, 이미 추적 중인 파일은 untrack해야 무시된다(문서의 일반 관행 설명).
```bash
echo "secret.env" >> .gitignore
git rm --cached secret.env
git add .gitignore && git commit -m "Stop tracking secret.env"
```
- 주의: 이 방법은 **과거 커밋에 남은 값을 지우지 않는다.** 비밀이 올라갔다면 [폐기·교체](#rotate-leaked-secret)가 먼저다.

## 그림으로 보기
```mermaid
flowchart LR
  F["추적 중인 파일"] --> R["git rm --cached"]
  R --> U["인덱스에서만 제거, 디스크에는 유지"]
  U --> I[".gitignore로 재추적 방지"]
```

## 예시
실수로 올린 `.env`를 추적에서 빼고 .gitignore에 추가한 뒤 키를 새로 발급.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| git rm | 파일도 삭제 |
| git rm --cached | 추적만 해제 |

## 더 읽을거리
- [Git: git-rm](https://git-scm.com/docs/git-rm) — 직접 읽음.
