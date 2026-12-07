# Jupyter IOPub 데이터 한도

> Jupyter 서버가 노트북으로 보내는 출력 데이터(IOPub 채널)의 초당 양을 제한하는 안전장치. 큰 시각화가 안 뜨면 이 한도 때문일 수 있다.

## 쉽게 말하면
수도관에 유량 제한 밸브가 달려 있어, 한꺼번에 너무 많은 물(출력)을 보내면 잠가 버린다. Facets Dive처럼 수만 개 점의 데이터를 한 번에 화면으로 보내려면 이 밸브를 더 열어 줘야 한다.

## 자세히
(Facets 저장소 안내와 jupyter-server 설정 문서 기준)
- **Facets의 안내**: 큰 Dive 시각화를 Jupyter에서 쓰려면 노트북 서버를 IOPub 데이터 전송률 한도를 올려 시작해야 한다(예: `--NotebookApp.iopub_data_rate_limit=10000000`). 이 안내는 구형 NotebookApp 시절 설정명이다.
- **현재 설정**(jupyter-server 문서): `ZMQChannelsWebsocketConnection`의 설정들이 현행이다.

| 설정 | 기본값 | 의미 |
|---|---|---|
| `iopub_data_rate_limit` | 1,000,000 | iopub로 보낼 스트림 출력의 최대 바이트/초 |
| `iopub_msg_rate_limit` | 1,000 | 최대 메시지 수/초 |
| `rate_limit_window` | 3 | 한도를 검사하는 시간 창(초) |

- **구 설정 지위**: `ServerApp.iopub_data_rate_limit` 등 세 설정은 문서에 **폐기(deprecated)** 로 표시되며 위 클래스의 설정으로 바꾸라고 적혀 있다. 폐기된 쪽의 기본값은 0.0으로 표시된다. `limit_rate`가 True(기본)여야 제한이 켜진다. 구 값이 새 설정으로 어떻게 대응되는지는 문서에 없다.
- **증상**(일반적 설명): 한도를 넘으면 노트북에 "IOPub data rate exceeded" 경고가 뜨고 출력이 끊긴다.
- **실행 예**(해석, 문서 이름 기반이며 이 루틴에서 Jupyter를 실행해 확인하진 않음): `jupyter lab --ZMQChannelsWebsocketConnection.iopub_data_rate_limit=10000000`.
- **주의**: 한도를 크게 올리면 브라우저·서버에 부담이 되므로 필요한 만큼만 올린다. 원격 서버에서는 대역폭도 고려한다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    K["커널 출력"] --> I["IOPub 채널"] --> L{"초당 한도 이내?"}
    L -->|예| B["브라우저에 표시"]
    L -->|아니오| X["출력 중단·경고"]
```

```mermaid
flowchart TB
    S["설정 변경"] --> O["구: NotebookApp/ServerApp.iopub_data_rate_limit<br/>폐기"]
    S --> N["현행: ZMQChannelsWebsocketConnection.iopub_data_rate_limit"]
```

## 예시
- 수만 점 Dive 시각화가 빈 화면일 때 한도를 10,000,000으로 올려 서버 재시작.
- 큰 데이터프레임 `print`가 중간에 끊길 때도 같은 원인(데이터 양 초과).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 데이터 전송률 한도 | 초당 바이트 제한 |
| 메시지 전송률 한도 | 초당 메시지 수 제한 |
| 노트북 메모리 | 커널 RAM, 별개 문제 |
| [Facets Dive](#facets-dive) | 이 한도가 문제 되기 쉬운 도구 |

## 더 읽을거리
- [Jupyter Server 전체 설정](https://jupyter-server.readthedocs.io/en/latest/other/full-config.html) — 현행/폐기 설정과 기본값
- [Facets (PAIR-code)](https://pair-code.github.io/facets/) — Jupyter 사용 맥락
