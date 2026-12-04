# 서명된 커밋

> 커밋에 GPG·SSH·S/MIME 서명을 붙여 "이 키의 소유자가 만든 커밋"임을 검증할 수 있게 하는 기능. 작성자를 사칭한 커밋을 가려내는 데 쓰며, 코드가 안전하다는 보증은 아니다.

## 쉽게 말하면
편지 봉투에 인감 도장을 찍는 것이다. 도장이 맞으면 "그 사람이 보낸 편지"라는 것은 알지만, 편지 내용이 옳은지는 별개다. 도장 없는 편지나 도장이 가짜인 편지는 조심한다.

## 자세히
(출처: GitHub Docs "About commit signature verification"을 열어 확인, 2026-12-04.)
- **서명 방식**: GPG, SSH, S/MIME로 커밋·태그를 서명한다. 개인에게는 GPG·SSH가 흔하고 **SSH가 설정이 가장 쉽다**. S/MIME은 보통 조직에서 발급한다.
- **상태(기본)**: Verified(서명·검증 성공), Unverified(서명했지만 검증 불가), 상태 없음(서명 안 함). **vigilant 모드**(기본 꺼짐)를 켜면 상태가 바뀐다 — 작성자가 커미터가 아니고 작성자가 vigilant 모드를 켰다면 Partially verified, 서명 안 한 커밋도 Unverified로 표시된다.
- **웹 커밋**: GitHub 웹 인터페이스에서 만든 커밋은 GitHub이 자동 서명해 Verified로 보이고 GitHub의 공개 키로 검증할 수 있다.
- **검증 기록은 남는다**: 키가 나중에 폐기되거나 만료돼도 커밋은 Verified로 유지된다.
- **주의**: 'Rebase and merge'는 GitHub이 서명할 수 없는 새 커밋을 만들어 검증되지 않는다. 로컬에서 리베이스해 푸시하면 피할 수 있다.
- **강제**: 저장소 관리자는 보호된 브랜치에서 서명된 커밋을 요구해 서명 없거나 검증 안 된 커밋을 막을 수 있다([GitHub 룰셋](#github-rulesets)).
- **한계(문서)**: 검증된 서명은 어느 키가 서명했고 그 키 소유자에게서 온 커밋임을 보여 줄 뿐 **코드가 안전하거나 버그가 없다는 것을 보여 주지 않는다**.
- **에이전트 시사점(제안)**: AI 에이전트가 커밋할 때는 에이전트 전용 키·앱으로 서명해 사람의 커밋과 구분되게 하고(출처 추적), 서명 필수로 임의 신원 사칭을 막는다. 단 서명만으로 변경 내용의 안전을 믿지 않고 [필수 상태 검사](#required-status-checks)와 리뷰를 함께 둔다.

## 그림으로 보기
```mermaid
flowchart TD
  C["커밋 + 서명 (GPG/SSH/S-MIME)"] --> V{"GitHub 검증"}
  V -->|"성공"| OK["Verified 배지"]
  V -->|"실패"| UN["Unverified"]
  N["서명 없음"] --> NS["상태 없음"]
```
```mermaid
flowchart LR
  S["서명"] --> A["작성자·출처 확인 가능"]
  S -.->|"보증하지 않음"| Q["코드 품질·안전"]
```

## 예시
SSH로 서명하는 설정 예: `git config gpg.format ssh`, `git config user.signingkey ~/.ssh/id_ed25519.pub`, `git config commit.gpgsign true`. 보호 브랜치에서 서명 요구를 켜면 서명 없는 커밋이 든 PR은 병합이 막힌다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 서명된 커밋 | 누가 만들었는지 검증 |
| [필수 상태 검사](#required-status-checks) | 코드가 CI를 통과하는지 |
| vigilant 모드 | 서명 안 된 커밋을 더 엄격하게 표시 |
| [GitHub 룰셋](#github-rulesets) | 서명 필수를 강제하는 틀 |

## 더 읽을거리
- [About commit signature verification (GitHub Docs)](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification) — 서명 방식·상태·한계(열어서 확인).
