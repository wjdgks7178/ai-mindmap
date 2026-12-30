# 작업 폴더 밖 쓰기 차단

> Claude Code의 `permissions.blockWritesOutsideWorkingDirectories` 설정을 켜면 작업 디렉터리 **바깥에 대한 `Write`·`Edit`·`NotebookEdit` 호출을 거부**한다. 단, **셸 명령·MCP 도구·훅이 실행하는 프로그램은 제한하지 않으므로** 쉘의 쓰기까지 막으려면 샌드박스가 필요하다.

## 쉽게 말하면
작업자에게 "이 책상 위에서만 필기구를 쓰라"고 하면 연필 쓰기는 막히지만, 작업자가 복사기나 프린터를 시켜 다른 방에 문서를 낼 수는 있다. 필기구는 막았어도 다른 통로가 남는다.

## 자세히
(Claude Code 공식 문서 "Permission modes"의 해당 절을 직접 읽었다. 예외 파일 목록은 설정 참조 문서에 있어 읽지 못했다. 필요 버전은 문서 기준이다.)
- **동작(문서)**: 설정이 켜지면 작업 디렉터리 밖에서의 `Write`, `Edit`, `NotebookEdit`를 거부한다. Claude Code 자체 파일 일부는 예외다. **v2.1.314 이상**이 필요하다.
- **한계(문서)**: 이 키는 **셸 명령, MCP 도구, 훅이 실행하는 프로그램을 제한하지 않는다.** 셸의 쓰기 위치는 **샌드박스**로 제한한다.
- **추가 효과(문서)**: 켜져 있으면 모든 권한 모드에서 **설정 파일**에 대한 `Write`·`Edit`·`NotebookEdit`도 거부한다.
- **읽기 짝(문서)**: `permissions.blockReadsOutsideWorkingDirectories`(v2.1.257 이상)는 읽기에 같은 개념을 적용한다. 켜면 `cat` 같은 인식된 파일 읽기 Bash 명령은 bypass 모드에서도 확인한다.
- **활용(해석)**: bypass 모드로 자율 실행을 할 때 홈 디렉터리나 다른 프로젝트를 건드리지 않게 하는 1차 보호막으로 쓰되, 셸은 별도로 막는다([에이전트 격리 환경](#isolated-agent-environment)).

## 그림으로 보기
```mermaid
flowchart TD
  W["Write·Edit·NotebookEdit"] --> Q{"작업 디렉터리 안?"}
  Q -- 예 --> OK["허용 흐름"]
  Q -- 아니오 --> X["거부"]
  S["셸 명령·MCP·훅 프로그램"] --> Y["이 설정으로는 제한되지 않음<br/>샌드박스 필요"]
```
```mermaid
flowchart LR
  A["blockWrites 켬"] --> B["설정 파일 쓰기도 모든 모드에서 거부"]
```

## 예시
```json
{ "permissions": { "blockWritesOutsideWorkingDirectories": true } }
```
- 이 설정을 켜도 에이전트가 `bash -c 'echo x > ~/.bashrc'`를 실행할 수는 있으니 홈 디렉터리는 샌드박스나 읽기 전용 마운트로 보호한다.
- 교육 활용: 파일 도구와 셸이 다른 통로라는 점을 "정문과 쪽문" 비유로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| blockWritesOutsideWorkingDirectories | 파일 도구의 쓰기만 제한 |
| blockReadsOutsideWorkingDirectories | 읽기 쪽 같은 제한 |
| 샌드박스 | 셸 포함 실제 쓰기 위치 제한 |
| [bypassPermissions 위험](#bypass-permissions-risk) | 이 설정이 보완하는 모드 |

## 더 읽을거리
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — 설정의 동작과 한계(직접 읽음, 마지막 약 3.1만 자 제외).
