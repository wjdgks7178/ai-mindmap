# Whisper

> OpenAI가 공개한 **다국어 음성 인식(ASR) 모델**. 인터넷에서 모은 약 **68만 시간**의 음성-자막 데이터로 "약한 감독(weak supervision)" 학습을 해, 별도 미세조정 없이도 여러 환경에서 안정적으로 동작한다.

## 쉽게 말하면
말소리를 글로 받아 적는 속기사 AI다. 깨끗한 데이터를 조금 쓰는 대신, 사람이 완벽히 검수하지는 않은 방대한 자막 데이터를 잔뜩 읽혀 사투리·잡음·여러 언어에 두루 강하게 만들었다. 모델 크기가 여러 가지라 노트북부터 GPU 서버까지 고를 수 있다.

## 자세히
- **논문**(Radford 외, "Robust Speech Recognition via Large-Scale Weak Supervision", arXiv 2212.04356, 2022-12, 초록 직접 확인 2026-12): 약 **680,000시간**의 다국어·다과제(multitask) 음성과 인터넷 전사로 학습. 저자 주장: 표준 벤치마크에서 **제로샷**으로 잘 동작해 이전의 완전 지도학습 결과와 자주 겨루고, 사람 수준의 정확도·강건성에 근접한다. 모델과 추론 코드를 공개했다.
- **모델 크기**(공식 GitHub README 직접 읽음; large 대비 상대 속도 기준):

| 모델 | 파라미터 | 필요 VRAM(대략) | 상대 속도 |
|---|---|---|---|
| tiny | 39M | ~1GB | ~10× |
| base | 74M | ~1GB | ~7× |
| small | 244M | ~2GB | ~4× |
| medium | 769M | ~5GB | ~2× |
| large | 1550M | ~10GB | 1× |
| turbo | 809M | ~6GB | ~8× |

- **다국어·영어 전용**: 여섯 크기 모두 다국어판이 있고, 영어 전용(`.en`)은 tiny·base·small·medium에만 있다(작은 모델에서 이득이 크다). **turbo**는 large-v3의 최적화판으로 정확도를 조금 내주고 전사 속도를 높였으며 **번역 과제로는 학습되지 않았다**. 영어로의 번역(`--task translate`)은 tiny~large를 쓰고 품질은 medium·large를 권장한다.
- **사용**: `whisper audio.mp3 --model turbo`, 언어 지정은 `--language Korean`처럼.
- **주의점**: 인식 결과에 환각(없는 말 생성)이 생길 수 있고([ASR 환각](#asr-hallucination)), 한국어 평가에서는 띄어쓰기·숫자 표기 등의 정규화 문제가 점수를 흔든다([ASR 평가 정규화](#asr-text-normalization)). 현재 최신 버전·후속 모델은 이 글에서 확인하지 않았다(공식 저장소 확인).

## 그림으로 보기
```mermaid
flowchart LR
  A["오디오 30초 구간"] --> S["로그 멜 스펙트로그램"]
  S --> E["인코더(트랜스포머)"]
  E --> D["디코더: 토큰 생성"]
  D --> T["텍스트: 전사 / 번역 / 언어 감지"]
```

## 예시
```bash
pip install -U openai-whisper
whisper meeting.mp3 --model turbo --language Korean
```
회의 녹음 1시간을 turbo로 전사하고, 제품명이 틀린 부분은 [핵심 용어 정확도](#key-term-accuracy)로 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Whisper | 오픈 가중치 다국어 ASR |
| 클라우드 ASR API | 서비스형, 맞춤 어휘·실시간 기능 제공 |
| turbo | large-v3 최적화, 속도↑·번역 미지원 |
| [ASR](#asr-speech-recognition) | 상위 개념 |

## 더 읽을거리
- [Whisper 논문 (arXiv 2212.04356)](https://arxiv.org/abs/2212.04356) — 약한 감독 학습.
- [openai/whisper GitHub](https://github.com/openai/whisper) — 모델 표와 사용법.
