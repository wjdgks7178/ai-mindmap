# 오류 메시지 정보량 3단계

> 같은 실패라도 오류 메시지는 **조건을 되풀이하는 수준 → 약간의 맥락 → 고치는 데 필요한 맥락**의 세 단계로 나뉜다. Jim Shore의 "Fail Fast" 글이 설정 파일 읽기 예시로 보여 준 구분이며, 목표는 "디버거 없이 메시지만 보고 원인을 찾는 것"이다.

## 쉽게 말하면
"아파요"만 말하면 의사가 되묻고, "어제 저녁부터 오른쪽 아랫배가 아프고 열이 38도"라고 말하면 바로 진단이 시작된다. 오류도 단서가 있으면 로그만 보고 고칠 수 있다.

## 자세히 (Jim Shore, "Fail Fast", IEEE Software 2004 — PDF에서 추출한 본문 직접 확인)
- **원칙**: 단언(assertion)을 쓸 때 "실패하면 고치는 데 어떤 정보가 필요한가"를 생각해 그 정보를 메시지에 넣는다. **단언의 조건을 그대로 반복하지 말라.** 조건은 스택 트레이스가 알려 주므로, 오류를 *맥락 속에* 놓아야 한다. 단언은 프로그래머용이므로 사용자 친화적일 필요는 없고 *정보가 있으면* 된다.
- **세 단계 예(설정 파일 키 읽기, 글 속 예시)**
  | 단계 | 메시지 | 평가(글의 서술) |
  |---|---|---|
  | ① 조건 반복 | `"result was null"` | 단언 조건을 되풀이할 뿐 |
  | ② 약한 맥락 | `"can't find property"` | 맥락은 조금 주지만 디버거를 없애기엔 부족 |
  | ③ 적절한 맥락 | `"can't find [" + key + "] property in config file [" + file + "]"` | "딱 알맞은 정보량" |
- **"디버거를 없애라"**: 스택 트레이스만으로 충분할 때도 있지만 변수 값을 알아야 할 때가 많고, 재현이 어려운 오류도 있다. 프로그램이 정확히 무엇이 잘못됐는지 말해 주면 더 낫다.
- **과하지 않게**: 글은 "지나치게 쓸 필요는 없다"고 한다.
- **LLM 파이프라인에 옮기면(이 지도의 응용)**
  | 단계 | 예 |
  |---|---|
  | ① | `"validation failed"` |
  | ② | `"JSON 필드 누락"` |
  | ③ | `"req=a81f step=extract model=v3 schema=invoice-v2: 필수 필드 [total] 누락(응답 길이 412자, 재시도 1/3)"` |
  원문 프롬프트·개인정보는 로그에 직접 넣지 않고 해시·ID로 참조한다([프롬프트 해시 참조](#prompt-hash-reference)).
- **모델에게도 단서가 된다**: 검증 실패 이유를 재시도 프롬프트에 되먹일 때([검증 오류 되먹임](#validation-error-feedback)) ③ 수준의 구체적 문구가 수정에 유용하다(같은 원리의 적용).

## 그림으로 보기
```mermaid
flowchart LR
  A["① 조건 반복<br/>'result was null'"] --> B["② 약한 맥락<br/>'can't find property'"] --> C["③ 적절한 맥락<br/>키·파일 포함"]
  C --> D["디버거 없이 원인 파악"]
```
```mermaid
flowchart TD
  F["실패"] --> Q["고치려면 무엇이 필요한가?"]
  Q --> M["그 정보를 메시지에 포함"]
  M --> L["로그·알림"]
```

## 예시
```python
# ① 나쁨
assert result is not None, "result was None"
# ③ 좋음
assert result is not None, f"missing [{key}] in config [{path}] (step={step}, req={req_id})"
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 맥락 있는 오류 메시지 | 고치는 데 필요한 정보 포함 |
| 사용자용 오류 메시지 | 비전문가가 이해하기 쉬운 안내 |
| 스택 트레이스 | 코드 경로(조건 반복 대신 맥락을 보완) |
| [프롬프트 해시 참조](#prompt-hash-reference) | 민감한 입력은 참조로 남기기 |

## 더 읽을거리
- [Jim Shore, Fail Fast (IEEE Software, 2004)](https://www.martinfowler.com/ieeeSoftware/failFast.pdf) — "Eliminate the debugger" 절의 세 메시지 예(PDF 본문 직접 읽음).
