# fast-forward 병합

> 합치려는 브랜치가 지금 브랜치의 "앞쪽에 이어진 일직선"일 때, 새 병합 커밋 없이 브랜치 포인터만 앞으로 옮기는 병합. 갈라진 작업이 없을 때만 가능하다.

## 쉽게 말하면
기차 선로가 한 줄로 이어져 있으면 기차는 그냥 앞으로 가면 된다. 두 갈래로 갈라졌다가 합류해야 할 때만 합류 지점(병합 커밋)이 필요하다. fast-forward는 갈래 없이 앞으로 전진만 하는 경우다.

## 자세히
(Git 공식 문서 git-merge 직접 확인 2026-12, 임시 저장소에서 세 경우를 직접 실행해 확인.)
- **정의**: 지금 브랜치 끝(HEAD)이 합칠 커밋의 **조상**이면, Git은 병합 커밋을 만들지 않고 HEAD와 인덱스를 그 커밋으로 옮긴다. 문서 인용: "extra merge commit 없이 HEAD가 지정한 커밋을 가리키도록 갱신".
- **언제 일어나나**: 상위(upstream)를 추적하면서 로컬 커밋이 없고 더 새 상위 버전으로 올릴 때(`git pull`의 흔한 경우). 이미 조상이면 "Already up to date."
- **세 가지 모드**:
  | 옵션 | 동작 |
  |---|---|
  | `--ff`(기본) | 가능하면 fast-forward, 아니면 병합 커밋 |
  | `--no-ff` | 가능해도 항상 병합 커밋 생성 |
  | `--ff-only` | 가능할 때만, 아니면 거부하고 아무것도 바꾸지 않음 |
  설정 `merge.ff = false`는 `--no-ff`, `only`는 `--ff-only`와 같다.
- **직접 해 본 결과**: ① feat에 c2를 만든 뒤 master에서 `git merge feat` → `Fast-forward`, 로그가 일직선(`c2`, `c1`) ② 같은 상황에서 `--no-ff`로 합치면 `Merge made by the 'ort' strategy.`로 병합 커밋이 생겨 로그에 갈라졌다 합쳐지는 모양이 남음 ③ 양쪽에 각자 커밋이 있는 갈라진 상태에서 `git merge --ff-only f3` → `fatal: Not possible to fast-forward, aborting.`(종료 코드 128). 힌트로 `git merge --no-ff` 또는 `git rebase`를 안내했다.
- **언제 `--no-ff`**: 기능 단위 작업이 있었다는 흔적을 이력에 남기고 싶을 때. 반대로 일직선 이력이 좋다면 fast-forward나 `--ff-only`, rebase.
- **주석 달린 태그**를 병합하면 가능해도 병합 커밋이 만들어진다(문서). 그때는 `git merge --ff-only v1.2.3`.
- **AI와 함께**: 에이전트가 만든 브랜치를 main에 합칠 때 `--ff-only`를 쓰면 main이 그 사이 움직였는지 즉시 알 수 있어 안전하다. 충돌이 생기면 [병합 충돌 해결](#merge-conflict-resolution).

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 전
    A1["c1"] --> A2["c2 main"] --> A3["c3 feat"]
  end
  subgraph 후
    B1["c1"] --> B2["c2"] --> B3["c3 main, feat"]
  end
```
```mermaid
flowchart TD
  Q{"main이 feat의 조상인가"} -->|예| F["fast-forward: 포인터만 이동"]
  Q -->|"아니오: 갈라짐"| M["병합 커밋 또는 rebase 필요"]
  M --> O["--ff-only는 여기서 거부"]
```

## 예시
에이전트가 `ai/restyle` 브랜치에서 작업을 끝냈고 main에는 새 커밋이 없다. `git switch main && git merge --ff-only ai/restyle`로 이력을 일직선으로 유지하며 합쳤다. 다음 날 main에 다른 커밋이 들어온 상태라면 같은 명령이 거부되어 rebase나 병합 커밋을 선택하게 된다(직접 실행해 확인한 동작을 응용).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| fast-forward | 포인터만 이동, 병합 커밋 없음 |
| `--no-ff` | 항상 병합 커밋 생성 |
| 3-way 병합 | 갈라진 두 끝을 합쳐 병합 커밋 생성 |
| [Squash and merge](#squash-merge) | 여러 커밋을 하나로 합쳐 적용 |

## 더 읽을거리
- [git-merge 문서](https://git-scm.com/docs/git-merge) — fast-forward 정의와 `--ff`/`--no-ff`/`--ff-only`(직접 확인, 1차 출처).
