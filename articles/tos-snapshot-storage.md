# 약관 스냅샷 보관

> 약관을 검토해 "수집·사용해도 된다"고 판단한 **그 시점의 약관 본문 전체**를 저장하고 해시·시각·URL을 함께 남겨 두는 방법. 약관은 수시로 바뀌므로 나중에 "그때는 이랬다"를 증명하려면 필요하다.

## 쉽게 말하면
계약서를 쓰고 나서 상대가 몰래 문구를 고칠 수 있다면, 서명 당일 계약서 사본을 보관해 둬야 한다. 약관 스냅샷은 그 서명 당일 사본이고, 해시는 사본이 바뀌지 않았다는 도장이다.

## 자세히
(Wayback Machine 도움말을 열어 확인했고, 해시 실험은 내가 직접 돌렸다. 앞서 정리한 [robots.txt 스냅샷](#robots-txt-snapshot-hashing)과 같은 원리다.)
- **무엇을 저장하나(제안)**: 약관 본문(HTML 원본과 텍스트 추출본), URL, 조회 시각(UTC), HTTP 상태, 시행일·버전 표시, 해시, 검토자와 판정, 그리고 [편입된 정책 문서](#incorporated-policy-documents)까지.
- **해시의 함정(직접 실험)**: 같은 문장이어도 공백·줄바꿈만 다르면 SHA-256이 완전히 달라진다. `Terms  of Service\n\nYou may not scrape.\n`(해시 `eb33e873…`)와 `Terms of Service\nYou may not scrape.\n`(`08fa0f1d…`)이 다르다. 연속 공백을 하나로 줄이고 앞뒤를 자른 정규화 텍스트로 해시하면 둘 다 `5d38a1df…`로 같아진다. 그래서 **원본 해시(증거용)와 정규화 텍스트 해시(변경 감지용)를 둘 다** 저장한다(제안). 광고·날짜·세션 값이 섞인 페이지는 원본 해시가 매번 달라진다.
- **외부 보관(Internet Archive)**: Wayback Machine의 "Save Page Now"는 특정 페이지 하나를 한 번 저장한다. 여러 페이지·디렉터리·사이트 전체는 저장하지 못하고, 그 URL을 이후 크롤 대상에 넣지도 않는다고 도움말이 밝힌다. 따라서 편입 문서 각각을 따로 저장해야 하고 정기 재저장은 직접 해야 한다. 제3자 보관본은 시각의 독립 증거가 될 수 있으나 증거 능력은 사안마다 다르다(법무 확인).
- **운영 팁(제안)**: ① 검토 때마다 새 스냅샷 ② 월·분기마다 해시를 다시 계산해 변경 감지 ③ 변경 시 알림과 재검토 ④ 파일명에 도메인·날짜·해시 앞 8자리 ⑤ 읽기 전용 저장소·버전 관리로 보관 ⑥ 개인정보가 섞인 페이지는 저장하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  P["약관 페이지"] --> R["원본 저장 + 원본 해시"]
  P --> N["텍스트 정규화"]
  N --> H["정규화 해시"]
  R --> L["기록: URL, 시각, 판정"]
  H --> L
  P --> W["Wayback Save Page Now"]
```
```mermaid
flowchart TD
  M["월간 재확인"] --> C{"정규화 해시 변경?"}
  C -- 예 --> A["알림, 재검토, 새 스냅샷"]
  C -- 아니오 --> K["유지"]
```

## 예시
```python
import hashlib, re
raw_hash  = hashlib.sha256(raw_html.encode()).hexdigest()
norm_text = re.sub(r"\s+", " ", extracted_text).strip()
norm_hash = hashlib.sha256(norm_text.encode()).hexdigest()
```
- 학습용 수집 승인서에 "2026-12-01 약관 스냅샷 해시 5d38a1df…"을 기록한다.
- 교육: 같은 문장을 공백만 바꿔 해시를 비교하는 실습을 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 약관 스냅샷 | 결정 당시 약관 본문 보관 |
| robots.txt 스냅샷 | 수집 규칙 파일 보관 |
| Wayback 저장 | 외부 보관. 페이지별로 직접 저장 |
| 변경 감지 | 정규화 해시를 주기적으로 비교 |

## 더 읽을거리
- [Internet Archive: Using the Wayback Machine](https://help.archive.org/help/using-the-wayback-machine/) — Save Page Now의 범위와 한계.
