# 샘플링 파라미터 제거(temperature·top_p·top_k)

> 최신 Claude 모델(문서 기준 Claude Sonnet 5.5 등)에서는 **`temperature`·`top_p`·`top_k`를 보내면 오류**가 난다. 해결은 단순하다 — **세 파라미터를 요청에서 지운다.** 출력의 성향은 이제 `effort`(노력 수준) 같은 다른 설정으로 조절한다.

## 쉽게 말하면
라디오의 "잡음 다이얼" 세 개가 있었는데 신형 라디오에서는 다이얼이 없어졌다. 구형 리모컨 설정을 그대로 보내면 "그런 버튼 없음"이라는 오류가 난다. 리모컨(코드)에서 그 버튼 신호를 빼면 된다.

## 자세히
(Anthropic 문서 "Claude Sonnet 5.5 migration guide"를 2026-12-18에 직접 읽음)
- **내용**: 가이드의 "설정 오류" 항목에 "Sampling parameters return an error. Remove `temperature`, `top_p`, and `top_k`."라고 명시. 이전 Sonnet 4.6 이하에서 옮길 때의 체크리스트에도 "Remove temperature, top_p, and top_k"가 있다.
- **같이 바뀐 것(같은 가이드, Sonnet 5.5로 옮길 때)**: 사고(thinking)가 기본으로 켜져 `max_tokens`에 포함되므로 한도를 다시 점검, 사고 예산(thinking budget) 대신 **effort 수준**(`low`~`xhigh`·`max`)으로 조절, 사고 텍스트는 기본 생략(보려면 `display: "summarized"`), Sonnet 5 토크나이저로 같은 글이 이전 모델보다 **약 30% 더 많은 토큰**, 이미지는 고해상도 등급(긴 변 최대 2,576px). 어시스턴트 **prefill**은 400 오류(Sonnet 4.6 이후 동일).
- **이 노드 제목의 "2026-10-21"**: 이전 정리에서 적은 날짜로, 이번에 읽은 가이드에서는 그 날짜를 확인하지 못했다. 정확한 시행일은 릴리스 노트를 확인한다.
- **대응**: ① 코드에서 세 파라미터 삭제 ② 다양성·창의성은 프롬프트(예: "서로 다른 방식으로 3안")로 유도 ③ 결정성이 필요한 파이프라인은 [구조화 출력](#json-mode-vs-structured-outputs)과 검증으로 보완 ④ 마이그레이션 체크리스트를 따라 effort를 다시 시험([API 마이그레이션 체크리스트](#api-migration-checklist)).
- **주의**: 구형 모델(예: Haiku 4.5)에서는 여전히 허용될 수 있다 — 모델별 가이드를 확인한다(위 가이드는 Sonnet 5.5 대상).

## 그림으로 보기
```mermaid
flowchart LR
    O["기존 요청<br/>temperature=0.2<br/>top_p=0.9"] --> M["Sonnet 5.5"]
    M --> E["400 오류"]
    E --> F["세 파라미터 삭제"]
    F --> OK["정상 응답"]
```
```mermaid
flowchart TD
    A["출력 성향 조절"] --> B["예전: temperature·top_p·top_k"]
    A --> C["지금: effort 수준 + 프롬프트 지시"]
```

## 예시
```python
# 이전
client.messages.create(model="claude-sonnet-4-6", temperature=0.2, ...)
# Sonnet 5.5로 이전: temperature 제거, 필요하면 effort 지정
client.messages.create(model="claude-sonnet-5-5", max_tokens=16000,
                       output_config={"effort": "high"}, ...)
```
- 사내 요약 서비스를 모델 교체하다 배포 직후 400 오류 폭주 → 설정 객체에서 `temperature`를 지워 해결.
- 교육 포인트: "AI의 창의성 다이얼"이 사라지는 추세와, 모델 교체 시 체크리스트의 필요성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| temperature | 무작위성 크기를 조절하던 파라미터(이 모델들에선 제거) |
| top_p·top_k | 후보 단어 범위를 자르던 파라미터(제거) |
| [effort](#effort-parameter) | 모델이 얼마나 깊이 일할지 정하는 수준 |
| [적응형 사고](#adaptive-thinking) | 모델이 필요에 따라 사고량을 정함 |

## 더 읽을거리
- [Claude Sonnet 5.5 migration guide](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide) — 샘플링 파라미터 오류, 체크리스트, 토큰 30% 증가를 확인.
