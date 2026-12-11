# 배치 전사

> 배치 전사(batched transcription)는 **긴 오디오를 여러 구간으로 나눠 여러 구간을 한꺼번에(배치로) 모델에 넣어 처리**해 전사 속도를 크게 높이는 방식이다. faster-whisper의 `BatchedInferencePipeline`이 대표적이다.

## 쉽게 말하면
한 시간짜리 녹음을 받아 적는 속기사가 한 명이면 처음부터 끝까지 순서대로 받아 적는다. 녹음을 10분씩 잘라 속기사 8명이 동시에 받아 적고 합치면 훨씬 빠르다. 단, 책상(GPU 메모리)이 8명분 있어야 한다.

## 자세히
(faster-whisper README 벤치마크 직접 읽음, 2026-12-11. 수치는 README 기준, 환경에 따라 다름.)
- **원리**: Whisper는 30초 창 단위로 디코딩한다. 순차 방식은 창을 하나씩 처리하지만, 배치 방식은 **여러 창을 묶어 한 번에** GPU에 넣어 병렬성을 높인다. 구간 경계는 보통 음성 활동 감지(VAD)로 정한다(일반 설명).
- **사용**: `BatchedInferencePipeline(model=model)` 후 `.transcribe(path, batch_size=16)`. README는 이것이 `WhisperModel.transcribe`의 **드롭인 대체**라고 설명.
- **속도 표(GPU, large-v2, beam 5, 13분 오디오, RTX 3070 Ti 8GB)**: openai/whisper fp16 2분23초 / faster-whisper fp16 1분03초 / **batch_size=8 fp16 17초(VRAM 6,090MB)** / int8 batch 8 16초(4,500MB).
- **CPU(small, beam 5, 8 스레드 i7-12700K)**: faster-whisper fp32 2분37초 / batch 8 1분06초 / int8 1분42초 / int8 batch 8 51초.
- **대가**: 배치를 키우면 VRAM·RAM이 늘고(GPU 4,525MB→6,090MB), 구간 경계에서 문맥이 끊겨 말이 중간에 잘리거나 이전 문맥을 못 쓰게 될 수 있다(일반적 특성). 정확도가 중요하면 검증 샘플로 순차와 비교한다.
- **조합**: [int8 양자화](#quantization)로 메모리를 줄이고 배치로 속도를 올리는 조합이 흔하다. [Distil-Whisper](#distil-whisper)와 함께 쓰면 더 빠르다.

## 그림으로 보기
```mermaid
flowchart LR
  A["긴 오디오"] --> V["VAD로 구간 분할"]
  V --> B["구간 묶음<br/>batch_size=8"]
  B --> G["GPU 한 번에 디코딩"]
  G --> S["구간별 텍스트 합치기"]
```
```mermaid
flowchart TD
  S1["순차: 구간1→2→3→4"] --> T1["시간 길다"]
  S2["배치: 1·2·3·4 동시"] --> T2["시간 짧고 메모리 큼"]
```

## 예시
- 코드 예: `from faster_whisper import WhisperModel, BatchedInferencePipeline` → `model = WhisperModel("large-v3", device="cuda", compute_type="float16")` → `pipe = BatchedInferencePipeline(model=model)` → `segments, info = pipe.transcribe("meeting.mp3", batch_size=16)`
- 사내 회의 녹음 100건을 밤새 일괄 전사할 때 큰 배치로 처리 시간을 단축.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 배치 전사 | 여러 구간을 동시에 처리 |
| 순차 전사 | 앞 구간 결과를 문맥으로 쓰며 차례로 처리 |
| 스트리밍 전사 | 실시간으로 조금씩 처리(지연이 핵심) |
| [CTranslate2](#ctranslate2) | 배치와 양자화를 제공하는 엔진 |

## 더 읽을거리
- [SYSTRAN/faster-whisper (GitHub)](https://github.com/SYSTRAN/faster-whisper) — 벤치마크 표와 배치 사용법, 직접 읽음.
