# YAML 들여쓰기 함정

> YAML은 **들여쓰기(공백)로 구조를 표현**해서, 공백 하나나 탭 문자, 따옴표 없는 값 하나가 구조·값을 바꾸거나 오류를 낸다. 설정 파일(Docker Compose, GitHub Actions 등)에서 자주 터지는 형식 오류다.

## 쉽게 말하면
목차에서 들여쓴 칸으로 "이 항목은 저 항목의 하위"를 나타내는 것과 같다. 칸이 한 줄만 어긋나도 소속이 바뀌거나 문서가 깨진다. 거기에 "NO"를 글자가 아닌 '아니오'로 읽어 버리는 눈치 빠른(?) 해석기까지 있다.

## 자세히
(YAML 1.2.2 명세, bram.us의 Norway problem 글 확인. 그 밖은 검색 요약)
- **탭 금지**: 명세 6.1 "tab characters must not be used in indentation". 들여쓰기는 **공백**으로만. 에디터에서 Tab 키가 공백을 넣도록 설정한다. 줄 안 구분용 탭은 허용.
- **같은 층은 같은 칸**: 자식은 부모보다 더 들여쓰고, 형제는 같은 칸 수. 칸 수 자체는 내용을 전달하지 않는 표현 사항(2칸이 관례).
- **Norway problem**: YAML 1.1 해석기는 따옴표 없는 `y, n, yes, no, on, off` 등을 불리언으로 읽는다. 국가 코드 목록의 `NO`(노르웨이)가 `false`가 된다. 해결: **큰따옴표로 감싸기**, 또는 StrictYAML처럼 암묵적 타입 변환이 없는 파서. YAML 1.2는 이 동작을 바꿨지만, 2026-01 기준 널리 쓰는 라이브러리가 아직 1.1을 따른다는 글이 있다(검색 요약, 직접 확인은 못 함). 라이브러리·버전별로 다르다.
- **그 밖의 흔한 오류**(일반 지식): 콜론 뒤 공백 빠짐(`key:value`), 리스트 하이픈 뒤 공백 빠짐, 콜론·`#`이 든 문자열을 따옴표 없이 쓰기, `1.10`이 숫자 1.1로 읽히는 문제, 버전 `3.10`이 `3.1`로 바뀌는 사고.
- **확인 방법**: `yamllint`, 에디터의 YAML 확장, 파싱 후 JSON으로 출력해 구조 눈으로 검사 (`python -c "import yaml,sys,json;print(json.dumps(yaml.safe_load(open('f.yml')),indent=1))"`).
- AI가 만든 설정 파일은 들여쓰기가 잘 맞는 편이지만, 긴 파일에서 붙여넣기·병합 후 칸이 어긋나기 쉬우므로 파서로 검증한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["services:"] --> B["  web:"]
  B --> C["    image: nginx"]
  A --> D["  db:"]
  Z["web과 db는 같은 칸 = 형제"] -.-> B
```
```mermaid
flowchart LR
  Y["country: NO"] --> P{"YAML 1.1 파서"}
  P --> F["false (불리언)"]
  Y2["country: 'NO'"] --> P2["문자열 NO"]
```

## 예시
```yaml
# 나쁜 예: 3번째 줄 탭 사용 또는 칸 불일치 → 오류/구조 변경
services:
  web:
    image: nginx
   ports:        # 칸이 어긋남
      - "80:80"
```
```yaml
countries: ["GB", "NO"]   # 따옴표로 문자열 보장
python: "3.10"
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| YAML | 들여쓰기 구조, 주석 가능, 암묵적 타입 변환 주의 |
| JSON | 괄호·따옴표로 구조 명시, 주석 불가 |
| TOML | `[표]`로 구조, 들여쓰기에 의미 없음 |
| [YAML·TOML vs JSON](#yaml-toml-vs-json) | 형식 선택 비교 |

## 더 읽을거리
- [YAML 1.2.2 Specification](https://yaml.org/spec/1.2.2/) — 들여쓰기 규칙(6.1).
- [YAML: The Norway Problem (bram.us)](https://bram.us/2022/01/11/yaml-the-norway-problem) — 불리언 자동 변환과 해결.
