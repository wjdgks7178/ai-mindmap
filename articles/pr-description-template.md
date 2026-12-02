# PR 설명 템플릿

> Pull Request를 만들 때 본문에 자동으로 채워지는 양식. 문제·접근 방식·확인 결과·참고 이슈 같은 항목을 빠뜨리지 않고 적게 해, 리뷰어가 변경의 이유와 근거를 바로 이해하도록 돕는다.

## 쉽게 말하면
병원 접수 양식과 같다. 증상, 시작 시기, 복용 약을 칸으로 만들어 두면 환자마다 빠뜨리는 정보가 줄고 의사가 빨리 진단한다. PR 템플릿은 리뷰어를 위한 접수 양식이다.

## 자세히
(GitHub Docs "Creating a pull request template"와 Google Eng Practices의 변경 설명 가이드 직접 확인 2026-12.)
- **파일 위치(GitHub)**: 저장소 루트 `pull_request_template.md`, `docs/pull_request_template.md`, 숨김 폴더 `.github/pull_request_template.md`. 여러 개는 `PULL_REQUEST_TEMPLATE/` 하위 디렉터리에 두고, PR 생성 URL의 `template` 쿼리 매개변수로 고른다.
- **적용 조건**: 템플릿은 저장소 **기본 브랜치에 병합된 뒤** 협업자에게 보인다. 기본 브랜치에서 직접 커밋한다면 새 브랜치로 커밋해 PR로 병합한다.
- **GitHub 권장 내용**: 관련 이슈 참조, 변경 설명, 리뷰어 @멘션.
- **좋은 설명의 원칙(Google)**: 설명은 영구 기록이다. ① 첫 줄은 명령형의 완결된 한 문장으로 구체적으로(예: "FizzBuzz RPC를 삭제하고 새 시스템으로 교체한다") ② 빈 줄 뒤 본문에 문제, 이 접근을 택한 이유, 알려진 한계, 배경(버그 번호·벤치마크·설계 문서) ③ 링크가 끊길 수 있으니 링크 없이도 이해되게 ④ "버그 수정", "빌드 수정", "1단계"처럼 무엇을·왜가 없는 설명은 나쁜 예 ⑤ 도구가 생성한 설명도 같은 기준 ⑥ 제출 전, 리뷰 중 바뀐 내용에 맞춰 다시 확인.
- **템플릿 예(이 지도의 제안)**:
  ```
  ## 문제
  ## 접근 방식 (왜 이 방법인가)
  ## 변경 내용
  ## 확인한 것 (테스트·스크린샷)
  ## 위험·한계
  ## 관련 이슈 (#123)
  ## AI 사용 여부와 사람이 검토한 부분
  ```
- **AI 에이전트와 함께**: 에이전트가 쓴 PR 설명은 그럴듯해도 사실과 다를 수 있다. 템플릿의 "확인한 것" 칸에 실제 실행 결과를 적게 하고 사람이 대조한다. [초안 PR](#draft-pull-request)로 올린 뒤 채우고, [squash](#squash-merge) 병합 시 제목이 커밋 메시지가 된다.

## 그림으로 보기
```mermaid
flowchart LR
  T["템플릿: .github/pull_request_template.md"] --> P["PR 본문 자동 채움"]
  P --> A["작성자가 항목 작성"]
  A --> R["리뷰어가 이유·근거를 빠르게 파악"]
```
```mermaid
flowchart TD
  X["나쁜 설명: 버그 수정"] --> Y["무엇을·왜 없음"]
  Z["좋은 설명: 한 줄 요약 + 문제·이유·한계"] --> W["미래 개발자도 이해"]
```

## 예시
템플릿 덕분에 PR 본문이 "문제: 로그인 후 새로고침하면 로그아웃됨 / 접근: 토큰을 쿠키에 보관 / 확인: 수동 테스트 3건, 단위 테스트 통과 / 관련 이슈: #214"로 채워졌다. 리뷰어는 코드를 열기 전에 의도를 파악했다(가상 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PR 템플릿 | PR 본문의 기본 양식 |
| 이슈 템플릿 | 이슈 작성용 양식 |
| 커밋 메시지 | 개별 커밋의 설명 |
| [코드 리뷰](#code-review-basics) | 설명을 보고 변경을 검토하는 과정 |

## 더 읽을거리
- [Creating a pull request template (GitHub Docs)](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) — 파일 위치와 적용 조건(직접 확인).
- [CL descriptions (Google Eng Practices)](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) — 좋은 변경 설명 쓰는 법(직접 확인).
