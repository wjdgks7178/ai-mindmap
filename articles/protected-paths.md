# 보호 경로 (protected paths)

> Claude Code가 **저장소 상태와 자기 설정을 담은 특정 폴더·파일**(`.git`, `.claude`, `.bashrc` 등)에 쓰는 것을 일반 파일보다 엄격히 다루는 장치다. 권한 모드마다 "묻는다/분류기가 정한다/거부한다/허용한다"가 다르다.

## 쉽게 말하면
사무실에서 일반 서류함은 직원이 마음대로 열어도 되지만, 금고(저장소 기록)와 보안 설정실(자기 설정)은 별도 열쇠가 필요한 것과 같다. 일반 서류는 잘못 고쳐도 되돌리기 쉽지만, 금고나 설정실이 바뀌면 이후의 모든 작업 규칙이 바뀌어 버리기 때문이다.

## 자세히
(출처: Claude Code 공식 문서 "Permission modes"의 Protected paths 절을 열어 확인, 2026-12-05. 목록과 동작은 버전에 따라 바뀔 수 있다.)
- **보호 디렉터리**: `.git`, `.config/git`, `.vscode`, `.idea`, `.husky`, `.cargo`, `.devcontainer`, `.yarn`, `.mvn`, `.claude`. `.claude`에는 예외가 있다(`.claude/worktrees/`, 세션 플랜 파일, 자동 메모리 디렉터리의 마크다운).
- **보호 파일(예)**: `.gitconfig`, `.gitmodules`, `.bashrc`, `.zshrc`, `.profile`, `.envrc`, `.npmrc`, `.yarnrc.yml`, `.pre-commit-config.yaml`, `.mcp.json`, `.claude.json` 등.
- **모드별 쓰기 처리**:

| 모드 | 보호 경로 쓰기 |
|---|---|
| default, acceptEdits | 묻는다 |
| auto | 분류기가 결정 |
| dontAsk | 거부 |
| bypassPermissions | 허용 |
| plan | 상황에 따라(대화형 터미널에서 bypass가 켜져 있으면 허용, 아니면 분류기 또는 묻기) |

- **allow 규칙으로도 못 연다**: `permissions.allow`의 `Edit(.claude/**)` 같은 규칙은 보호 경로 쓰기를 미리 승인하지 않는다.
- **왜 이 목록인가(일반 지식·추정)**: 훅·설정·git 훅·셸 시작 파일은 *나중에 코드를 자동 실행*하게 만들 수 있어서, 에이전트가 이곳을 고치면 권한 우회나 지속적 침투 통로가 된다. 문서가 이유를 직접 적은 것은 아니다.
- **간접 쓰기도 검사**: 심볼릭 링크나 Bash 리다이렉트(`> file`), `tee`를 통한 쓰기도 보호 경로·작업 디렉터리 검사를 거친다(문서 설명).

## 그림으로 보기
```mermaid
flowchart TD
  W["파일 쓰기 시도"] --> P{"보호 경로?"}
  P -->|"아니오"| N["일반 규칙·모드 적용"]
  P -->|"예"| M{"모드"}
  M -->|"default·acceptEdits"| Q["사용자에게 묻기"]
  M -->|"auto"| C["분류기 판단"]
  M -->|"dontAsk"| D["거부"]
  M -->|"bypassPermissions"| A["허용"]
```
```mermaid
flowchart LR
  E[".git·.claude·.bashrc 수정"] --> R["이후 실행되는 훅·설정이 바뀜"]
  R --> X["권한 우회 가능 (일반 지식)"]
```

## 예시
에이전트가 "빌드가 느리니 `.husky/pre-commit`을 수정해 테스트를 건너뛰자"고 제안한다. default 모드에서는 보호 경로 쓰기라 사람에게 묻고, dontAsk에서는 거부된다. 반대로 `src/app.py` 수정은 일반 파일이라 acceptEdits에서는 바로 된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 보호 경로 | 저장소 상태·설정용 특별 구역, 모드별 처리 |
| 작업 디렉터리 밖 쓰기 차단 | 위치 기준의 별도 설정 |
| [권한 규칙](#permission-rule-precedence) | allow로도 보호 경로를 못 연다 |
| [bypassPermissions](#bypass-permissions-risk) | 보호 경로 쓰기까지 허용 |

## 더 읽을거리
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — 보호 경로 표와 목록(열어 확인).
- [Claude Code — Configure permissions](https://code.claude.com/docs/en/permissions) — 리다이렉트·심볼릭 링크 검사(검색으로 해당 구절 확인).
