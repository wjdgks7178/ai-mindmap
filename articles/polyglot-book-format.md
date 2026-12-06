# Polyglot 북 형식

> 체스 엔진의 오프닝 북을 담는 가장 널리 쓰이는 공개 이진 파일 형식(.bin). 항목 하나가 16바이트이고, 국면의 해시 키로 정렬되어 있어 이진 탐색으로 빠르게 찾는다.

## 쉽게 말하면
도서관 색인 카드다. 카드 한 장은 "이 국면(주소 번호)에서는 이 수를 이 비중으로 추천"이라고 적혀 있고, 카드는 주소 번호 순으로 정렬돼 있다. 현재 국면의 번호를 계산해 찾으면 바로 추천 수가 나온다.

## 자세히
- **항목 구조**(Harm Geert Muller의 형식 문서): 16바이트 = 64비트 key + 16비트 move + 16비트 weight + 32비트 learn. 정수는 big-endian(상위 바이트 먼저). 항목은 key 오름차순으로 정렬 → 이진 탐색.
- **Zobrist key**: 781개 숫자 표에서 값을 XOR해 만든다. 기물 768(= 64×기물종류+8×줄+파일, 종류는 흑폰 0부터 백킹 11), 캐슬링 4, 앙파상 8(파일별, 옆에 폰이 있을 때만 반영 — FEN과 다름), 차례 1(백 차례일 때).
- **수 인코딩**(16비트): 0~2비트 도착 파일, 3~5 도착 줄, 6~8 출발 파일, 9~11 출발 줄, 12~14 승급(0 없음, 1 나이트, 2 비숍, 3 룩, 4 퀸). 0(a1a1)은 무효. 캐슬링은 킹→룩 칸(예: e1h1)으로 저장.
- **weight**: 수의 품질(보통 승·무 기반). 0이면 두지 않는다. 무작위 선택 시 확률은 해당 수 weight ÷ 그 국면 북 수들의 weight 합.
- **배경**: PolyGlot은 Fabien Letouzey가 만든 어댑터. 1.4판에 간단한 bin 북 구현이 있다. 2018년부터 XBoard/WinBoard에서 퇴출 예정(UCI2WB 사용). 다른 형식으로 ABK(Arena), CTG(ChessBase)가 있다.
- **일반 특성**: 텍스트 북(EPD·PGN)은 읽기 쉽지만 크고 느리고 weight가 보통 없다. 이진 북은 작고 빠르다. 북은 직접 만들거나 기보 모음·엔진 평가로 만든다.

## 그림으로 보기
```mermaid
flowchart LR
    B["현재 국면"] --> Z["Zobrist key 계산"]
    Z --> S["정렬된 북을 이진 탐색"]
    S --> W["weight 비례 무작위 선택"]
    W --> M["북 수"]
```

```mermaid
flowchart TD
    E["16바이트 항목"] --> K["key 8B"]
    E --> V["move 2B"]
    E --> G["weight 2B"]
    E --> L["learn 4B"]
```

## 예시
- 북에서 e2e4 weight 60, d2d4 weight 30이면 e2e4를 약 67%, d2d4를 33% 확률로 선택해 대국마다 변화를 준다.
- 교육 포인트: "구조화된 지식 저장(키→값, 정렬 색인)"의 실물 사례. 벡터DB 이전의 고전 색인과 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Polyglot .bin | 공개·단순·16바이트 항목 |
| CTG | ChessBase 전용 |
| ABK | Arena용 |
| [오프닝 북](#opening-book) | 상위 개념 |
| [엔드게임 테이블](#endgame-tablebase) | 종반 저장 |

## 더 읽을거리
- [Polyglot book format (H.G. Muller)](http://hgm.nubati.net/book_format.html) — 항목·키·수 인코딩 명세.
- [Opening Book (Chessprogramming wiki)](https://www.chessprogramming.org/Opening_Book) — 북 개요와 형식 비교.
