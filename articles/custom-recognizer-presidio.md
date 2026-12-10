# Presidio 사용자 정의 인식기

> Presidio는 **기본 제공 인식기에 없는 엔티티를 직접 정의한 인식기로 추가**할 수 있다. 한국어 이름·주소처럼 별도 보완이 필요한 경우에 쓴다.

## 쉽게 말하면
기본 사전에 없는 단어는 사용자 사전에 직접 추가해 검사기가 알아보게 하는 것이다.

## 자세히
(Presidio 지원 엔티티 문서 직접 확인.)
- 문서: "Presidio allows you to add custom entity recognizers"라며 추가 방법 안내로 연결한다. 이 글에서 그 가이드는 읽지 못했다.
- 한국 전용 인식기 5종(`KR_RRN`, `KR_FRN`, `KR_DRIVER_LICENSE`, `KR_BRN`, `KR_PASSPORT`)이 있으나 이름·주소 같은 자유 서술은 확인되지 않았다([한국어 개인정보 탐지](#korean-pii-detection)).
- 설계(일반): 패턴(정규식)+문맥 단어+체크섬 검증 조합, 평가 데이터로 오탐·미탐 측정.

## 그림으로 보기
```mermaid
flowchart TD
  B["기본 인식기"] --> C["사용자 정의 인식기 추가"]
  C --> E["평가 데이터로 정확도 점검"]
```

## 예시
사내 직원 번호 `EMP-123456` 형식을 정규식 인식기로 등록해 마스킹.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기본 인식기 | 범용 엔티티 |
| 사용자 정의 | 조직 고유 엔티티 |

## 더 읽을거리
- [Presidio: Supported entities](https://presidio.dataprivacystack.org/supported_entities/) — 직접 읽음.
