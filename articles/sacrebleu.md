# SacreBLEU

> BLEU 점수를 **어느 연구실에서 계산해도 같은 값이 나오도록** 토큰화·전처리 설정을 고정하고, 사용한 설정을 문자열(시그니처)로 남겨 주는 파이썬 도구. 번역 논문의 BLEU 비교가 사과와 오렌지가 되는 것을 막는다.

## 쉽게 말하면
같은 마라톤 기록이라도 코스 길이를 각자 재면 비교할 수 없다. SacreBLEU는 "코스를 이렇게 재자"는 공식 줄자와, 어떤 줄자를 썼는지 적어 두는 기록표(시그니처)를 함께 준다.

## 자세히
(출처: SacreBLEU GitHub 저장소 README 열람 2026-12-31.)
- **왜 필요한가**: BLEU 구현마다 토큰화와 옵션이 달라 같은 번역도 점수가 꽤 달라진다. SacreBLEU는 기본값을 정해 논문 간 일관성을 높인다. WMT 등 표준 평가 세트를 자동으로 받아 전처리한다.
- **시그니처**: 실행 때 설정을 기록한 문자열이 출력된다. 예: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.0.0`. 저자는 논문에 이 문자열을 함께 적으라고 권한다. 서로 다른 시그니처의 점수는 직접 비교하면 안 된다.
- **사용 예**: `sacrebleu -t wmt17 -l en-de -i output.detok.txt`(평가 세트 이름 지정 채점), `sacrebleu --list`(세트 목록), `-b`(점수만 출력). v2.0.0부터 출력 기본이 JSON이고 `-f text`로 이전 형식을 쓴다.
- **지표**: BLEU 외에 chrF/chrF++, TER도 계산하고, 두 시스템 차이가 유의한지 부트스트랩·근사 무작위화 검정을 지원한다.
- **토큰화기**: 기본 `13a`(Moses mteval-v13a 모방), `intl`, 중국어 `zh`, 일본어 `ja-mecab`, 한국어 `ko-mecab` 등. 도구가 출력 언어를 자동으로 알아보지 않으므로 중·일·한 출력은 사용자가 맞는 토큰화기를 골라야 한다.
- **한계**: 표준화는 계산의 일관성만 보장한다. BLEU가 번역 품질을 완벽히 재는 것은 아니다([정밀도 클리핑](#modified-precision-clipping) 글의 한계 참조).

## 그림으로 보기
```mermaid
flowchart LR
    H["시스템 번역 출력"] --> S["SacreBLEU<br/>표준 토큰화·전처리"]
    R["정답 번역 WMT 등"] --> S
    S --> P["BLEU 점수"]
    S --> G["시그니처 문자열"]
```

```mermaid
flowchart TD
    A["연구실 A: 자체 토큰화"] --> X["점수 달라 비교 불가"]
    B["연구실 B: 다른 토큰화"] --> X
    C["둘 다 SacreBLEU"] --> Y["같은 시그니처면 비교 가능"]
```

## 예시
```bash
pip install sacrebleu
sacrebleu -t wmt17 -l en-de -i output.detok.txt -b
```
- 한국어 출력을 평가할 때는 `--tokenize ko-mecab`처럼 한국어 토큰화기를 지정한다(mecab 설치 필요).
- 교육: 같은 번역 결과를 서로 다른 토큰화기로 채점해 점수가 달라지는 것을 확인시키고, 시그니처를 기록하는 습관을 가르친다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SacreBLEU | 설정을 고정·기록하는 BLEU 도구 |
| BLEU | 평가 방식(알고리즘) 자체 |
| chrF | 글자 단위 일치 지표, 토큰화 영향이 적음 |
| TER | 번역 수정에 필요한 편집 비율 |
| [정밀도 클리핑](#modified-precision-clipping) | BLEU 내부 규칙 |

## 더 읽을거리
- [mjpost/sacrebleu (GitHub)](https://github.com/mjpost/sacrebleu) — 설치·사용법·시그니처·토큰화기.
