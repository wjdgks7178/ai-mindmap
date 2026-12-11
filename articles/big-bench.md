# BIG-Bench

> Beyond the Imitation Game Benchmark. 약 450명이 132개 기관에서 만든 **204개 과제**로 구성된 협업형 대규모 언어 모델 평가 모음(2022). 창발 능력 논쟁의 핵심 데이터로 쓰였다. 저장소는 현재 보관(읽기 전용) 상태.

## 쉽게 말하면
학교 시험이 국어·수학 몇 과목뿐이라면, BIG-Bench는 전국 교사 450명이 각자 "AI가 이건 못 풀걸?" 하는 문제를 내서 모은 거대한 문제은행이다. 언어학, 어린이 발달, 수학, 상식, 생물, 물리, 사회적 편향, 소프트웨어까지 다양하다.

## 자세히
- **논문**: "Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models"(arXiv 2206.04615). 204개 과제, 약 450명 저자, 132개 기관.
- **평가 대상**: OpenAI GPT 계열, Google 밀집 트랜스포머, Switch식 희소 트랜스포머로 수백만~수천억 파라미터. 인간 전문 평가자의 기준선도 포함.
- **초록의 주요 발견**: 규모가 커지면 정확도와 보정(calibration)이 좋아지지만 절대 수준과 인간 대비로는 여전히 약하다. 모델 종류별 성능은 비슷하되 희소 모델이 약간 유리. 매끄럽게 오르는 과제는 지식·암기 의존, 갑자기 "돌파"하는 과제는 다단계이거나 깨지기 쉬운 지표를 쓰는 경향. 모호한 맥락에서는 규모가 커질수록 사회적 편향도 커지는 경향(프롬프트로 완화 가능).
- **BIG-bench Lite(BBL)**: JSON 과제 24개로 줄인 대표 부분집합. 평가 비용이 훨씬 싸고 리더보드가 있다(README). BIG-bench Hard는 이 README에는 언급이 없다(별도 연구에서 파생된 부분집합으로 알려졌으나 여기서 확인하지 못함).
- **과제 정의**: JSON 과제는 `task.json`에 입력/목표 쌍 또는 선택지 점수(`target_scores`), 프로그램 과제는 `task.py`의 `evaluate_model`에서 `generate_text()`·`cond_log_prob()`로 모델에 여러 번 질의. 지표 예: `exact_str_match`와 `preferred_score`.
- **오염 방지**: 과제 파일의 canary 문자열은 수정하지 않는다(학습 데이터에 섞이는 것을 추적).
- **의의와 한계**: 창발 논의의 재료였지만 같은 데이터가 [지표 선택 효과](#metric-choice-effect) 반론의 재료도 되었다. 현재는 더 어려운 후속 벤치마크가 많아 포화된 과제가 늘었다(일반적 상황 설명).

## 그림으로 보기
```mermaid
flowchart TB
    B["BIG-bench<br/>204개 과제"] --> L["BIG-bench Lite<br/>24개 JSON 과제"]
    B --> J["JSON 과제<br/>task.json"]
    B --> P["프로그램 과제<br/>task.py"]
    J --> M["exact_str_match 등 지표"]
    P --> M
```

## 예시
새 모델을 빠르게 훑고 싶을 때 BBL 24개 과제만 돌려 보고, 이상한 점이 보이면 전체 과제로 확대한다. 사내 평가셋을 만들 때도 "입력/정답 쌍 JSON + 지표 지정" 구조를 참고할 만하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BIG-bench | 과제 모음. 협업형·다양성 |
| MMLU | 57과목 객관식 지식 시험(일반 설명) |
| [창발 능력](#emergent-abilities) | BIG-bench 결과로 논의된 현상 |
| [예측 불가 능력 향상](#unpredictable-capability-gains) | 창발 주장이 던지는 위험 논점 |

## 더 읽을거리
- [BIG-bench (arXiv 2206.04615)](https://arxiv.org/abs/2206.04615) — 초록 열어서 읽음
- [google/BIG-bench (GitHub)](https://github.com/google/BIG-bench) — README, BBL, 과제 정의(열어서 읽음)
