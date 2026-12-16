# 분리 서빙 (prefill·decode 분리)

> LLM 추론의 두 단계, **prefill(프롬프트 처리)과 decode(토큰 생성)를 서로 다른 GPU에 나눠** 서로의 방해를 없애고 단계별로 자원을 최적화하는 서빙 구조.

## 쉽게 말하면
주방에서 재료 손질(prefill)과 볶기(decode)를 한 사람이 번갈아 하면 손질 때문에 볶는 요리가 늦어진다. 손질 담당과 요리 담당을 따로 두면 각자 속도가 안정된다. 대신 손질한 재료를 건네는 수고(KV 캐시 전송)가 든다.

## 자세히
(DistServe 블로그, 2026-12-16 확인.)
- 아이디어: prefill과 decode를 **다른 GPU**에서 실행해 decode가 들어오는 prefill에 지연되는 **간섭**을 없애고, 단계마다 **다른 자원 배분·병렬화 전략**을 쓴다.
- KV 캐시 전송: 두 GPU 사이 KV 캐시 이동 비용은 고속 링크로 **대부분 숨길 수 있다**고 글은 말한다.
- 수치(글, 13B 모델·P90 TTFT 0.4초·P90 TPOT 0.04초 SLO 예): 혼합 방식 [goodput](#goodput)은 GPU 1대 1.6 rps. prefill 2대 + decode 1대로 분리하면 10 rps / 3 GPU ≈ 3.3 rps/GPU(약 2배). 평가에서 vLLM 대비 요약 작업에서 **최대 4.48배 goodput**.
- 한계(일반 설명): 구성(몇 대씩 나눌지)과 네트워크 대역이 성능을 좌우하고, 소규모 배포에서는 복잡도가 이득을 넘을 수 있다. 위 수치는 논문 실험 환경 기준이다.
- 대안: [chunked prefill](#chunked-prefill)은 한 GPU 안에서 prefill을 쪼개 decode와 섞는 방식.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청"] --> P["prefill GPU<br/>프롬프트 처리"]
  P -->|"KV 캐시 전송"| D["decode GPU<br/>토큰 생성"]
  D --> O["응답"]
```

## 예시
- 긴 문서 요약(긴 입력, 짧은 출력)처럼 prefill이 무거운 서비스에서 효과가 크다는 것이 평가 결과의 방향이다.

## 헷갈리는 것과 비교
| 방식 | 특징 |
|---|---|
| 혼합(colocated) | 한 GPU에서 둘 다, 간섭 발생 |
| 분리 서빙 | GPU 분리, 전송 비용 |
| chunked prefill | 한 GPU에서 쪼개 섞기 |

## 더 읽을거리
- [DistServe 블로그](https://haoailab.com/blogs/distserve/) — 분리 서빙과 goodput.
