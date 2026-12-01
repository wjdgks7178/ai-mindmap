# 라이선스 원문 스냅샷

> 데이터셋·모델의 라이선스는 카드에 적힌 짧은 식별자(`cc-by-4.0`)만 기록하지 말고, **확인한 날의 라이선스 원문**과 그 해시·URL·시각을 함께 저장해 두는 것. 나중에 "그때 어떤 조건이었나"를 증명하려면 필요하다.

## 쉽게 말하면
임대 계약서 사본을 보관하지 않고 "월세 50만 원"이라는 메모만 남기면, 분쟁 때 특약이 뭐였는지 증명하지 못한다. 라이선스도 식별자(요약 메모)가 아니라 원문 사본이 증거다.

## 자세히
(Hugging Face Hub의 라이선스 문서와 SPDX 라이선스 목록 페이지를 열어 확인했다. 보관 방식은 제안이다.)
- **허브 표기 방식(HF 문서)**: 저장소 `README.md`(카드)의 메타데이터에 `license: <식별자>`를 적는다. 식별자는 `apache-2.0`, `mit`, `cc-by-4.0`, `cc-by-sa-4.0`, `cc-by-nc-4.0`, `odbl`, `llama3.1`, `gemma` 등이며 `unknown`과 `other`도 있다. **`license: other`**이면 라이선스 본문을 저장소의 `LICENSE` 파일에 넣고 `license_name`에 이름을 적으라고 한다. 즉 식별자만으로는 조건 전체를 알 수 없는 경우가 공식적으로 존재한다. 모델별 커스텀 라이선스(Llama, Gemma 등)는 식별자 뒤에 별도 약관 본문이 있다.
- **표준 식별자(SPDX)**: SPDX 라이선스 목록은 라이선스와 예외를 효율적이고 신뢰성 있게 식별하기 위한 표준 단축 식별자(`Apache-2.0`, `GPL-2.0-only` 등)와 전체 이름, 라이선스 본문, 영구 URL을 제공한다(2026-09-16 표시 버전 3.29.0). HF 식별자(`apache-2.0`)와 SPDX 식별자(`Apache-2.0`)는 표기 방식이 다르므로 기록할 때 어느 체계인지 적는다.
- **저장할 항목(제안)**: 데이터셋·버전(커밋) / 라이선스 식별자(HF와 SPDX 둘 다) / **원문 텍스트 파일**(또는 영구 URL의 사본) / 원문 SHA-256 / 조회 시각 / 출처 URL / 확인자 / 특이 조건(상업 이용, 파생 공유, 지역 제한). 라이선스는 데이터마다 다를 수 있으므로 저장소 최상위 표기가 개별 파일에도 적용되는지 확인한다.
- **언제 다시 저장하나(제안)**: 데이터셋 버전이 바뀔 때, 라이선스 표기가 바뀔 때, 분기마다. 해시로 변경을 감지한다([약관 스냅샷](#tos-snapshot-storage)과 같은 방식).
- **한계**: 스냅샷은 "그때 이렇게 적혀 있었다"는 증거일 뿐 원 데이터에 대한 권리가 올바르게 표기됐다는 증명은 아니다(표기 오류 가능). 이 경우는 [허브 표기 불일치 처리](#hub-license-mismatch-handling).

## 그림으로 보기
```mermaid
flowchart LR
  C["데이터셋 카드: license 식별자"] --> T["원문 텍스트 저장"]
  T --> H["SHA-256, 시각, URL"]
  H --> R["승인 기록에 연결"]
  R --> M["변경 시 재확인"]
```
```mermaid
flowchart TD
  L["license: other"] --> F["LICENSE 파일 + license_name"]
  L2["license: cc-by-4.0"] --> S["표준 식별자"]
```

## 예시
```json
{"dataset":"org/example@a1b2c3","hf_license":"cc-by-4.0","spdx":"CC-BY-4.0",
 "text_file":"licenses/cc-by-4.0_2026-12-01.txt","sha256":"…",
 "fetched_at":"2026-12-01T03:00:00Z","url":"https://creativecommons.org/licenses/by/4.0/legalcode"}
```
- 학습 승인 문서에 "라이선스 원문 해시"를 붙여 두면, 이후 허브가 표기를 바꿔도 결정 근거를 보여 줄 수 있다.
- 교육: 허브의 `license: other` 데이터셋을 하나 골라 LICENSE 파일을 읽고 핵심 조건 3개를 적게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 라이선스 식별자 | 요약 이름. 조건 전체는 아님 |
| 라이선스 원문 | 실제 조건. 스냅샷 대상 |
| SPDX 식별자 | 소프트웨어·데이터 라이선스 표준 단축 이름 |
| [SA 호환 점검](#sa-compatible-license-check) | 원문 조건을 바탕으로 한 조합 판단 |

## 더 읽을거리
- [Hugging Face Hub: Licenses](https://huggingface.co/docs/hub/repositories-licenses) — 식별자 목록, `license: other` 규칙.
- [SPDX License List](https://spdx.org/licenses/) — 표준 식별자와 본문(3.29.0, 2026-09-16 표시).
