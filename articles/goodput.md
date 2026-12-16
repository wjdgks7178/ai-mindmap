# goodput

> **goodput**은 초당 완료된 요청 중 **지연 목표(SLO)를 지킨 것만** 센 처리량이다. 그냥 처리량(throughput)은 느려서 쓸모없어진 응답도 센다.

## 쉽게 말하면
배달 식당이 시간당 10건을 내보내도, 7건이 약속한 30분을 넘겨 식어서 도착했다면 손님이 만족한 건 3건뿐이다. 이 "3건"이 goodput이다. 바쁘게 돌리는 것과 제때 내보내는 것은 다르다.

## 자세히
- 정의(DistServe 블로그): "SLO를 지킨 초당 완료 요청 수". SLO 예: 요청의 90%가 TTFT < 200ms, TPOT < 50ms.
- 예: 초당 10건 완료, 3건만 SLO 충족 → throughput 10, goodput 3.
- DistServe 예(13B 모델, 1 GPU, P90 TTFT 0.4초·TPOT 0.04초): 한 GPU에서 prefill과 decode를 함께 돌리면 TTFT 기준 약 3 rps, TPOT 기준 약 1.6 rps → goodput = min(3, 1.6) = **1.6 rps/GPU**. prefill 2대·decode 1대로 분리하면 min(5.6×2, 10) = 10 rps / 3 GPU ≈ **3.3 rps/GPU**, 약 2배.
- 핵심 아이디어: prefill과 decode를 다른 GPU에 두어 서로의 간섭(긴 prefill이 decode를 막음)을 없앤다(분리 서빙). 논문 평가에서 vLLM 대비 최대 4.48배 goodput(요약 작업).
- 의미: 비용(GPU당 요청 수)과 사용자 만족을 한 숫자로 본다. 처리량만 올리면 [꼬리 지연](#tail-latency-percentiles)이 나빠질 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  A["완료 요청 10건/초<br/>throughput"] --> B{"SLO 충족?"}
  B -->|"예 3건"| C["goodput 3건/초"]
  B -->|"아니오 7건"| D["느려서 가치 낮음"]
```
```mermaid
flowchart LR
  subgraph 혼합["한 GPU에서 혼합"]
    P1["prefill"] -. 간섭 .- D1["decode"]
  end
  subgraph 분리["분리 서빙"]
    P2["prefill GPU"] -->|"KV 캐시 전송"| D2["decode GPU"]
  end
```

## 예시
- 부하 테스트에서 rps를 올리며 "SLO 충족률 90%"가 깨지는 지점을 찾으면 그 직전 rps가 그 서버의 goodput 용량이다.
- GPU 비용 산정: 시간당 비용 ÷ goodput = 지킨 요청 1건당 비용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| throughput | 완료 요청 전부, 지연 무관 |
| goodput | SLO 충족 요청만 |
| [TTFT·ITL](#ttft-itl-metrics) | goodput의 SLO를 구성하는 지표 |
| 지연(latency) | 개별 요청 시간; goodput은 그 합격 개수 |

## 더 읽을거리
- [DistServe 블로그 (Hao AI Lab)](https://haoailab.com/blogs/distserve/) — goodput 정의와 분리 서빙 수치.
