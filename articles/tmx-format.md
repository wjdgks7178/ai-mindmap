# TMX 형식 (Translation Memory eXchange)

> 번역 메모리(이미 번역한 문장 쌍의 저장소)를 번역 도구끼리 **손실 거의 없이 옮기기 위한 XML 표준**. 한 쌍을 `<tu>`(번역 단위)로 두고 언어별 문장을 `<tuv>` 안의 `<seg>`에 담는다. 현재 쓰이는 규격은 1.4b(2005).

## 쉽게 말하면
회사마다 쓰는 번역 프로그램이 달라도, 번역해 둔 문장 모음을 "공통 양식 엑셀"로 내보내고 가져올 수 있게 한 호환용 파일 형식이다. 이사 갈 때 쓰는 표준 이삿짐 상자와 같다.

## 자세히
(출처: Wikipedia "Translation Memory eXchange" 열람 2026-12-31. 파싱 예는 직접 실행.)
- **제작**: LISA(지역화 산업 표준 협회)의 OSCAR 분과가 만들었다. 첫 공개는 1997년.
- **버전**: 사양 1.4b(2005)가 2020년 시점에도 현행이었다. TMX 2.0 작업 초안이 2007년 3월 공개 의견 수렴에 올랐지만 이후 진전이 없었고, LISA가 2011년 3월 파산을 선언하며 표준은 크리에이티브 커먼즈 라이선스 아래로 넘어갔다.
- **목적**: TMX 데이터로 원본·번역 문서를 다시 만들 수 있게 하고, 번역·지역화 도구 사이에서 번역 메모리 데이터를 거의 손실 없이 교환한다.
- **구조**: `<header>`(원본 언어 `srclang`, 분할 단위 `segtype` 등 속성), `<body>` 안의 `<tu>`(번역 단위) 하나에 언어별 `<tuv>`, 그 안에 `<seg>`(문장 조각).
- **예(직접 파싱 확인)**:
  - 영어 `Hello world!` ↔ 프랑스어 `Bonjour tout le monde!` 한 쌍이 `<tu>` 하나다. 파이썬 `xml.etree.ElementTree`로 읽으면 `<seg>` 텍스트 두 개를 얻는다.
- **AI와의 연결(일반 지식)**: TMX는 병렬 말뭉치를 교환·저장하는 흔한 형식이라, 문장 정렬 결과([Vecalign](#vecalign), [Gale-Church](#gale-church-algorithm))를 번역 메모리나 기계번역 학습용 데이터로 옮길 때 쓰인다. 학습 파이프라인에서는 탭 구분 텍스트(TSV)로 변환하는 경우가 많다.
- **주의**: 서식 태그(굵게·링크 등)와 메타데이터를 어떻게 담는지는 도구마다 달라, 도구 간 교환에서 일부 손실이 생길 수 있다(일반 지식). 문서 번역 작업 파일 형식인 XLIFF와는 다른 용도다(비교는 이 글에서 출처 확인을 못 했다).

## 그림으로 보기
```mermaid
flowchart LR
    A["번역 도구 A<br/>번역 메모리"] --> T["TMX 파일 XML"] --> B["번역 도구 B<br/>가져오기"]
```

```mermaid
flowchart TD
    TMX["tmx"] --> H["header: srclang 등"]
    TMX --> BODY["body"]
    BODY --> TU["tu 번역 단위"]
    TU --> V1["tuv en → seg Hello world!"]
    TU --> V2["tuv fr → seg Bonjour tout le monde!"]
```

## 예시
```xml
<tmx version="1.4">
  <header srclang="en" segtype="sentence" />
  <body>
    <tu>
      <tuv xml:lang="en"><seg>Hello world!</seg></tuv>
      <tuv xml:lang="fr"><seg>Bonjour tout le monde!</seg></tuv>
    </tu>
  </body>
</tmx>
```
- 교육: 직접 TMX 한 쌍을 만들어 파이썬으로 읽고, "이 파일이 다른 번역 도구에서도 열리는 이유"를 표준의 의미로 설명하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TMX | 번역 메모리(문장 쌍 저장소) 교환 형식 |
| 번역 메모리 | 번역한 문장 쌍을 저장해 재사용하는 데이터베이스 |
| XLIFF | 번역 작업 중인 문서 교환 형식(다른 용도) |
| TSV·JSONL | 기계번역 학습용으로 흔한 단순 병렬 데이터 형식 |
| [퍼지 일치](#fuzzy-match) | TMX에 쌓인 문장에서 비슷한 것을 찾는 방법 |

## 더 읽을거리
- [Translation Memory eXchange (Wikipedia)](https://en.wikipedia.org/wiki/Translation_Memory_eXchange) — 역사·버전·구조.
