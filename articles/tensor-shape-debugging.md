# 텐서 크기 디버깅 요령

> 딥러닝 에러의 큰 부분은 "모양(shape)이 안 맞음"이다. 에러 메시지의 숫자를 읽고, 문제가 난 층 직전에서 `shape`을 찍어 어긋난 차원을 찾는 것이 기본 요령이다.

## 쉽게 말하면
레고 블록을 끼울 때 "돌기 16개짜리를 구멍 64개짜리에 꽂으려 한다"는 말을 들으면, 어느 블록이 잘못 놓였는지부터 확인하면 된다. 에러 메시지가 이미 두 블록의 크기를 알려 주고 있다.

## 자세히
- **메시지 읽기**(PyTorch 포럼 사례): `mat1 and mat2 shapes cannot be multiplied (128x16 and 64x32)`는 입력이 128×16(배치 128, 특성 16), 가중치가 64×32라는 뜻이다. 입력 (A×B)과 가중치 (C×D)에서 **B = C**여야 한다. 이 사례는 `nn.Linear(64, 32)` 층에 특성 16개짜리 텐서가 들어간 경우였고, 답변자(ptrblck)의 조언은 ① 실패 직전 `input.shape`를 찍기 ② 특성 차원을 층의 `in_features`와 비교하기 ③ 트레이스백의 줄 번호로 해당 층 찾기였다. 원인은 글에서 명시되지 않았고 입력 순서가 바뀐 것으로 *추정*된다.
- **흔한 원인**(검색에서 확인한 스레드들의 패턴): ① 합성곱 출력을 평탄화한 크기와 `in_features`가 다름 ② 사전학습 모델의 마지막 층(`model.fc`)을 바꾸지 않음 ③ 입력의 축 순서(배치, 특성)가 바뀜(전치 필요) ④ 라이브러리 버전 문제(한 답변이 1.9.0의 검사 누락을 언급). 모두 포럼 글이며 공식 문서는 아니다.
- **루틴**: 층마다 모양을 찍는 도우미를 끼워 첫 번째로 이상한 지점을 찾는다. 직접 실행: 입력 (128,16) → fc1 (128,64) → fc2 (128,32)처럼 흐름을 한눈에 볼 수 있다. NumPy는 같은 오류를 `core dimension 0 ... (size 64 is different from 16)`로 알려 준다.
- **조용한 오류 경계**: 에러가 나지 않는 버그가 더 위험하다. [브로드캐스팅](#broadcasting)은 정방 행렬에서 잘못된 축으로도 연산이 되므로, 합·평균에는 `keepdims`를 쓰고 중간 결과의 합이 1인지 등 *불변식*을 확인한다.
- **축 이름 붙이기**: [einsum](#einsum-notation)은 축 이름을 코드에 드러내 오류를 줄인다. 배치 모양은 [어텐션 점수 행렬](#attention-score-matrix-shape)처럼 (배치, 헤드, 질의, 키)로 적어 두는 습관이 좋다.
- **PyTorch 도구(일반 지식)**: 순전파 훅, `torchinfo` 같은 요약 도구, 더미 입력으로 한 번 돌려 보기(dry run).

## 그림으로 보기
```mermaid
flowchart TD
    E["shape 에러 발생"] --> R["메시지의 두 모양 읽기"]
    R --> L["트레이스백으로 층 찾기"]
    L --> P["그 층 직전 shape 출력"]
    P --> C{"특성 차원 = in_features?"}
    C -->|"아니오"| F["축 순서·평탄화·층 정의 수정"]
    C -->|"예"| O["다른 입력 확인"]
```

```mermaid
flowchart LR
    I["입력 128×16"] --> F1["fc1 → 128×64"] --> F2["fc2 → 128×32"]
    I2["입력 128×16"] -.->|"nn.Linear(64,32)에 직접"| X["불일치"]
```

## 예시
```python
def trace(name, x):
    print(f"{name:8s}{tuple(x.shape)}")
    return x
h = trace("input", x)
h = trace("fc1", fc1(h))
h = trace("fc2", fc2(h))
```
- 교육 포인트: "에러 메시지는 범인이 아니라 단서"라는 습관을 만든다. 숫자 두 개만 읽으면 절반은 해결.

## 헷갈리는 것과 비교
| 상황 | 증상 |
|---|---|
| 안쪽 차원 불일치 | 행렬곱 에러(큰 소리) |
| 브로드캐스팅 오해 | 에러 없이 틀린 값(조용함) |
| 배치 축 위치 혼동 | 학습은 되는데 성능 이상 |
| 평탄화 크기 오계산 | `in_features` 불일치 에러 |

## 더 읽을거리
- [PyTorch 포럼: mat1 and mat2 shapes cannot be multiplied (128x16 and 64x32)](https://discuss.pytorch.org/t/runtimeerror-mat1-and-mat2-shapes-cannot-be-multiplied-128x16-and-64x32/158332) — 실제 사례와 ptrblck의 조언.
- [PyTorch 포럼: 같은 에러의 다른 사례](https://discuss.pytorch.org/t/runtimeerror-mat1-and-mat2-shapes-cannot-be-multiplied/201764) — 검색 결과로만 확인(열어 보지 않음).
