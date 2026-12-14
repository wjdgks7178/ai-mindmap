# 평가 실행 메타데이터 기록

> 평가를 한 번 돌릴 때마다 **점수만이 아니라 "무엇으로 돌렸는지"(모델·설정·프롬프트·평가 세트 버전·실행 시각)를 함께 저장**하는 습관. 나중에 점수가 달라졌을 때 원인을 추적하고 같은 실험을 다시 만들 수 있다.

## 쉽게 말하면
요리 레시피 노트에 "맛 점수 8점"만 적으면 다음에 같은 맛을 못 낸다. "소금 3g, 불 5분, 오븐 온도, 날짜"까지 적어야 한다. 평가 기록도 점수에 조리 조건을 붙여야 쓸모가 있다.

## 자세히
(MLflow Tracking 문서를 2026-12-14에 읽었다. 필드 목록은 이 지도의 제안이다.)
- **기록 도구의 개념(MLflow)**: **Run**(한 번의 실행), **Experiment**(관련 run 묶음), **Parameters**(입력, `log_param`), **Metrics**(점수, `log_metric`), **Tags**(검색용 라벨), **Artifacts**(출력 파일). 데이터셋도 `log_input`으로 실행과 연결해 기록할 수 있다. 실행들은 UI나 `search_runs()`로 비교한다. 문서의 autolog는 일부 ML 프레임워크용이며 LLM 호출 평가는 별도 확인이 필요하다고 한다.
- **평가에 담을 메타데이터(제안)**
  | 분류 | 예 |
  |---|---|
  | 모델 | 제공사, 모델 ID(스냅샷), [system_fingerprint](#system-fingerprint) |
  | 샘플링 | temperature, top_p, seed, max_tokens |
  | 프롬프트 | 프롬프트 버전 또는 해시, 시스템 프롬프트 |
  | 데이터 | 평가 세트 이름·버전·행 수·해시 |
  | 채점 | 채점 방식·채점 모델·루브릭 버전 |
  | 실행 | 시작·종료 시각, 반복 번호, 코드 커밋 해시 |
  | 결과 | 평균, 표준오차, 실패·거절 건수, 비용·토큰 |
- **원칙**: 기록은 **자동**으로(코드 안에서), 실행 직전에 만든다. 사람이 나중에 적으면 빠진다.
- **저장 형식**: MLflow 같은 도구가 없어도 실행마다 JSON 한 개와 결과 jsonl을 같은 폴더에 두면 충분하다.
- **활용**: 두 실행의 차이를 `diff`로 비교해 바뀐 필드만 본다. 이 필드들은 [같은 날 짝지은 비교](#same-day-paired-comparison)와 [여러 번 돌려 보고](#run-multiple-times-report-range)의 근거가 된다.

## 그림으로 보기
```mermaid
flowchart TD
  R["평가 실행"] --> M["메타데이터<br/>모델·설정·프롬프트·세트"]
  R --> S["점수·오차"]
  R --> O["원본 출력 jsonl"]
  M --> L["한 폴더/한 run에 저장"]
  S --> L
  O --> L
```
```mermaid
flowchart LR
  A["점수 변화 발견"] --> B["두 실행 메타데이터 비교"] --> C["바뀐 필드 = 후보 원인"]
```

## 예시
```python
import json, hashlib, datetime
meta = {
  "model": MODEL, "fingerprint": resp.system_fingerprint,
  "temperature": 0, "seed": 1234,
  "prompt_hash": hashlib.sha1(PROMPT.encode()).hexdigest()[:8],
  "dataset": "faq_eval_v3", "n": 500,
  "started": datetime.datetime.utcnow().isoformat(),
}
json.dump(meta, open(f"runs/{run_id}/meta.json", "w"), ensure_ascii=False, indent=1)
```
- 교육 소재: 평가 결과표 옆에 "조리 조건" 열을 붙이는 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 메타데이터 | 실행 조건 기록 |
| 메트릭 | 결과 점수 |
| 아티팩트 | 출력 파일 등 큰 산출물 |
| [평가 재현성](#eval-reproducibility) | 이 기록이 가능하게 하는 목표 |

## 더 읽을거리
- [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/) — run·parameter·metric·tag·artifact 개념(직접 읽음).
