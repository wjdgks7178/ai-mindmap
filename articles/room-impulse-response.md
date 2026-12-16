# 방 임펄스 응답(RIR)

> 방에서 **짧은 소리(박수·클릭)를 냈을 때 마이크에 기록되는 울림의 모양.** 깨끗한 음성에 RIR을 **합성곱(convolution)**하면 마치 그 방에서 말한 것처럼 울림이 들어가므로, 음성 AI 학습용 데이터 증강에 쓴다.

## 쉽게 말하면
욕실에서 손뼉을 치면 "짝—" 하고 소리가 길게 울린다. 그 울림 패턴이 방의 지문이다. 어떤 말소리든 이 지문과 섞으면(합성곱) 욕실에서 말하는 소리가 된다.

## 자세히
**PyTorch/torchaudio 오디오 증강 튜토리얼**(docs.pytorch.org, 열람 2026-12):
- **합성곱 리버브**: 깨끗한 오디오가 다른 공간에서 녹음된 것처럼 들리게 한다. 튜토리얼은 VOiCES 데이터셋의 RIR을 쓰며, RIR은 **방에서 박수를 쳐서 직접 녹음**할 수도 있다고 설명한다.
- **전처리**: RIR에서 **주된 임펄스 부분**(튜토리얼 예: 약 1.01~1.3초 구간)을 추출하고 **파워로 정규화**한 뒤, 음성과 `torchaudio.functional.fftconvolve()`로 합성곱하면 울리는 음성이 나온다.
- **배경 잡음 섞기**: 잡음을 음성과 **원하는 SNR**로 섞는다. SNR은 신호 파워 대 잡음 파워 비이고 dB로는 10·log10(비). 튜토리얼은 잡음을 음성 길이에 맞게 자르고 `add_noise()`로 **20, 10, 3 dB**를 시험하며, SNR이 낮을수록 더 시끄럽다.
- **직접 실험(내 scipy, 16kHz)**: 샘플 1000에 클릭 하나만 있는 신호를, 0.3초 길이로 지수 감쇠(시정수 0.05초)하는 무작위 RIR(에너지 1로 정규화)과 합성곱하면 **클릭이 1000부터 시작해 약 0.24초 동안 꼬리**가 이어지고(울림), 에너지 합은 1.0으로 보존됨. 잡음 섞기 계산식 `scale = sqrt(Σs² / (Σn²·10^(SNR/10)))`로 10dB를 지정하면 **달성 SNR 10.0dB**로 확인.
- **용도(제안)**: 음성 인식·화자 인식·음성 비서가 **울림이 있는 실제 환경**에서도 잘 작동하도록 학습·평가 데이터에 다양한 RIR과 SNR을 적용. 합성 RIR(이미지 방법 등)과 실측 RIR을 섞는다.
- 한계: 한 RIR은 특정 마이크·음원 위치의 울림이므로 다양성을 위해 여러 RIR이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  S["깨끗한 음성"] --> C["합성곱 fftconvolve"]
  R["RIR: 방의 울림 지문"] --> C
  C --> V["울리는 음성"]
  V --> N["잡음 SNR 지정해 섞기"]
```
```mermaid
flowchart TD
  K["클릭 1번"] --> T["RIR 모양의 긴 꼬리로 퍼짐"]
```

## 예시
```python
import torchaudio.functional as F
reverb = F.fftconvolve(speech, rir_normalized)[..., :speech.shape[-1]]
noisy  = F.add_noise(reverb, noise, snr=torch.tensor([10.0]))
```
- 교육 활용: 박수 소리를 녹음해 RIR 삼아 음성과 합성하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RIR | 방의 울림 특성(필터) |
| 잡음 섞기 | 배경 소음 추가(SNR로 조절) |
| 에코 제거 | 울림을 줄이는 반대 작업 |
| [오디오 잡음 섞기 증강](#audio-noise-mixing-augmentation) | 증강 기법 상위 주제 |

## 더 읽을거리
- [torchaudio: Audio Data Augmentation](https://docs.pytorch.org/audio/stable/tutorials/audio_data_augmentation_tutorial.html) — RIR 합성곱·SNR 섞기.
