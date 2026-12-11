# 정적 KV 캐시와 torch.compile

> KV 캐시의 크기를 **최대 길이로 미리 고정(pre-allocate)**해 두면 PyTorch의 `torch.compile`로 디코딩 한 스텝을 하나의 최적화된 커널 묶음으로 컴파일할 수 있어, 생성 속도를 최대 약 4배까지 높인다(Hugging Face 문서 기준).

## 쉽게 말하면
회의록을 매번 새 종이에 옮겨 적는 대신 "몇 장짜리"인지 미리 정한 공책을 쓰는 것과 같다. 공책 크기가 변하지 않으니 필기 동작을 기계처럼 자동화(컴파일)할 수 있다. 반대로 종이가 계속 늘어나는 방식은 매번 모양이 달라 자동화가 어렵다.

## 자세히
- **KV 캐시**: 이미 처리한 토큰의 key·value를 저장해 매 스텝 재계산을 피한다. 기본(동적) 캐시는 스텝마다 커져서 텐서 모양이 바뀌므로 `torch.compile`이 매번 다시 컴파일하게 된다.
- **정적 KV 캐시**: 최대 길이로 미리 할당. 모양이 고정되어 `torch.compile`로 커널을 합칠 수 있다. 문서는 "최대 4배" 가속이라고 하되, 모델이 클수록 이득이 작고 하드웨어에 따라 다르다고 단서를 단다.
- **사용(Transformers)**: `model.generation_config.cache_implementation = "static"` 후 `model.forward = torch.compile(model.forward, mode="reduce-overhead", fullgraph=True)`. 멀티턴이나 직접 만든 디코딩 루프는 `StaticCache`를 직접 만들어 `past_key_values`로 전달. 
- **재컴파일 함정**: 배치 크기나 최대 출력 길이가 호출 사이에 바뀌면 캐시가 재초기화되고 다시 컴파일된다. 처음 몇 번 호출은 컴파일 때문에 느리다. 입력은 `pad_to_multiple_of`로 왼쪽 패딩해 길이 종류를 제한하면 재컴파일이 줄어든다. 모델별 지원 여부는 이슈 #28981에서 추적.
- **비용**: 최대 길이만큼 메모리를 미리 쓴다. 짧은 응답이 많은 서비스에선 낭비일 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    subgraph 동적["동적 캐시"]
      D1["스텝마다 길이 증가"] --> D2["모양 변화"] --> D3["compile 재실행"]
    end
    subgraph 정적["정적 캐시"]
      S1["최대 길이 선할당"] --> S2["모양 고정"] --> S3["한 번 컴파일 후 재사용<br/>최대 약 4배"]
    end
```

## 예시
```python
model.generation_config.cache_implementation = "static"
model.forward = torch.compile(model.forward, mode="reduce-overhead", fullgraph=True)
out = model.generate(**inputs, max_new_tokens=256)
```
같은 `max_new_tokens`·배치 크기로 여러 번 호출하는 배치 번역 작업에 적합. 첫 호출은 느리니 워밍업 후 측정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 동적 KV 캐시 | 자라는 캐시, 유연하지만 compile에 불리 |
| [KV 캐시 메모리](#kv-cache-memory) | 크기를 계산해야 하는 대상 |
| [프롬프트 룩업 디코딩](#prompt-lookup-decoding) | 디코딩 단계 수를 줄이는 다른 가속법 |
| FlashAttention | 어텐션 연산 자체를 효율화 |

## 더 읽을거리
- [Transformers: Optimizing inference](https://huggingface.co/docs/transformers/main/en/llm_optims) — 정적 KV 캐시·투기적 디코딩·양자화·연속 배치(열어서 읽음)
