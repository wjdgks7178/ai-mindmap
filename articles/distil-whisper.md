# Distil-Whisper

> Distil-Whisper는 Hugging Face가 Whisper를 **지식 증류**로 줄인 음성 인식 모델군이다. 파라미터는 약 절반이고 속도는 5~6배 빠르며, 영어 기준 오류율(WER) 차이는 1%p 안팎이다.

## 쉽게 말하면
큰 스승(Whisper large)이 가르치던 내용을 유능한 제자(작은 모델)가 요점만 배워 오는 것이다. 제자는 책이 얇아 빨리 읽고, 스승이 답한 풀이를 따라 하니 점수도 거의 비슷하다. 대신 가르친 과목(영어)에만 강하다.

## 자세히
(arXiv 2311.00430 초록, Hugging Face distil-large-v3 모델 카드 직접 읽음, 2026-12-11. 수치는 저자·모델 카드 보고.)
- **방법**: 대규모 공개 데이터에서 큰 Whisper가 만든 **의사 라벨**을 쓰되, **WER 휴리스틱**으로 품질 높은 라벨만 남겨 학습(증류).
- **논문 주장**: 5.8배 빠르고 파라미터 51% 감소, 분포 밖(zero-shot) 테스트에서 원본 대비 WER 1% 이내. 소음 같은 어려운 환경 강건성을 유지하고 **긴 오디오의 환각이 적다**. 원본 Whisper와 짝을 이룬 **추측 디코딩**은 출력은 같게 유지하며 약 2배 빠르다.
- **distil-large-v3 모델 카드**: 약 7.56억 파라미터(large-v3는 15.5억), 디코더 층을 줄이고 인코더는 고정. 속도는 large-v3 대비 6.3배라고 주장. WER은 단문 9.7(large-v3 8.4), 순차 장문 10.8(10.0), 청크 장문 10.9(11.0). **영어 전용**이다. 카드에는 더 새로운 distil-large-v3.5가 있다는 안내가 있다(시점에 따라 최신 버전 확인 필요).
- **faster-whisper 연동**: CTranslate2 가중치로 지원되어 `WhisperModel("distil-large-v3", ...)`로 로드, `beam_size=1`을 예시로 쓴다([CTranslate2](#ctranslate2)).
- **장문 처리 선택**: 정확도 우선이면 순차 디코딩, 단일 긴 파일에서 속도 우선이면 청크 디코딩(`chunk_length_s=25`, 순차보다 최대 9배 빠르다고 카드가 설명).
- **언제 못 쓰나**: 한국어 등 다국어 전사에는 영어 전용인 이 모델이 아닌 large-v3 등이 필요하다(다국어 증류 모델은 별도 확인).

## 그림으로 보기
```mermaid
flowchart LR
  T["교사: Whisper large"] --> L["의사 라벨 생성"]
  L --> F["WER로 품질 필터"]
  F --> S["학생: Distil-Whisper 학습"]
  S --> O["작고 빠른 모델"]
```
```mermaid
flowchart TD
  A["Distil 학생 모델<br/>초안 토큰 생성"] --> V["Whisper 교사<br/>검증"]
  V --> R["원본과 같은 출력<br/>약 2배 빠름"]
```

## 예시
- 영어 팟캐스트 대량 전사: distil-large-v3 + faster-whisper(int8, 배치)로 처리 시간 절감.
- 한국어 회의록: distil 영어 전용 모델은 부적합 → 다국어 모델 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Distil-Whisper | 증류로 줄인 영어 전용 모델 |
| 양자화(int8) | 같은 모델의 숫자 정밀도를 낮춤 |
| 추측 디코딩 | 작은 모델 초안 + 큰 모델 검증으로 속도 향상 |
| [지식 증류](#knowledge-distillation) | 이 모델을 만든 학습 기법 |

## 더 읽을거리
- [Distil-Whisper (arXiv 2311.00430)](https://arxiv.org/abs/2311.00430) — 초록 직접 읽음.
- [distil-whisper/distil-large-v3 (Hugging Face)](https://huggingface.co/distil-whisper/distil-large-v3) — 모델 카드, 직접 읽음.
