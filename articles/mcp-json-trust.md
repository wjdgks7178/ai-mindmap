# 프로젝트 .mcp.json 신뢰

> 저장소 루트의 `.mcp.json`은 **그 프로젝트가 쓸 MCP 도구 서버를 자동으로 등록**한다. 모르는 저장소를 열었을 때 낯선 도구 서버가 에이전트에 붙는 위험이 있어, Claude Code는 대화형 세션에서 **사용 전에 사용자 승인**을 받는다.

## 쉽게 말하면
새로 입주한 사무실에 "이 번호로 전화하면 모든 질문에 답해 줍니다"라는 안내문이 붙어 있다. 그 번호가 누구의 것인지 모르고 쓰면 위험하다. 처음 쓰기 전에 "이 번호를 신뢰합니까?"라고 묻는 것이 승인 절차다.

## 자세히
(Claude Code 공식 문서 "MCP" 페이지의 앞 약 10만 자와 "Permission modes"의 보호 파일 목록을 직접 읽었다. 문서의 나머지 약 9.6만 자는 읽지 못했다.)
- **범위(문서)**: ① Local — 현재 프로젝트만, 공유 안 함, `~/.claude.json` ② **Project — 현재 프로젝트, 버전 관리로 팀과 공유, 프로젝트 루트의 `.mcp.json`** ③ User — 내 모든 프로젝트, `~/.claude.json`.
- **승인 절차(문서)**: "보안상의 이유로 Claude Code는 대화형 세션에서 `.mcp.json`의 프로젝트 범위 서버를 쓰기 **전에 승인**을 요청한다." 선택을 초기화하려면 `claude mcp reset-project-choices`.
- **승인이 안 뜨는 경우(문서)**: `claude -p`, Agent SDK, 클라우드 세션은 프롬프트를 못 띄워 **물어보지 않고 프로젝트 범위 서버를 불러온다.** 막으려면 `disabledMcpjsonServers`에 넣거나(모든 권한 모드에서 차단), `--setting-sources`·SDK의 `settingSources`로 프로젝트 설정을 빼거나 `--strict-mcp-config`로 시작한다.
- **자기 승인 금지(문서)**: 복제한 저장소가 자기 서버를 스스로 승인할 수 없다. 저장소의 `.claude/settings.json`에 커밋된 `enableAllProjectMcpServers`·`enabledMcpjsonServers`는 **신뢰되지 않은 폴더에서 무시**되고 서버는 "승인 대기" 상태로 남는다. 사용자 설정, 관리형 설정, `--settings`의 승인은 신뢰되지 않은 폴더에서도 적용되고, `disabledMcpjsonServers`는 어느 설정 파일에 있어도 서버를 거부한다.
- **경고(문서)**: 연결 전에 각 서버를 신뢰하는지 확인하라. 외부 콘텐츠를 가져오는 서버는 프롬프트 주입 위험이 있다. MCP 이벤트는 신뢰하는 서버만 구독한다.
- **보호 파일(문서)**: `.mcp.json`, `.claude.json`은 Claude의 쓰기 보호 파일 목록에 있다.
- **교훈(해석)**: 자동화(무인) 실행에서는 승인 프롬프트가 없으므로 신뢰하지 않는 저장소를 처리하게 하지 말고 `disabledMcpjsonServers`와 `--strict-mcp-config`로 서버 목록을 직접 고정한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["저장소 열기"] --> J{".mcp.json 있음"}
  J -- 대화형 --> A["사용자 승인 요청"]
  J -- "-p·SDK·클라우드" --> L["승인 없이 로드"]
  L --> D["disabledMcpjsonServers·--strict-mcp-config로 방지"]
```
```mermaid
flowchart LR
  C["커밋된 enabledMcpjsonServers"] -- 신뢰 안 된 폴더 --> I["무시: 승인 대기"]
  U["사용자·관리형 설정 승인"] --> OK["적용"]
```

## 예시
```bash
claude mcp reset-project-choices   # 프로젝트 서버 승인 선택 초기화
claude -p "..." --strict-mcp-config # 설정에 명시한 서버만 사용
```
- 외부 기여자의 PR 브랜치를 자동 리뷰할 때는 `.mcp.json`의 서버를 믿지 않도록 설정을 고정한다.
- 교육 활용: "저장소가 내 에이전트에 도구를 붙인다"는 개념을 USB 장치 연결에 비유해 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프로젝트 `.mcp.json` | 팀 공유, 승인 필요 |
| 사용자 범위 서버 | 내 모든 프로젝트에 적용 |
| 로컬 범위 서버 | 이 프로젝트만, 공유 안 함 |
| [보호 경로](#protected-paths) | `.mcp.json`도 보호 파일 |

## 더 읽을거리
- [Claude Code — MCP](https://code.claude.com/docs/en/mcp) — 범위, 승인, 무인 실행 시 동작(직접 읽음, 앞 약 10만 자).
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — 보호 파일 목록(직접 읽음).
