# segments 제너레이터 주의

> faster-whisper의 `model.transcribe()`는 전사 결과를 **지연 실행되는 제너레이터**로 돌려준다. 그래서 `segments, info = model.transcribe(...)`만 호출하면 거의 일하지 않은 것처럼 **즉시 끝나고**, `for segment in segments`로 순회해야 비로소 전사가 진행된다.

## 쉽게 말하면
식당에서 "주문 넣었어요" 하고 영수증만 받은 상태와 같다. 요리는 손님이 접시를 하나씩 달라고 할 때마다 한 접시씩 만들어진다. 아무도 달라고 하지 않으면 주방은 가만히 있다. 코드에서 "접시를 달라"는 행동이 `for`로 순회하는 것이다.

## 자세히
(faster-whisper README와 `faster_whisper/transcribe.py` 소스 직접 확인, 2026-12-11.)
- **공식 경고**: README는 `transcribe`가 제너레이터를 반환하므로 **순회할 때만 전사가 시작**된다고 쓰고, 즉시 완료시키려면 `list()`로 감싸라고 안내한다.
- **소스 확인**: `WhisperModel.transcribe`의 반환 타입은 `Tuple[Iterable[Segment], TranscriptionInfo]`이고 docstring은 "a generator over transcribed segments"와 `TranscriptionInfo`를 돌려준다고 적는다. 메서드 자체는 `yield`가 없는 일반 함수이고, 첫 번째 원소는 `generate_segments(...)`라는 **제너레이터 함수**의 결과다. VAD로 구간을 자른 경우 시간 복원용 제너레이터로 한 번 더 감싼다.
- **흔한 실수**
  1. `segments, info = model.transcribe("a.mp3")` 직후 시간을 재고 "너무 빠르다"고 착각(실제 전사는 아직 시작 전).
  2. 순회를 한 번 끝낸 뒤 **같은 `segments`를 다시 순회**하면 비어 있다(제너레이터는 소진됨). 두 번 쓰려면 `segments = list(segments)`로 먼저 저장.
  3. 순회하지 않고 `info`만 쓰고 종료 → 전사가 한 번도 실행되지 않음. `info`(언어 감지 결과·길이)는 순회 전에도 쓸 수 있다.
- **장점**: 긴 오디오에서 **첫 구간부터 바로 결과를 받아** 진행률 표시·스트리밍 저장이 가능하고, 전체를 메모리에 올리지 않아도 된다.
- **대응 요령**: 결과를 파일로 쓸 때는 순회 안에서 한 줄씩 쓰거나 `list()`로 한 번 모은다. 속도 측정은 순회가 끝난 시점까지 포함한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["transcribe 호출"] --> R["제너레이터 + info 반환<br/>전사 아직 안 함"]
  R --> I["for 순회 시작"]
  I --> S["구간 1 전사 후 반환"]
  S --> S2["구간 2 전사 후 반환"]
```
```mermaid
flowchart TD
  G["segments 제너레이터"] --> A["첫 순회: 전사 진행"]
  A --> E["소진됨"]
  E --> B["두 번째 순회: 빈 결과"]
  G --> L["list로 저장"] --> K["여러 번 재사용 가능"]
```

## 예시
```python
from faster_whisper import WhisperModel
model = WhisperModel("small", compute_type="int8")
segments, info = model.transcribe("meeting.mp3")  # 아직 전사 안 함
print(info.language)                              # 순회 없이도 가능
segments = list(segments)                         # 여기서 전사 실행
for s in segments:
    print(f"[{s.start:.1f}-{s.end:.1f}] {s.text}")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 제너레이터 | 필요할 때 하나씩 계산하는 지연 실행 |
| 리스트 | 전부 계산해 메모리에 담음, 재사용 가능 |
| [배치 전사](#whisper-batched-transcription) | 구간을 묶어 병렬 처리하는 속도 기법 |
| [CTranslate2](#ctranslate2) | 아래에서 실제 연산을 수행하는 엔진 |

## 더 읽을거리
- [SYSTRAN/faster-whisper README](https://github.com/SYSTRAN/faster-whisper) — 제너레이터 경고 문구, 직접 읽음.
- [faster_whisper/transcribe.py (소스)](https://github.com/SYSTRAN/faster-whisper/blob/master/faster_whisper/transcribe.py) — 반환 타입과 docstring, 직접 읽음.
