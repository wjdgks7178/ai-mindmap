# 시드 기록 양식

> 실험 로그에 **난수 시드 값뿐 아니라 그 시드가 쓰인 난수원, 결정적 연산 설정, 라이브러리·하드웨어 버전**을 한 묶음으로 적는 양식이다. 시드 숫자만 적으면 같은 결과를 재현하는 데 부족하기 때문이다.

## 쉽게 말하면
요리 대회 기록지에 "소금 약간"만 적으면 재현이 안 된다. 어느 소금을 몇 g, 어떤 불로, 어떤 냄비로 했는지까지 적어야 한다. 시드도 "시드=42"만이 아니라 어디에 어떻게 적용했고 어떤 기계에서 돌렸는지까지 써야 한다.

## 자세히
출처: PyTorch 재현성 노트 2.15판(직접 읽음). 양식 항목은 이 문서의 설정 목록을 기록 항목으로 옮긴 제안이다.
- **문서가 말하는 설정(= 기록할 대상)**
  - `torch.manual_seed(0)`: PyTorch의 CPU·CUDA 난수 생성기를 시드. 앱 시작 시 한 번.
  - `random.seed(0)`: 사용자 정의 연산이 Python `random`을 쓸 때.
  - `np.random.seed(0)`: 전역 NumPy 난수. NumPy `Generator`를 쓰는 라이브러리는 **따로 일관되게 시드**.
  - **DataLoader**: 시드된 `torch.Generator`와 워커 시드 함수. 문서의 코드: `worker_seed = torch.initial_seed() % 2**32`로 NumPy와 `random`을 시드하고, `g = torch.Generator(); g.manual_seed(0)`을 `generator=g`, `worker_init_fn=seed_worker`로 전달.
  - `torch.use_deterministic_algorithms(True)`: 결정적 구현을 쓰고 알려진 비결정 연산에서는 오류. SDPA 백엔드에서 강제하려면 `warn_only=False`.
  - `torch.backends.cudnn.benchmark = False`(실행마다 다른 알고리즘 선택 방지), `torch.backends.cudnn.deterministic = True`(cuDNN 알고리즘만 결정적으로).
- **문서가 경고하는 한계(= 함께 적을 맥락)**: 릴리스·커밋·플랫폼 사이의 완전한 재현은 보장되지 않고, 같은 시드라도 CPU와 GPU 결과가 다를 수 있으며, 결정적 설정은 느려질 수 있다. SDPA 백엔드마다 수치가 비트 단위로 같지 않다.
- **양식(제안)**
  ```yaml
  run_id: exp-2026-11-30-a
  seeds: {global: 0, dataloader_generator: 0, data_split: 17, hpo: 3}
  seeded_sources: [torch.manual_seed, random.seed, numpy.seed, dataloader_generator, worker_init_fn]
  determinism: {use_deterministic_algorithms: true, warn_only: false,
                cudnn_benchmark: false, cudnn_deterministic: true}
  software: {python: "3.12.x", torch: "x.y.z", cuda: "x.y", image_digest: "sha256:…"}
  hardware: {gpu: "model", driver: "version", n_gpus: 1}
  code_version: "<git commit>"
  data_version: "<dvc/lfs 해시>"
  ```
- **운용 팁**: 시드 목록을 바꿔 여러 번 돌릴 때는 각 실행의 시드를 행으로 기록한다([다중 시드 보고](#multi-seed-reporting)). 컨테이너 다이제스트와 함께 남기면 환경 복원이 쉽다([컨테이너로 환경 고정](#container-environment-pinning)).
- **한계**: 위 CUBLAS 관련 환경 변수 안내는 읽은 페이지에 없어 이 양식에 넣지 않았다. 필요하면 버전별 문서를 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  S["시드 값"] --> L["로그"]
  O["난수원: torch/random/numpy/DataLoader"] --> L
  D["결정적 연산 설정"] --> L
  V["라이브러리·CUDA 버전"] --> L
  H["GPU·드라이버"] --> L
  L --> R["재현 시도 시 참조"]
```
```mermaid
flowchart LR
  A["시드만 기록"] --> X["재현 실패 가능"]
  B["시드+설정+환경 기록"] --> Y["재현 가능성 높음"]
```

## 예시
```python
import random, numpy as np, torch
def seed_everything(seed=0):
    torch.manual_seed(seed); random.seed(seed); np.random.seed(seed)
def seed_worker(worker_id):
    s = torch.initial_seed() % 2**32
    np.random.seed(s); random.seed(s)
g = torch.Generator(); g.manual_seed(0)
loader = torch.utils.data.DataLoader(ds, batch_size=32, num_workers=4,
                                     worker_init_fn=seed_worker, generator=g)
```
- 교육 활용: 시드 기록 양식을 빈칸으로 만든 뒤 팀 실험 하나를 골라 채워 보게 하고, 빠진 항목 때문에 재현이 안 되는 상황을 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 시드 값 | 난수 시작점 |
| 시드 기록 양식 | 시드 + 적용 범위 + 결정적 설정 + 환경 |
| [랜덤 시드 기록](#random-seed-protocol) | 시드를 설정·기록하는 절차 전체 |
| 결정적 알고리즘 설정 | 연산 순서의 비결정성을 줄이는 옵션 |

## 더 읽을거리
- [PyTorch Reproducibility notes (2.15)](https://docs.pytorch.org/docs/2.15/notes/randomness.html) — 시드·결정적 설정·한계(직접 읽음).
