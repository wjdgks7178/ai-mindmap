# 스트리밍 데이터셋

> 데이터 전체를 내려받거나 메모리에 올리지 않고, 학습하며 한 조각씩 디스크·네트워크에서 읽어 오는 데이터 로딩 방식. 메모리나 디스크보다 큰 데이터를 쓸 수 있다.

## 쉽게 말하면
넷플릭스는 영화 파일 전체를 받은 뒤 재생하지 않고 보면서 받는다. 스트리밍 데이터셋도 같다. 45테라바이트 말뭉치를 내 노트북에 담을 수 없어도, 학습 루프가 필요한 만큼만 읽어 오면 바로 학습을 시작할 수 있다. 대신 "마지막 데이터 한 건 바로 보기" 같은 임의 접근은 불가능하다. 처음부터 순서대로 읽어야 하기 때문이다.

## 자세히
(확인: Hugging Face Datasets 문서 "Stream" 직접 열람, 2026-12.)
- **언제 유용한가**: 아주 큰 데이터셋의 다운로드를 기다리기 싫을 때, 데이터가 디스크 용량보다 클 때, 샘플 몇 개만 빨리 볼 때. 문서 예: 영어 `HuggingFaceFW/fineweb`은 **45 TB**지만 `load_dataset(..., streaming=True)`로 바로 쓸 수 있다.
- **IterableDataset**: 스트리밍 모드는 일반 `Dataset`이 아닌 `IterableDataset`을 만든다. **반복 학습에 적합하고 임의 접근이 필요한 작업에는 부적합**하다. 마지막 예제를 얻으려면 앞의 모든 예제를 순회해야 한다.
- **로컬 파일도 스트리밍**: Arrow 변환을 기다리지 않고 압축 JSONL 수백 개를 바로 읽을 수 있다. Parquet은 열 단위라 `columns`와 `filters`로 필요한 열만, 조건에 맞는 행만 효율적으로 읽는다.
- **섞기(shuffle)**: `shuffle(seed=42, buffer_size=10_000)`는 버퍼에서 무작위로 뽑고 빈 자리에 새 예제를 채운다(기본 버퍼 1,000). 데이터가 샤드로 나뉘어 있으면 샤드 순서도 섞고 한 번에 최대 10개 샤드로 버퍼를 채워(기본) 섞는 질이 올라간다. 파일이 하나뿐인 Parquet은 `reshard()`로 행 그룹 단위로 나눈 뒤 섞는다. 에폭마다 `set_epoch(epoch)`로 다시 섞는다. 분할(`take`, `skip`)은 순서를 고정하므로 **섞은 뒤에** 한다.
- **샤드**: `num_shards`로 나눠 PyTorch DataLoader의 `num_workers`에 분배한다(예: 샤드 64개, 작업자 4명이면 각 16개). 기존 `Dataset`을 `to_iterable_dataset(num_shards=64)`로 바꾸면 `streaming=True`보다 빠르다.
- **즉석 처리**: `map`, `filter`, `batch`는 스트림이 흐를 때 그때그때 적용된다. 토큰화를 `map(batched=True)`로 붙이는 식.
- **중단·재개**: `state_dict()`와 `load_state_dict()`로 현재 샤드와 샤드 안 위치를 저장해 재개할 수 있다. 재개는 현재 샤드 처음부터 읽어 건너뛰므로 즉시는 아니다. `shuffle`을 쓰면 **버퍼 안 예제는 재개 때 사라지고 새 데이터로 채워진다**.
- **여러 데이터 섞기**: `interleave_datasets`에 `probabilities`(예: 0.8/0.2)를 줘 비율을 정한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["원격·로컬 샤드 파일"] --> B["셔플 버퍼"]
  B --> M["map·filter·batch"]
  M --> T["학습 루프"]
  T -.->|"state_dict 저장"| C["체크포인트"]
```
```mermaid
flowchart TD
  D["데이터 > 메모리·디스크"] --> I["IterableDataset"]
  I --> I1["장점: 즉시 시작·큰 데이터"]
  I --> I2["제약: 임의 접근 불가"]
```

## 예시
FineWeb 영어 부분(45 TB)을 스트리밍으로 열어 `columns=["url","date"]`만 읽으면 본문을 내려받지 않고 메타데이터만 훑을 수 있다. `filters=[("language_score",">=",0.99)]`로 품질 높은 행만 읽을 수도 있다(문서의 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스트리밍 데이터셋 | 읽으면서 사용, 임의 접근 불가 |
| 일반 Dataset(Arrow 메모리 맵) | 내려받아 변환, 임의 접근 가능 |
| [아웃오브코어 학습](#out-of-core-learning) | 메모리보다 큰 데이터를 조각으로 학습하는 방식 전체 |
| 샤딩 | 데이터를 여러 파일 조각으로 나눔 |

## 더 읽을거리
- [Stream (Hugging Face Datasets 문서)](https://huggingface.co/docs/datasets/stream) — 스트리밍·셔플·샤드·체크포인트(직접 읽음, 1차 출처).
