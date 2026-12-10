# npm audit

> `npm audit`는 프로젝트 의존성 정보를 레지스트리에 보내 **알려진 취약점 보고서와 해결 방안**을 받는 명령이다. 취약점이 없으면 종료 코드 0.

## 쉽게 말하면
건강검진 키트처럼 설치한 부품 목록을 보내면 "이 부품에 알려진 결함이 있습니다"라는 결과지를 받는다.

## 자세히
(npm v10 문서 직접 확인.)
- 동작: 의존성 설명을 기본 레지스트리에 보내고 취약점 보고서를 받아 영향과 해결책을 계산한다.
- **종료 코드**: 취약점이 없으면 0, 기본으로는 **어떤 취약점이라도** 비정상 종료.
- `--audit-level=moderate`: 실패 기준이 되는 **최소 심각도**를 정한다(보고 출력은 걸러 주지 않음).
- `npm audit fix`: 해결책을 적용하며 내부적으로 전체 `npm install`을 실행. `--package-lock-only`, `--dry-run --json`, `--force`(SemVer 메이저 허용, 계획 없이 쓰지 말라고 경고).
- 프로덕션만: `--only=prod`(또는 `--production`). `NODE_ENV=production`이면 `omit` 기본이 dev.
- `npm audit signatures`: 레지스트리 서명과 출처(provenance) 증명 검증.
- 주의: **락 파일이 필요**(없으면 실행마다 결과가 다를 수 있음), **자동 해결 불가** 취약점이 있으며 수동 검토 필요, 벌크 엔드포인트 실패 시 느린 Quick Audit로 대체.

## 그림으로 보기
```mermaid
flowchart TD
  A["npm audit"] --> R["취약점 보고서"]
  R --> F["npm audit fix"]
  F --> M["남은 항목: 수동 검토"]
```

## 예시
CI에서 `npm audit --audit-level=high --omit=dev`로 높은 심각도만 빌드 실패.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| audit | 보고 |
| audit fix | 자동 적용 시도 |

## 더 읽을거리
- [npm Docs: npm audit](https://docs.npmjs.com/cli/v10/commands/npm-audit) — v10 문서 직접 읽음.
