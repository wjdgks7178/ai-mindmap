# WMT 공유 과제

> 해마다 열리는 기계번역 학회(Conference on Machine Translation, WMT)에서 여러 팀이 **같은 데이터와 같은 평가 방식**으로 번역 시스템을 겨루는 대회. 번역 품질뿐 아니라 번역 평가 지표와 품질 추정 같은 하위 과제도 함께 다뤄, 번역 평가 연구의 표준 시험장 역할을 한다.

## 쉽게 말하면
달리기 대회처럼 모든 선수가 같은 트랙에서 뛰어야 기록을 비교할 수 있다. WMT는 같은 문장을 모든 팀에게 주고 같은 방식으로 채점해, "어느 번역 시스템이 더 나은가"뿐 아니라 "어떤 자동 채점표가 사람 판단과 잘 맞는가"까지 겨룬다.

## 자세히
(출처: WMT 2024 공식 페이지(statmt.org/wmt24) 열람 2026-12-31, Graham 외 2013 논문. 이후 연도의 변화는 확인하지 못했다.)
- **WMT 2024**: 제9회 Conference on Machine Translation. 2024년 11월 15~16일 미국 마이애미에서 EMNLP 2024와 함께 열렸고, 공유 과제 평가 기간은 2024년 6~7월이었다.
- **과제 목록(2024)**: 일반 번역(예전 이름 News task), 스페인 저자원 언어 번역, 저자원 인도 언어 번역, **Metrics**(자동 평가 지표), 채팅 번역, 생의학 번역, 번역 테스트 스위트, Open Language Data, **Quality Estimation**(정답 없이 번역 품질 추정), 영어→저자원 멀티모달 번역, 비반복 번역, 특허, 문학 번역.
- **사람 평가의 변천(논문 설명)**: 초기에는 유창성과 적절성을 따로 점수화했다([적절성과 유창성](#adequacy-fluency)). 그 뒤 "어느 번역이 더 나은가"를 묻는 순위 매기기를 썼고, 평가자 간 일치도가 낮다는 문제가 이어졌다. 이를 개선하려는 연구가 0~100 연속 점수의 [직접 평가(DA)](#direct-assessment)이다. 도입 연도는 자료마다 2016년·2017년으로 달라 확인하지 못했다.
- **WMT가 하는 일**: ① 시스템 순위(사람 평가) 공개 ② 평가 지표가 사람 점수와 얼마나 맞는지 검증 ③ 데이터 공개로 재현 가능한 비교 제공. [SacreBLEU](#sacrebleu)는 WMT 평가 세트를 자동으로 받아 쓰는 도구를 제공한다.
- **주의**: 표의 과제 이름과 구성은 해마다 바뀐다. 최신 연도는 해당 연도 공식 페이지를 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    D["공통 평가 데이터"] --> T["참가 팀 번역 시스템"] --> O["번역 출력"]
    O --> H["사람 평가 DA 등"]
    O --> M["자동 지표 BLEU·COMET 등"]
    H --> C["지표 vs 사람 점수 비교<br/>Metrics 과제"]
    M --> C
```

```mermaid
flowchart TD
    W["WMT 2024"] --> A["일반 번역"]
    W --> B["Metrics"]
    W --> C["Quality Estimation"]
    W --> D["저자원·특수 도메인"]
```

## 예시
- `sacrebleu -t wmt17 -l en-de -i out.txt`처럼 WMT 평가 세트를 불러 채점한다.
- 교육: 연도별 WMT 일반 번역 과제의 순위를 비교하며 "자동 지표 순위와 사람 순위가 다를 수 있는" 사례를 찾아보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WMT 공유 과제 | 번역 시스템·지표 대회 |
| [DUC](#duc-conference) | 요약 쪽 NIST 평가 대회(2001~2007) |
| [직접 평가](#direct-assessment) | WMT가 쓴 사람 평가 방식 |
| [SacreBLEU](#sacrebleu) | WMT 세트로 BLEU를 재현 가능하게 계산하는 도구 |
| Quality Estimation | 정답 번역 없이 번역 품질을 예측하는 과제 |

## 더 읽을거리
- [WMT 2024 (Ninth Conference on Machine Translation)](http://www2.statmt.org/wmt24/) — 과제 목록·일정.
- [Continuous Measurement Scales in Human Evaluation of Machine Translation (2013)](https://aclanthology.org/W13-2305/) — WMT 사람 평가의 일치도 문제.
