# source_datasets로 계보 연결

> 파생 데이터셋의 카드 메타데이터 `source_datasets`에 **원 출처 데이터셋**을 적어 연결해 두면, 어떤 데이터가 어디서 왔는지(계보)와 라이선스가 어떻게 이어지는지 따라갈 수 있다.

## 쉽게 말하면
요리책에 "이 레시피는 ○○ 책의 레시피를 변형함"이라고 출처를 적어 두면, 나중에 그 원서의 사용 조건을 확인할 수 있다. 출처가 적혀 있지 않으면 어디서 가져왔는지 추적할 수 없다.

## 자세히
(Hugging Face hub-docs의 dataset card 명세 `datasetcard.md`를 열어 확인했고, 계보 점검 코드는 내가 직접 실행했다.)
- **필드(HF 명세)**: `source_datasets`는 이 데이터셋이 **어떤 데이터셋에서 만들어졌는지**를 적는 메타데이터(예: `wikipedia`, `laion/laion-2b`). 함께 `license`(식별자), `license_name`·`license_link`(`other`일 때), `annotations_creators`(누가 주석을 만들었나)가 있다. 명세 페이지에서 `source_datasets`의 허용 값 체계(`original`/`extended` 등)는 확인하지 못했다.
- **계보 점검 실험**: 가상 카드 4개로 `ours/derived`(cc-by-4.0)가 `a/base`(cc-by-sa-4.0, 원천 wikipedia cc-by-sa-4.0)와 `b/extra`(cc-by-nc-4.0)에서 파생됐다고 두고 `source_datasets`를 따라 올라갔다. 결과 라이선스 집합은 {cc-by-4.0, cc-by-nc-4.0, cc-by-sa-4.0}이고, **파생물이 cc-by-4.0이라고 적었어도 조상에 SA와 NC가 있다**. 검토 대상 플래그: cc-by-nc-4.0, cc-by-sa-4.0. 자기 카드의 라이선스만 보면 놓친다.
- **절차(제안)**: ① 카드의 `source_datasets`를 읽어 재귀적으로 조상 카드를 수집(순환 방지) ② 조상마다 라이선스 식별자를 모아 SA·NC·ND·미표기·커스텀을 표시 ③ 조상 카드가 없거나 `source_datasets`가 비어 있으면 "계보 불명"으로 표시 ④ 표시된 조합은 [SA 호환 점검](#sa-compatible-license-check)과 [원문 스냅샷](#license-original-snapshot)으로 확인 ⑤ 결과를 데이터 카드·승인 기록에 남긴다.
- **한계**: 카드의 `source_datasets`는 제작자가 적은 자기 신고라 누락·오류가 있을 수 있다. 라이선스가 실제로 상속되는지(개작물인지)는 라이선스별 법적 판단이 필요하다.

## 그림으로 보기
```mermaid
flowchart TD
  D["ours/derived: cc-by-4.0"] --> A["a/base: cc-by-sa-4.0"]
  D --> B["b/extra: cc-by-nc-4.0"]
  A --> W["wikipedia: cc-by-sa-4.0"]
  A -.플래그.-> SA["SA 조건 확인"]
  B -.플래그.-> NC["NC 조건 확인"]
```
```mermaid
flowchart LR
  C["카드 읽기"] --> S["source_datasets 따라가기"]
  S --> L["라이선스 모으기"]
  L --> F["SA·NC·불명 플래그"]
```

## 예시
```yaml
---
license: cc-by-4.0
source_datasets:
- a/base
- b/extra
---
```
```python
def lineage(card_id, cards, seen=None):
    seen = seen or set()
    if card_id in seen: return []
    seen.add(card_id)
    c = cards.get(card_id, {})
    out = [(card_id, c.get("license", "unknown"))]
    for s in c.get("source_datasets", []):
        out += lineage(s, cards, seen)
    return out
```
- 교육: 가상 카드 세트를 주고 조상 라이선스 표를 직접 만들어 플래그를 찾게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `source_datasets` | 원 출처 데이터셋 목록(자기 신고) |
| `license` | 이 데이터셋에 부여된 라이선스 |
| 계보 점검 | 조상까지 올라가며 조건을 모음 |
| [허브 표기 불일치 처리](#hub-license-mismatch-handling) | 카드 표기와 원문이 다른 경우 |

## 더 읽을거리
- [hub-docs: datasetcard.md](https://github.com/huggingface/hub-docs/blob/main/datasetcard.md) — 카드 메타데이터 필드 명세.
- [Hugging Face: Dataset Cards](https://huggingface.co/docs/hub/datasets-cards) — 카드 작성과 메타데이터 안내.
