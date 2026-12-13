# 실패→통과 테스트 채점 (FAIL_TO_PASS)

> SWE-bench는 모델이 만든 코드 수정(패치)을 **두 종류의 테스트**로 채점한다. **FAIL_TO_PASS**는 수정 전엔 실패하고 정답 수정 후엔 통과하는 테스트(이슈가 고쳐졌는지), **PASS_TO_PASS**는 수정 전후 모두 통과하는 테스트(기존 기능이 안 깨졌는지)다. 둘 다 통과해야 "해결"이다.

## 쉽게 말하면
자동차 수리 후 검수와 같다. "고장 났던 브레이크가 이제 작동하는가"(FAIL_TO_PASS)와 "원래 잘 되던 전조등·와이퍼가 여전히 되는가"(PASS_TO_PASS)를 둘 다 확인해야 수리 완료다.

## 자세히
(OpenAI "Introducing SWE-bench Verified", SWE-bench 논문 초록(arXiv 2310.06770), SWE-bench 평가 가이드를 2026-12-13에 읽었다.)
- **SWE-bench란(논문 초록)**: 12개 인기 파이썬 저장소의 실제 GitHub 이슈와 그 풀 리퀘스트에서 만든 **2,294개** 소프트웨어 공학 문제. 코드베이스와 이슈 설명을 받아 모델이 코드를 고쳐 이슈를 해결하는 과제다. 논문 시점의 최고 모델 Claude 2가 **1.96%**만 해결했다고 한다(2023년, 지금과 다르다).
- **두 테스트 묶음(OpenAI 글)**
  - **FAIL_TO_PASS**: PR의 해결 코드가 **추가되기 전엔 실패하고 추가된 뒤엔 통과**하는 단위 테스트. 편집이 보고된 이슈를 **실제로 고쳤는지** 확인한다.
  - **PASS_TO_PASS**: PR이 병합되기 **전후 모두 통과**하는 테스트. 편집이 **기존의 관련 없는 기능을 깨지 않았는지** 확인한다.
  - **판정**: 모델의 편집을 두 묶음에 모두 돌려 FAIL_TO_PASS가 통과하면 이슈 해결, PASS_TO_PASS가 통과하면 다른 것이 망가지지 않음을 뜻한다. **둘 다 통과해야 완전한 해결**이다. 에이전트는 이 테스트를 **보지 못한다.**
- **평가 흐름(평가 가이드)**: 패치를 저장소에 적용하고 **Docker 컨테이너**에서 프로젝트의 테스트를 실행한다. 결과는 **resolved**(필요한 테스트를 통과), **unresolved**(테스트가 돌았지만 통과 못함), **error**(`report.json`이 안 생김: 패치 적용 실패, 컨테이너 미기동, 시간 초과). 예측 파일은 JSONL로 `instance_id`, `model_name_or_path`, `model_patch`를 담는다. 실행은 `python -m swebench.harness.run_evaluation --dataset_name ... --predictions_path ... --max_workers ... --run_id ...`.
- **테스트 기반 채점의 한계(OpenAI 글)**: Verified를 만든 이유가 바로 이것이다. 일부 FAIL_TO_PASS 테스트가 **너무 좁거나 이슈와 무관**해 유효한 해법을 부당하게 떨어뜨리고(61.1%가 그런 테스트로 표시), 일부 이슈 설명은 불충분했다(38.3%). 점수는 테스트의 품질에 의존한다([리더보드 읽는 법](#leaderboard-reading)).

## 그림으로 보기
```mermaid
flowchart TD
  P["모델의 패치"] --> A["저장소에 적용"]
  A --> F{"FAIL_TO_PASS 통과?<br/>이슈가 고쳐졌나"}
  F -->|"예"| G{"PASS_TO_PASS 통과?<br/>기존 기능 무사한가"}
  G -->|"예"| R["resolved"]
  F -->|"아니오"| U["unresolved"]
  G -->|"아니오"| U
```
```mermaid
flowchart LR
  B["수정 전"] -->|"FAIL"| X["수정 후 PASS = FAIL_TO_PASS"]
  B2["수정 전"] -->|"PASS"| Y["수정 후 PASS = PASS_TO_PASS"]
```

## 예시
```bash
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path preds.jsonl --max_workers 4 --run_id test1
```
- 어떤 패치가 이슈를 고치지만 다른 기능을 깨면 FAIL_TO_PASS는 통과해도 PASS_TO_PASS에서 실패해 unresolved다.
- 교육 소재: 간단한 함수의 버그 수정에서 "고쳐졌나" 테스트와 "안 깨졌나" 테스트를 직접 나눠 적어 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [SWE-bench Verified](#swe-bench-verified) | 사람이 검증한 500개 하위 집합 |
| [리더보드 읽는 법](#leaderboard-reading) | 점수를 읽을 때 확인할 조건 |
| 단위 테스트 | 코드 일부 검증. FAIL_TO_PASS는 이슈별로 고른 단위 테스트 묶음 |
| [인수 기준](#acceptance-criteria) | 기능이 완료됐는지의 조건. 테스트가 그 자동 검증 |

## 더 읽을거리
- [Introducing SWE-bench Verified (OpenAI)](https://openai.com/index/introducing-swe-bench-verified/) — 두 테스트 묶음과 판정(직접 읽음).
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv 2310.06770)](https://arxiv.org/abs/2310.06770) — 2,294개, 초기 결과(초록 직접 읽음).
- [SWE-bench 평가 가이드](https://www.swebench.com/SWE-bench/guides/evaluation/) — Docker 하네스와 결과 분류(직접 읽음).
