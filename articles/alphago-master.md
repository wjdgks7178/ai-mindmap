# AlphaGo Master

> 2016년 말~2017년 AlphaGo의 개선판. 온라인에서 프로 기사에게 60전 전승했고, 2017년 5월 세계 1위 커제에게 3-0으로 이겼다.

## 쉽게 말하면
이세돌을 이긴 AlphaGo(Lee)보다 한 단계 더 강해진 버전이다. 익명 계정 "Master"로 온라인 대국을 벌이다 모두 이기고 나서야 정체가 알려졌다.

## 자세히
(Wikipedia 「AlphaGo」, 「AlphaGo Zero」 기준)
- **AlphaGo Lee**: 2016년 3월 서울에서 이세돌 9단에게 4-1 승. 이세돌이 이긴 4국이 공식 대국에서 인간의 유일한 승리다.
- **Master 온라인 대국**: 2016년 12월~2017년 1월, "Master" 계정이 최상위 프로와의 온라인 60전 전승. 커제를 상대로 3승 포함. DeepMind가 업데이트된 AlphaGo임을 확인했다.
- **Future of Go Summit**: 2017년 5월 세계 랭킹 1위 커제에게 3-0. 중국위기협회가 AlphaGo에 프로 9단을 수여.
- **강도**: Lee보다 약 3점(돌 3개) 강하다고 서술된다.
- **Zero와의 관계**: AlphaGo Zero는 약 21일에 Master 수준에 도달했고 최종적으로 100전 89승으로 Master를 넘었다. Elo 추정 Master 약 4,858 대 Zero 5,185(Wikipedia 목록).
- **은퇴**: 서밋 이후 DeepMind는 AlphaGo를 은퇴시키고 팀을 해산해 다른 AI 연구에 집중했다.
- Master는 사람 기보로 시작한 계열이고, Zero는 [백지 상태 학습](#tabula-rasa-learning)으로 이를 넘어섰다는 점이 의의다.

## 그림으로 보기
```mermaid
flowchart LR
    L["Lee<br/>2016.3 이세돌 4-1"] --> M["Master<br/>2017.5 커제 3-0"] --> Z["Zero<br/>Master에 89-11"]
```

```mermaid
flowchart TB
    S["2016.12–2017.1"] --> O["온라인 60전 전승"]
    O --> K["2017.5 Future of Go Summit"]
    K --> R["AlphaGo 은퇴"]
```

## 예시
- AI 역사 강의의 연표: 2016 Lee → 2017 Master → 2017 Zero.
- "익명 계정으로 공개 검증" 사례로 소개.

## 헷갈리는 것과 비교
| 버전 | 특징 |
|---|---|
| Lee | 이세돌 상대, TPU 48개 |
| Master | 온라인 60전 전승, 커제 3-0 |
| [AlphaGo Zero](#alphago-zero) | 사람 데이터 없이 학습, Master 능가 |
| AlphaZero | 체스·쇼기·바둑 범용 |

## 더 읽을거리
- [AlphaGo (Wikipedia)](https://en.wikipedia.org/wiki/AlphaGo) — 대국 기록
- [AlphaGo Zero (Wikipedia)](https://en.wikipedia.org/wiki/AlphaGo_Zero) — Master와의 비교
