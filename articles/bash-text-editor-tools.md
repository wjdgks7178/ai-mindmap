# Bash·텍스트 편집기 도구

> Claude가 쓰는 두 가지 클라이언트(내 쪽에서 실행하는) 도구. Bash 도구는 모델이 요청한 셸 명령을 내 서버가 실행하고, 텍스트 편집기 도구는 모델이 파일을 보고 고치는 명령을 내 서버가 대신 수행한다. 코딩 에이전트의 기본 손발이다.

## 쉽게 말하면
모델은 손이 없는 두뇌다. 그래서 "이 명령을 실행해 줘", "이 파일의 이 부분을 이렇게 고쳐 줘"라는 요청서를 내밀고, 우리 애플리케이션이 그 요청을 실제로 수행한 뒤 결과를 돌려준다. 안전과 책임은 손을 가진 우리 쪽에 있다.

## 자세히
(확인: Claude Platform 문서 "Bash tool", "Text editor tool"(2026-12 열람, 1차 출처). 토큰 수·버전은 바뀔 수 있다.)
- **클라이언트 도구**: 모델이 직접 실행하지 않는다. 요청에 도구를 넣으면 모델이 명령이 담긴 `tool_use` 블록을 돌려주고, 우리 앱이 실행해 `tool_result`로 출력을 되돌린다. [서버 도구](#server-tools)(코드 실행·웹 검색)와 달리 **실행 환경과 보안이 우리 책임**이다.
- **Bash 도구**: 이름은 반드시 `bash`, 버전 `bash_20250124`(베타 헤더 불필요). **스키마 없는(schema-less)** 도구라 `input_schema`를 우리가 주지 않는다. 입력은 `command`(실행할 명령)와 `restart`(true면 세션 재시작). 앱이 **하나의 bash 프로세스를 유지**해 작업 디렉터리·환경 변수·생성 파일이 다음 명령에도 남는다. 단 API는 무상태이므로 세션을 언제 시작·종료·재시작할지는 앱이 정한다. 한 응답에 `tool_use`가 여러 개면 순서대로 같은 세션에서 실행하고 결과를 한 `user` 메시지로 보낸다.
- **텍스트 편집기 도구**: 이름 `str_replace_based_edit_tool`, 버전 `text_editor_20250728`. 명령은 **view**(파일 전체나 `view_range`, 디렉터리 목록), **str_replace**(`old_str`을 공백·들여쓰기까지 정확히 일치시켜 `new_str`로 교체), **create**(`file_text`로 새 파일), **insert**(지정 줄에 삽입). `max_characters`로 큰 파일 보기 시 자르는 길이를 제어한다.
- **사용 예**: 빌드·테스트(`pytest && coverage report`, `npm run build`), 검색(`find . -name "*.py" | xargs grep`), 환경 설정, 디버깅·리팩터링·문서·테스트 생성. 두 도구를 함께 쓰면 파일을 고치고 그 파일을 실행하는 작업이 이어진다.
- **보안(문서 경고)**: 앱은 모델이 요청한 명령을 그대로 실행하므로 **컨테이너나 가상 머신 같은 격리 환경에서 최소 권한 사용자**로 실행한다. 명령을 **허용 목록(allowlist)**으로 검증하고(차단 목록 아님), CPU·메모리·디스크 한도를 걸고(`ulimit` 등), 모든 명령과 출력을 로그에 남기고, 출력에서 자격 증명을 가린다.
- **한계**: 대화형 명령(`vim`, `less`, 비밀번호 입력)과 GUI는 안 된다. API는 도구 결과를 자르지 않으며 너무 크면 요청이 거부되므로 앱이 큰 출력을 잘라 돌려준다. 스트리밍 출력은 없고 `tool_result`가 다음 요청에 실려야 모델이 본다.
- **토큰 비용**: Bash 정의는 4.7 이후 모델 기준 **325토큰**(4.6 이하 244), 텍스트 편집기는 **974토큰**(4.6 이하 745)이 입력에 더해진다. 출력·오류·큰 파일이 추가로 쓴다.
- **환경이 둘이 되는 문제**: 코드 실행 도구와 함께 쓰면 내 로컬 bash와 Anthropic 샌드박스가 별개라 상태가 공유되지 않는다. [코드 실행 도구](#code-execution-tool) 참고.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant M as 모델
  participant A as 내 애플리케이션
  participant S as bash 세션·파일
  M->>A: tool_use: command 또는 str_replace
  A->>S: 실행·편집
  S-->>A: 출력·결과
  A-->>M: tool_result
```
```mermaid
flowchart TD
  T["텍스트 편집기 명령"] --> V["view: 보기"]
  T --> R["str_replace: 정확히 일치해 교체"]
  T --> C["create: 새 파일"]
  T --> I["insert: 줄에 삽입"]
```

## 예시
"테스트가 실패하는 이유를 찾아 고쳐 줘"라고 시키면 모델이 `bash`로 `pytest`를 돌려 오류를 보고, 편집기 `view`로 파일을 열고, `str_replace`로 구문 오류를 고친 뒤 다시 `pytest`를 요청한다. 우리 앱은 각 요청을 격리 환경에서 실행하고 결과를 돌려준다(문서의 흐름을 적용한 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Bash·텍스트 편집기 도구 | 클라이언트 도구, 내 환경에서 실행 |
| [코드 실행 도구](#code-execution-tool) | 서버 도구, Anthropic 샌드박스에서 실행 |
| [웹 검색 도구](#web-search-tool) | 서버 도구, 검색 |
| [도구 사용](#tool-use) | 도구 호출 전체의 개념 |

## 더 읽을거리
- [Bash tool (Claude Platform 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/bash-tool) — 동작·보안·한계·토큰(직접 읽음, 1차 출처).
- [Text editor tool (Claude Platform 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/text-editor-tool) — view·str_replace·create·insert(직접 읽음).
