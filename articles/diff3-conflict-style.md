# diff3 충돌 표시

> `merge.conflictStyle`을 `diff3`나 `zdiff3`로 하면 충돌 표지에 **공통 조상(base) 내용**이 함께 보여 올바른 해결이 쉬워진다.

## 쉽게 말하면
두 사람의 수정본만 보지 말고 "원래 문장"도 같이 보면 누가 무엇을 바꿨는지 알 수 있다.

## 자세히
(git-merge 매뉴얼 직접 확인.)
| 스타일 | 원본 표시 | 특징 |
|---|---|---|
| `merge`(기본) | 아니오 | 충돌 영역이 가장 작음 |
| `diff3` | 예(`|||||||` 뒤) | 내 쪽과 `=======` 사이에 base 추가 |
| `zdiff3` | 예 | diff3처럼 보이되 양쪽이 같은 가장자리 줄은 정리 |
```bash
git config --global merge.conflictStyle zdiff3
```
- base를 보면 한쪽이 단순히 되돌렸는지 포기했는지 알 수 있어 해결이 쉬워진다.
- `git switch --conflict=<style>`로 한 번만 지정할 수도 있다(git-switch 문서).

## 그림으로 보기
```mermaid
flowchart LR
  Y["내 쪽"] --> D["diff3 표시"]
  B["base 원본"] --> D
  T["상대 쪽"] --> D
```

## 예시
```
<<<<<<< yours
내 수정
||||||| base
원래 문장
=======
상대 수정
>>>>>>> theirs
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| merge | base 안 보임 |
| diff3/zdiff3 | base 보임 |

## 더 읽을거리
- [Git: git-merge](https://git-scm.com/docs/git-merge) — 직접 읽음.
- [Git: git-switch](https://git-scm.com/docs/git-switch) — 직접 읽음.
