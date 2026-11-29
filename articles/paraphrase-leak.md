# 패러프레이즈 유출

> 시험 문제의 표현만 바꾸거나 번역한 사본이 학습 데이터에 섞이는 오염이다. 글자열이 달라서 [13-gram 시험 세트 필터](#test-set-filtering-13gram) 같은 겹침 검사를 통과한다.

## 쉽게 말하면
수능 문제를 숫자와 말투만 바꿔 문제집에 실으면, 시험 문제와 "글자"는 다르지만 같은 문제다. 학생이 풀이를 외웠다면 점수는 실력이 아니다. 글자 일치만 보는 검사는 이 사본을 놓친다.

## 자세히
- **근거 논문**: Yang 외, "Rethinking Benchmark and Contamination for Language Models with Rephrased Samples"(arXiv 2311.04850, 2023-11). 문자열 일치(n-gram) 기반 정리는 불충분하다고 주장한다.
- **실험**: 13B 모델을 MMLU 시험 문제의 바꿔 쓴 버전으로 학습시켰더니 MMLU 85.9점이 나왔고, 이 사본은 n-gram 검사에 걸리지 않았다(LMSYS 블로그 2023-11-14).
- **번역도 통한다**: 다른 언어로 옮긴 문제도 n-gram을 빠져나간다. 임베딩 유사도(multi-qa BERT)도 번역본에서는 실패했다.
- **탐지법(LLM decontaminator)**: ① 시험 문항마다 임베딩으로 유사한 학습 문항 top-k 검색 → ② GPT-4 같은 강한 LLM이 "바꿔 쓴 것인가"를 판정. 저자들의 200쌍 MMLU 테스트에서 오탐 없이 F1이 가장 높았다(수치는 그림에만 있음).
- **실제 발견**: StarCoder-Data는 HumanEval 독스트링·정답 파일을 지웠는데도 바꿔 쓴 HumanEval 샘플이 남았다. CodeAlpaca 같은 GPT 생성 합성 데이터에도 사본이 있었고, MATH는 자체 train/test 간 겹침이 있었다. 논문은 RedPajama·StarCoder에서 HumanEval의 8~18%가 겹친다고 추정한다(논문 주장).
- **한계**: LLM 판정은 비용이 들고 판정 모델의 실수가 있다. 저자들은 매번 새로 내는 일회용 시험을 대안으로 제안한다.

## 그림으로 보기
```mermaid
flowchart LR
  T["시험 문항"] --> P["바꿔 쓰기·번역"] --> D["학습 데이터에 혼입"]
  D --> N{"13-gram 겹침 검사"}
  N -->|"글자 다름"| Z["통과 = 유출 놓침"]
```
```mermaid
flowchart TD
  Q["시험 문항"] --> E["임베딩 top-k 검색"] --> J["LLM이 사본 여부 판정"] --> R["제거 후보 목록"]
```

## 예시
- 사내 평가 문항을 학습·미세조정 데이터와 대조할 때, 문자열 검색 뒤에 임베딩 검색과 LLM 판정까지 돌려 본다.
- 교육 활용: "점수가 높은 모델 = 똑똑한 모델인가?"를 벤치마크 오염 사례로 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 패러프레이즈 유출 | 의미는 같고 표현만 다른 사본 |
| [13-gram 시험 세트 필터](#test-set-filtering-13gram) | 글자열이 겹쳐야 잡힘 |
| [사후 오염 검사](#post-hoc-contamination-check) | 학습 후 모델 쪽에서 점검 |

## 더 읽을거리
- [Rethinking Benchmark and Contamination (arXiv 2311.04850)](https://arxiv.org/abs/2311.04850) — 원 논문.
- [LMSYS: Catch me if you can!](https://lmsys.org/blog/2023-11-14-llm-decontaminator) — 방법·사례 요약(열어 확인).
- [llm-decontaminator (GitHub)](https://github.com/lm-sys/llm-decontaminator) — 공개 도구.
