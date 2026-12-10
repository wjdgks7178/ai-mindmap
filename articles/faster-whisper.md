# faster-whisper

> faster-whisper는 **OpenAI Whisper 음성 인식 모델을 빠른 추론 엔진 CTranslate2로 다시 구현한 오픈소스 파이썬 라이브러리**다. 같은 정확도에서 최대 약 4배 빠르고 메모리를 적게 쓴다고 README가 밝힌다.

## 쉽게 말하면
같은 번역가(Whisper)를 쓰되, 번역 작업 환경을 더 효율적으로 바꿔 같은 시간에 더 많은 녹음을 처리하게 만든 것이다. 결과 품질은 그대로이고 처리 속도와 메모리가 개선된다.

## 자세히
(SYSTRAN/faster-whisper README 직접 확인, 2026-12-10. 벤치마크는 README 기재 값이며 환경에 따라 다르다.)
- **정의**: Whisper를 **CTranslate2**(트랜스포머 추론 엔진)로 재구현. 8비트 양자화로 CPU·GPU 모두 효율을 더 높일 수 있다.
- **벤치마크(13분 오디오, large-v2, RTX 3070 Ti, README)**: openai/whisper fp16 **2분 23초**·VRAM 4708MB, faster-whisper fp16 **1분 3초**·4525MB, int8 59초·**2926MB**, `batch_size=8` fp16 **17초**·6090MB. CPU(small 모델, 8스레드): openai/whisper fp32 6분 58초, faster-whisper fp32 2분 37초, int8 1분 42초. whisper.cpp도 비슷하게 빠른 편이다.
- **요구 사항**: Python 3.9 이상. **FFmpeg 설치가 필요 없다**(오디오 디코딩에 PyAV가 FFmpeg 라이브러리를 포함). GPU는 CUDA 12용 cuBLAS와 cuDNN 9 필요(최신 ctranslate2 기준, CUDA 11·cuDNN 8 환경은 구버전 ctranslate2로 우회).
- **사용법**: `WhisperModel("large-v3", device="cuda", compute_type="float16")` 후 `model.transcribe("audio.mp3", beam_size=5)`. 반환 `segments`는 **제너레이터**라 순회할 때 비로소 실행된다(`list(segments)`로 완료).
- **기능**: **배치 추론**(`BatchedInferencePipeline`, `batch_size=16`), **Distil-Whisper** 호환(distil-large-v3), 단어 단위 타임스탬프(`word_timestamps=True`), **Silero VAD 필터**(`vad_filter=True`로 무음 구간 제거).
- **용도**: 회의 녹취, 영상 자막, 팟캐스트 전사. 로컬에서 돌려 데이터 외부 반출이 필요 없다는 장점이 있다. 정확도 평가는 [WER](#wer)로 한다.
- 대안: whisper.cpp(CPU·엣지), 호스팅 API. 선택은 속도·비용·개인정보에 따라 정한다(일반).

## 그림으로 보기
```mermaid
flowchart LR
  A["오디오 파일"] --> V["VAD 필터<br/>무음 제거"]
  V --> M["faster-whisper<br/>CTranslate2"]
  M --> S["세그먼트 + 시간"]
  S --> T["자막·전사 텍스트"]
```
```mermaid
flowchart TD
  P["속도·메모리 개선"] --> P1["CTranslate2 추론 엔진"]
  P --> P2["8비트 양자화"]
  P --> P3["배치 처리"]
```

## 예시
```python
from faster_whisper import WhisperModel
model = WhisperModel("large-v3", device="cpu", compute_type="int8")
segments, info = model.transcribe("meeting.mp3", vad_filter=True, language="ko")
for s in segments:
    print(f"[{s.start:.1f}-{s.end:.1f}] {s.text}")
```
사내 회의 녹음을 노트북 CPU에서 int8로 전사한 뒤 요약 에이전트에 넘긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Whisper](#whisper) | 원본 모델과 OpenAI 구현 |
| faster-whisper | 같은 모델을 CTranslate2로 가속한 구현 |
| whisper.cpp | C++ 구현, CPU·엣지에 강함 |
| [WER](#wer) | 전사 정확도를 재는 지표 |

## 더 읽을거리
- [SYSTRAN/faster-whisper (GitHub)](https://github.com/SYSTRAN/faster-whisper) — 벤치마크·사용법·VAD, 직접 읽음.
