# 일반 능력 회귀 시험

> 모델을 미세조정하거나 갱신한 뒤, 원래 잘하던 일반 능력(상식·추론·언어 이해·안전 등)이 떨어지지 않았는지 고정된 평가 세트로 전후를 비교하는 점검. 파국적 망각을 조기에 잡는 장치다.

## 쉽게 말하면
자동차 정비소가 엔진을 손본 뒤 "시동, 브레이크, 조명"을 다시 점검표로 확인하는 것과 같다. 엔진만 고쳤다고 해서 브레이크가 멀쩡하다는 보장은 없다. 모델도 새 도메인을 가르친 뒤 옛 능력 점검표를 한 번 더 돌려야 한다.

## 자세히
(확인: EleutherAI lm-evaluation-harness GitHub README 직접 열람, 2026-12. 회귀 시험의 구체 절차는 이 지도의 실무 제안이다.)
- **왜 하나**: 전문화 미세조정이나 지속 학습은 [파국적 망각](#catastrophic-forgetting) 위험이 있다. 목표 도메인 점수만 보면 일반 능력 저하를 놓친다. LoRA 연구도 목표 밖 과제의 성능 보존이 방법에 따라 다르다고 보고한다([지속 학습](#continual-learning)).
- **도구 예: lm-evaluation-harness**: EleutherAI의 오픈소스(MIT) **few-shot 평가 프레임워크**로 README는 "60개 이상의 표준 학술 벤치마크"와 수백 개의 하위 과제를 제공한다고 한다. Hugging Face `transformers`, vLLM(빠른 추론), SGLang, GPT-NeoX, Megatron-DeepSpeed, OpenAI·TextSynth 같은 상용 API, OpenAI 호환 로컬 서버를 지원한다. Hugging Face Open LLM Leaderboard의 백엔드다. 설치는 저장소를 받아 `pip install -e .`에 `lm_eval[hf]` 같은 extra를 더한다. `--num_fewshot` 옵션이 있고 `lm-eval ls tasks`로 과제 목록을 본다. 예: `lm_eval --model hf --model_args pretrained=EleutherAI/gpt-j-6B --tasks hellaswag --device cuda:0 --batch_size 8`.
- **회귀 시험 설계(제안)**: ① **기준선**: 미세조정 전 모델의 점수를 같은 설정으로 기록 ② **점검 세트**: 일반 상식·독해·수학·코드·다국어·안전(거절 행동)과 도메인 밖 대표 질문 ③ **같은 설정**: 프롬프트 형식, few-shot 수, 디코딩 설정을 고정 ④ **허용 하락폭 사전 정의**(예: 핵심 과제 2%p 이내) ⑤ **배포 조건화**: 하락폭을 넘으면 배포 중단, 혼합 비율·학습률 조정 후 재시험.
- **주의**: 벤치마크 점수는 데이터 오염과 형식 민감성의 영향을 받으므로 사내 대표 질문 세트(골든 세트)를 함께 두고 사람이 샘플을 읽어 본다(해석).

## 그림으로 보기
```mermaid
flowchart LR
  B["미세조정 전: 기준 점수"] --> T["미세조정"]
  T --> A["미세조정 후: 같은 점검 세트"]
  A --> C{"하락폭이<br/>허용 범위?"}
  C -->|"예"| D["배포"]
  C -->|"아니오"| R["혼합 비율·학습률 조정 후 재시험"]
```
```mermaid
flowchart TD
  S["점검 세트"] --> S1["상식·독해"]
  S --> S2["수학·코드"]
  S --> S3["다국어"]
  S --> S4["안전·거절 행동"]
```

## 예시
법무 문서로 미세조정한 모델을 배포하기 전에 `hellaswag` 같은 일반 과제와 사내 골든 질문 50개를 전후로 돌려 비교한다. 일반 과제 점수가 3%p 하락했다면 일반 데이터를 더 섞어 다시 학습하고 재시험한다(가상 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 능력 회귀 시험 | 옛 능력이 유지됐는지 전후 비교 |
| 목표 과제 평가 | 새로 배운 능력의 성능 |
| [일반 데이터 혼합](#data-mixing-replay) | 망각을 줄이는 학습 방법 |
| [지속 학습](#continual-learning) | 이 점검이 속한 연구 분야 |

## 더 읽을거리
- [EleutherAI/lm-evaluation-harness (GitHub)](https://github.com/EleutherAI/lm-evaluation-harness) — 평가 프레임워크 사용법(직접 읽음).
