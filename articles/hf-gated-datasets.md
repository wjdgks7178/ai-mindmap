# Hugging Face gated datasets

> Hugging Face Hub에서 데이터셋 작성자가 **접근 요청 절차를 켜서** 사용자별로 접근을 허용·거절하는 기능.

## 쉽게 말하면
동네 도서관의 "열람 신청서" 같은 것이다. 신청서를 내면 바로 허용하거나(자동), 사서가 확인한 뒤 허용한다(수동).

## 자세히
(Hugging Face 공식 문서를 직접 읽었다.)
- 접근 요청은 **개인 사용자 단위**로만 허용되고 조직 단위로는 주지 않는다. 요청 시 사용자명·이메일이 작성자에게 공유된다(작성자가 수집을 끄지 않은 경우).
- 승인 방식: **자동 승인**(기본, 정보를 공유하면 바로 접근)과 **수동 승인**.
- 사용자 정의 입력: 데이터셋 카드 메타데이터의 `extra_gated_fields`(text·checkbox·date_picker·country·select)와 `extra_gated_prompt`.
```yaml
extra_gated_prompt: "비영리 용도로만 사용합니다"
extra_gated_fields:
  Company: text
  I agree to use this dataset for non-commercial use ONLY: checkbox
```
- EU 사용자 제한: `extra_gated_eu_disallowed: true`(IP 기반 위치 판별, gated일 때만 동작).
- 조직 데이터셋은 조직 구성원에게도 요청을 요구할 수 있다(관리자·생성자는 예외).
- 다운로드는 인증 필요: `hf auth login` 또는 토큰.
- 작성자는 언제든 사전 통보 없이 접근을 차단할 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
  U["사용자"] --> R["접근 요청 + 정보 공유"]
  R --> M{"승인 방식"}
  M -->|자동| G["즉시 접근"]
  M -->|수동| P["작성자 검토"]
  P --> G
  P --> X["거절"]
```

## 예시
교육용 데이터셋 카드에 "용도 선택(연구·교육·기타)"과 "비영리 동의" 체크박스를 넣어 사용 목적을 받는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| gated dataset | 요청·승인 기반 접근 통제 |
| 비공개(private) | 아예 숨김 |
| 라이선스 문구 | 법적 조건, 접근 통제는 아님 |

## 더 읽을거리
- [Hugging Face Hub: Gated datasets](https://huggingface.co/docs/hub/datasets-gated) — 직접 읽음.
