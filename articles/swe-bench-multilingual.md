# SWE-bench 다국어판

> 파이썬 중심의 SWE-bench를 **파이썬 밖의 9개 언어**로 확장한 변형. 300개의 실제 이슈 해결 과제로 구성된다.

## 쉽게 말하면
영어 시험만 잘 보던 학생이 다른 언어 시험에서도 잘하는지 확인하는 것처럼, 코딩 AI가 파이썬 밖(자바, 러스트 등) 코드에서도 이슈를 고치는지 본다.

## 자세히
(SWE-bench Multilingual 공식 페이지, swebench.com, 직접 읽음)
- **규모**: "42개 저장소, 9개 프로그래밍 언어를 대표하는 300개의 SWE-bench 스타일 과제." 언어: C, C++, Go, Java, JavaScript, TypeScript, PHP, Ruby, Rust.
- **구축**: 실제 GitHub 이슈와 그것을 해결한 PR에서 가져왔다. 해당 언어의 인기 저장소를 고르고 SWE-bench 수집 파이프라인을 쓰고 **각 과제를 수동 검증**했다. 저장소 간 의존성이 거의 겹치지 않아 미리 만든 환경 이미지는 쓰지 않았다. 성공 판정은 **fail-to-pass 테스트**(이슈가 고쳐졌다)와 **pass-to-pass 테스트**(기존 동작이 유지된다).
- **보고된 결과**: SWE-agent와 비용 한도 $2.50에서 **Claude 3.7 Sonnet이 다국어판 과제의 약 43%**, SWE-bench Verified에서는 약 **63%**를 해결했다. 작성자는 파이썬 밖에서 개선 여지가 크다는 증거로 본다.
- **한계(페이지 명시)**: 한 모델만 평가, 대부분의 과제가 몇 줄 수정이면 되고, 사람의 난이도 주석이 없다. 이 수치는 2025년 초 모델의 결과이며 현재 모델 점수와 직접 비교할 수 없다.
- **혼동 주의**: **Multi-SWE-bench**(ByteDance 연구진 관련)는 별개의 벤치마크이며 점수를 섞어 쓰면 안 된다(검색 결과로 확인).
- **쓰는 법(해석)**: 내 팀의 주 언어가 파이썬이 아니면 이 변형이나 자체 평가 세트로 확인한다. 단일 점수는 환경에 따라 달라지므로 → [리더보드 격차 회의론](#leaderboard-gap-skepticism).

## 그림으로 보기
```mermaid
flowchart LR
    G["GitHub 이슈 + 해결 PR"] --> V["수동 검증"]
    V --> T["300 과제 · 42 저장소 · 9 언어"]
    T --> E["fail-to-pass + pass-to-pass 테스트로 채점"]
```
```mermaid
flowchart TD
    P["SWE-bench Verified(파이썬): 약 63%"] --> D["격차"]
    M["Multilingual: 약 43%"] --> D
    D --> I["파이썬 밖 개선 여지(작성자 해석)"]
```

## 예시
- Go 서비스 팀: 일반 SWE-bench 점수보다 다국어판의 Go·Java 과제 결과와 자체 저장소 평가를 함께 본다.
- 교육 포인트: 벤치마크의 "범위"(언어·난이도)를 확인하는 습관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SWE-bench | 파이썬 중심 원본 |
| [SWE-bench Verified](#human-validated-benchmark) | 파이썬 사람 검증 500문항 |
| SWE-bench Multilingual | 9개 언어 300문항 |
| Multi-SWE-bench | 별개의 다른 벤치마크 |

## 더 읽을거리
- [SWE-bench Multilingual](https://www.swebench.com/multilingual.html) — 구성·결과·한계(직접 읽음).
