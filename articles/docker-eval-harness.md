# Docker 평가 하네스

> 에이전트가 만든 코드 패치를 **격리된 Docker 컨테이너에서 실제로 실행·테스트해** 채점하는 틀. 어느 컴퓨터에서 돌려도 같은 결과가 나오게 한다.

## 쉽게 말하면
요리 대회에서 모든 참가자에게 똑같은 주방(같은 불·같은 도구)을 빌려주고 심사하는 방식이다. 개인 주방마다 환경이 달라 결과가 달라지는 일을 막는다. 컨테이너가 그 "같은 주방"이다.

## 자세히
(SWE-bench 평가 가이드·사이트, 2026-12-16 확인.)
- SWE-bench는 "일관된 결과를 위한 Docker 기반 평가 하네스"를 제공한다(사이트 소개; 2024-06에 완전 컨테이너화 추가라고 안내).
- 실행: `python -m swebench.harness.run_evaluation --dataset_name princeton-nlp/SWE-bench_Lite --predictions_path <파일> --max_workers 8 --run_id my_run`.
- 예측 파일은 JSONL이며 한 줄마다 `instance_id`(`소유자__저장소-이슈번호`), `model_name_or_path`, `model_patch`(패치 문자열).
- `--cache_level`은 `none|base|env|instance` 중 이미지 캐시 범위를 정한다(각 층의 내용은 해당 가이드가 별도 문서로 안내). 디스크가 부족하면 `base`로 줄이고, `--clean True`로 끝난 뒤 자원을 정리한다.
- 워커 수 예: Lite는 8, 전체는 12(문제가 있으면 줄인다).
- 왜 중요한가: 컨테이너 안에서 패치를 적용하고 [FAIL_TO_PASS·PASS_TO_PASS](#pass-to-pass-regression) 테스트를 돌려 결과를 낸다. 평가 환경이 달라 점수가 흔들리는 문제를 줄인다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 에이전트
  participant 하네스
  participant 컨테이너
  에이전트->>하네스: model_patch 제출
  하네스->>컨테이너: 이미지 실행·패치 적용
  컨테이너->>컨테이너: 테스트 실행
  컨테이너-->>하네스: 통과 여부 로그
  하네스-->>에이전트: resolved 판정
```

## 예시
```bash
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path preds.jsonl --max_workers 8 --run_id test1
```
- 사내 평가: 내 저장소를 Docker 이미지로 고정하고, 에이전트 패치를 그 안에서만 실행한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평가 하네스 | 채점·실행 틀(환경 고정) |
| 에이전트 스캐폴드 | 모델을 감싸 도구를 쥐여 주는 틀 |
| 샌드박스 | 위험 코드를 가두는 목적; 하네스는 재현성도 목적 |

## 더 읽을거리
- [SWE-bench 평가 가이드](https://www.swebench.com/SWE-bench/guides/evaluation/) — 실행 명령·예측 형식·캐시 옵션.
