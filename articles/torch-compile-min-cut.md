# torch.compile의 min-cut 분할

> 컴파일러가 순전파·역전파를 합친 그래프(joint graph)를 보고, **어떤 중간값을 저장하고 어떤 것을 역전파 때 다시 계산할지** 최소 절단(min-cut) 방식으로 자동 결정하는 기법.

## 쉽게 말하면
일일이 "이건 저장, 저건 재계산"이라고 직접 정하는 대신, 전체 설계도를 보고 "싸게 다시 만들 수 있는 부품은 만들고, 만들기 비싼 부품만 창고에 두자"고 자동으로 계산해 주는 물류 관리자다.

## 자세히
(PyTorch AOT Autograd 노트북과 dev-discuss 설명 기준. 아래 API는 functorch 시절 문서이며 실험적이라 현재 이름이 바뀌었을 수 있다.)
- **AOT Autograd**: 순전파와 역전파 그래프를 *실행 전에* 함께 추적한다. 두 그래프가 모두 있으니 재계산·체크포인팅 같은 **joint graph 최적화**가 가능하다.
- **분할기(partitioner)**: joint graph를 순전파·역전파 그래프로 쪼개는 플러그인. 기본 분할기는 순전파의 중간값을 많이 저장해 역전파에 넘긴다. `min_cut_rematerialization_partition`은 저장 vs 재계산을 골라 **융합(fusion)**을 염두에 두고 나눈다(알고리즘 내부는 문서에 없음).
- **문서 예시**: 기본 분할기는 순전파가 텐서 3개(`cos_1`, `add_2`, `cos`)를 내보내는데, min-cut은 2개만 내보내고 역전파에서 `cos`를 `add_2`로부터 다시 계산한다.
- **왜 재계산이 이득인가**: 점별(pointwise) 연산은 메모리 대역폭에 묶여 있어 융합 효과가 크다. 싼 연산만 재계산하면 메모리와 시간이 함께 준다. 반대로 비싼 연산은 저장하는 쪽이 낫다.
- **벤치마크(1024×2048, 같은 실행)**: 역전파 지연 — Eager 1560.5µs, AOT+NNC 기본 909.1µs, +min-cut 791.5µs. 순전파는 거의 같다(713.9 vs 712.2µs). 문서가 든 이유는 순전파 출력·역전파 입력 감소와 융합의 결합.
- **수동 방식과의 관계**: [선택적 체크포인팅](#selective-activation-checkpointing)은 사용자가 정책을 쓰는 방식이고, min-cut은 컴파일러가 정하는 방식이다. 전체 메모리 그림은 [학습 GPU 메모리](#gpu-memory-budget-training).

## 그림으로 보기
```mermaid
flowchart LR
    J["순전파+역전파<br/>joint graph"] --> P["분할기"]
    P --> F["순전파 그래프"]
    P --> B["역전파 그래프"]
    F -->|"저장할 텐서만 전달"| B
```

```mermaid
flowchart TD
    D["기본 분할기:<br/>3개 저장"] --> M["min-cut:<br/>2개 저장 + 1개 재계산"]
    M --> R["메모리↓ 역전파 시간↓<br/>(점별 연산 융합)"]
```

## 예시
```python
# 문서의 노트북 방식(functorch 시절 API, 실험적)
aot_function(fn, fw_compiler, bw_compiler,
             partition_fn=min_cut_rematerialization_partition)
```
(직접 실행하지 않았다. 이 환경에 PyTorch가 없다.)
- 교육 포인트: 같은 계산도 "어디서 저장하고 어디서 다시 계산하느냐"가 속도와 메모리를 동시에 바꾼다.

## 헷갈리는 것과 비교
| 개념 | 결정 주체 | 단위 |
|---|---|---|
| [선택적 체크포인팅](#selective-activation-checkpointing) | 사용자 정책 | 연산 |
| min-cut 분할 | 컴파일러 | joint graph의 텐서 |
| 일반 체크포인팅 | 사용자 | 블록 |
| 기본 분할기 | 컴파일러(보수적) | 많이 저장 |

## 더 읽을거리
- [AOT Autograd optimizations (functorch 노트북)](https://docs.pytorch.org/functorch/stable/notebooks/aot_autograd_optimizations.html) — joint graph, min-cut 재계산, 벤치마크.
- [dev-discuss: How does torch.compile work with autograd?](https://dev-discuss.pytorch.org/t/how-does-torch-compile-work-with-autograd/1621) — 검색 결과 요약으로만 확인(본문은 열어 보지 않음).
