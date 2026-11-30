# 컨테이너로 환경 고정

> 파이썬 패키지 버전만 고정하면 OS와 시스템 라이브러리(CUDA, libc 등)는 여전히 바뀔 수 있다. **컨테이너 이미지의 베이스를 다이제스트(`@sha256:…`)로 고정**하면 OS부터 시스템 라이브러리까지 같은 환경을 다시 만들 수 있다. 대가는 보안 패치 자동 반영을 포기하는 것이므로 자동 업데이트 PR이나 스캐너와 함께 쓴다.

## 쉽게 말하면
요리 레시피에 재료 이름만 적는 대신 "그 상점의 3월 5일 제조번호 12345 밀가루"까지 적는 것이다. 상점이 같은 이름으로 몰래 다른 밀가루를 팔아도 영향을 받지 않는다. 단, 상점이 안전 문제를 고친 새 밀가루를 내놓아도 자동으로 못 받는다.

## 자세히
출처: Docker 공식 문서 "Building best practices"(직접 읽음). 파이썬 레벨 고정은 [환경 고정](#environment-pinning) 참고.
- **태그는 가변**: 문서 표현으로 "이미지 태그는 변경 가능해서 게시자가 태그를 새 이미지로 바꿀 수 있다." `3.21` 같은 태그가 시점에 따라 다른 빌드가 되어, 같은 Dockerfile도 다른 베이스를 쓸 수 있다.
- **다이제스트는 고정**: `@sha256:` 다이제스트로 고정하면 게시자가 태그를 바꿔도 같은 이미지 내용을 보장한다.
  ```dockerfile
  FROM alpine:3.21@sha256:a8560b36e8b8210634f77d9f7f9efd7ffa463e380b75e2e74aff4511df3ef88c
  ```
  문서는 이것이 공급망 무결성을 크게 높이고 사용한 정확한 이미지 버전의 **감사 기록**을 남긴다고 설명한다.
- **트레이드오프**: 다이제스트를 직접 찾아 갱신해야 하는 수작업이 생기고, "자동 보안 수정을 받지 못한다". 문서는 이것이 대개 원하는 기능이라고 덧붙인다.
- **자동화**
  - **Docker Scout**: 기본 정책 "No outdated base images"가 최신이 아닌 고정 이미지를 표시한다. 비준수 상태를 돌려주어 이미지 업데이트가 필요함을 알린다. CLI의 `docker scout recommendations`로 업데이트 후보를 볼 수 있다.
  - **Dependabot**: `package-ecosystem: "docker"`로 설정하면 베이스 이미지 태그와 다이제스트를 일정에 맞춰 갱신하는 PR을 올린다. 변동 태그보다 갱신이 검토·추적되는 장점.
  - Renovate는 이 문서에 언급이 없다.
- **재현 가능한 ML 환경을 위한 구성(제안)**
  1. 베이스 이미지: CUDA 포함 이미지를 다이제스트로 고정.
  2. 파이썬 의존성: 해시까지 포함한 락 파일(`pip --require-hashes` 또는 락 도구)로 고정.
  3. 이미지 자체: 빌드한 이미지에 불변 태그(커밋 해시)를 달고 레지스트리에 푸시하며 실험 기록에 이미지 다이제스트를 적는다.
  4. 하드웨어·드라이버: 컨테이너는 호스트 커널과 GPU 드라이버까지는 고정하지 못하므로 별도 기록한다([시드 기록 양식](#seed-logging-template)).
- **한계**: 같은 이미지라도 CPU 아키텍처·드라이버·GPU 모델이 다르면 수치가 달라질 수 있다([GPU 학습의 비결정성](#nondeterministic-gpu-training)). 고정한 이미지가 오래되면 취약점이 쌓이므로 정기 갱신 일정이 필요하다.

## 그림으로 보기
```mermaid
flowchart TD
  A["FROM alpine:3.21 (태그)"] --> B["시점에 따라 다른 이미지"]
  C["FROM alpine:3.21@sha256:…"] --> D["항상 같은 이미지"]
  D --> E["대신 보안 패치 자동 반영 없음"]
  E --> F["Dependabot·Scout로 갱신 PR·알림"]
```
```mermaid
flowchart LR
  P["pip 해시 고정: 파이썬 패키지"] --> R["재현 가능한 환경"]
  I["이미지 다이제스트: OS·시스템 라이브러리"] --> R
  H["드라이버·GPU 기록"] --> R
```

## 예시
```dockerfile
FROM python:3.12-slim@sha256:<다이제스트>
COPY requirements.lock .
RUN pip install --require-hashes -r requirements.lock
```
```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "docker"
    directory: "/"
    schedule: { interval: "weekly" }
```
- 교육 활용: 같은 `FROM python:3.12-slim` 태그가 날짜별로 다른 다이제스트를 가리키는 것을 `docker buildx imagetools inspect`로 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 태그 | 가변 포인터, 같은 이름이 다른 이미지를 가리킬 수 있음 |
| 다이제스트 | 이미지 내용 해시, 불변 |
| pip 해시 고정 | 파이썬 패키지 파일의 무결성 |
| 컨테이너 고정 | OS·시스템 라이브러리까지 포함한 환경 고정 |
| [환경 고정](#environment-pinning) | 라이브러리 버전·해시 고정의 개요 |

## 더 읽을거리
- [Docker: Building best practices](https://docs.docker.com/build/building/best-practices/) — 태그 가변성, 다이제스트 고정, Scout·Dependabot(직접 읽음).
