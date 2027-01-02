# FlashAttention

> FlashAttention은 어텐션을 수학적으로 똑같은 결과(exact)로 계산하면서 GPU 메모리 입출력을 줄여 더 빠르고 메모리를 덜 쓰게 만든 구현이다.

## 쉽게 말하면
요리사가 재료를 창고(느린 메모리)에서 매번 가져오는 대신 작업대(빠른 메모리) 위에서 한 번에 처리하고 결과만 창고에 넣는 것과 같다. 요리 결과는 같은데 왔다 갔다 하는 시간이 줄어든다.

## 자세히
저장소 README(Dao-AILab/flash-attention) 기준:
- 이름 그대로 "빠르고 메모리 효율적인 **정확한** 어텐션". 근사(approximation)가 아니다.
- 메모리 사용이 시퀀스 길이에 **선형**(표준 어텐션은 제곱). README는 길이 2K에서 10배, 4K에서 20배 메모리 절감을 보고한다.
- 버전: FA2(주력, 2배 빠르다고 변경 기록에 서술), FA3(베타, Hopper GPU, FP16/BF16 + FP8 forward), FA4(CuTeDSL, Hopper·Blackwell).
- 하드웨어: FA2는 Ampere·Ada·Hopper(A100, RTX 4090, H100), fp16/bf16. Linux, PyTorch 2.2+. 설치는 `pip install flash-attn --no-build-isolation`(컴파일이 무거워 `MAX_JOBS` 제한 권장).
- GPT 학습이 HF 기본 구현 대비 3~5배, A100당 최대 225 TFLOPs/s라고 보고(저자 주장).
- 긴 컨텍스트 모델·긴 문서 처리의 비용을 낮추는 기반 기술이다. [어텐션 마스크](#attention-mask)의 인과 옵션(`causal=True`)도 지원한다.

## 더하기: 온라인 softmax로 타일링이 정확한 이유 (2027-01-02 보강)
- softmax는 행 전체의 합이 필요해 보이지만, 키 블록을 하나씩 처리하며 **현재 최댓값 m과 합 l을 갱신**(이전 누적값에 exp(m_old−m_new)를 곱해 보정)하면 마지막에 정확히 같은 결과가 나온다(일반 알고리즘).
- **직접 확인(numpy)**: L=256, d=16, 키 블록 64개씩 4번에 나눠 계산 → 표준 어텐션과 최대 차이 **6.1e-16**(동일). 한 번에 만든 점수 조각은 256×64 = 16,384개로 전체 행렬 256×256 = 65,536개의 1/4. L이 커질수록 차이가 커진다([제곱 메모리](#attention-quadratic-memory)).
- **논문 보고(Dao 등, arXiv 2205.14135)**: IO 인식 정확 어텐션+타일링으로 BERT-large 학습 15%(MLPerf 1.1 대비), GPT-2(길이 1K) 3배, Long-Range Arena 2.4배 빨라졌고, 길이 16K(Path-X)·64K(Path-256)에서 우연 수준을 넘는 최초의 트랜스포머라고 주장(저자 보고).
- 같은 발상의 **재계산**은 [체크포인팅](#activation-checkpointing)에서도 쓰인다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 표준
    S1["Q·K 전체 점수표를<br/>느린 메모리에 저장"] --> S2["softmax"] --> S3["V와 곱"]
  end
```
```mermaid
flowchart LR
  T["타일로 쪼갬"] --> F["빠른 메모리에서<br/>점수·softmax·V곱 한번에"] --> O["결과만 저장"]
```

## 예시
```python
from flash_attn import flash_attn_func
# q, k, v: (batch, seqlen, nheads, headdim)
out = flash_attn_func(q, k, v, causal=True)
```
Hugging Face 등에서는 `attn_implementation="flash_attention_2"` 옵션으로 켜는 경우가 많다(이번에 열어 본 문서에는 없음, 일반 사용법).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FlashAttention | 계산 방식 최적화, 결과 동일 |
| 희소·선형 어텐션 | 계산 자체를 근사해 줄임 |
| [KV 캐시](#kv-cache) | 이미 계산한 값을 재사용 |
| [양방향 어텐션](#bidirectional-attention) | 무엇을 보느냐의 문제, 속도와 별개 |

## 더 읽을거리
- [FlashAttention 논문 (arXiv 2205.14135)](https://arxiv.org/abs/2205.14135) — IO 인식 정확 어텐션.
- [flash-attention (GitHub)](https://github.com/Dao-AILab/flash-attention) — 버전, 지원 하드웨어, 설치·사용 코드.
