# 작업 가져오기 형식

> Label Studio에 라벨링할 데이터를 올릴 때 파일 형식마다 "작업(task)"이 만들어지는 규칙이 다르다. TXT는 한 줄이 한 작업, CSV는 열 이름이 데이터 키, JSON은 `data` 아래 필드가 데이터 키가 된다.

## 쉽게 말하면
서류 접수창구마다 접수 방식이 다르다. 메모지(TXT)는 한 줄에 한 건, 엑셀(CSV)은 첫 줄 제목대로 칸을 채우고, JSON 양식은 "내용" 칸 아래에 필요한 항목을 정해진 이름으로 적어야 한다.

## 자세히
(Label Studio 공식 Tasks 가이드를 직접 읽고 확인. 변환 코드는 이 환경에서 직접 실행한 흉내 예.)
- **TXT**: 각 줄이 별도 작업이 된다. 파일 전체를 한 작업으로 올리려면 `Text` 태그에 `valueType="url"`을 쓴다.
- **CSV/TSV**: 열 이름이 라벨링 설정의 데이터 키가 된다. `TimeSeries` 태그와 함께 쓰면 파일이 리소스로 호스팅되고 작업이 그것을 가리킨다.
- **JSON**: 작업을 리스트로 두고 각 작업의 필드를 `data` 키 아래에 넣는다. `data` 키가 없으면 파일 전체가 작업 하나다. `annotations`와 `predictions`를 선택적으로 포함할 수 있다. 예: `[{"data": {"my_text": "..."}, "annotations": [...], "predictions": [...]}]`. `data`의 키는 라벨링 설정의 `value="$key"`와 일치해야 한다.
- **JSONL/NDJSON**: 소스 클라우드 스토리지에서만 지원. **Parquet**: Enterprise·Starter Cloud에서만.
- **HTML(.html, .htm, .xml)**: 직접 업로드하면 minify되어 라벨링할 텍스트가 바뀐다. 원문을 유지하려면 클라우드 스토리지나 `valueType="url"`을 쓴다.
- **미디어(오디오·이미지·영상)**: 반드시 URL로 참조한다. URL 목록(TXT·CSV·TSV 또는 JSON 안의 URL)도 지원한다.
- **직접 실행한 변환 예**: TXT 3줄 → 작업 3개, CSV 2행(헤더 `id,my_text`) → 작업 2개이고 첫 작업은 `{"data": {"id": "1", "my_text": "안녕하세요"}}`, JSON 2건 → 작업 2개(두 번째는 predictions 포함).
- **제한과 주의(문서)**: 프로젝트당 작업·주석 각각 약 10만 개 수준이 성능에 좋다. 가져오기를 자주 하지 말 것(30초에 한 번 정도가 무난). 파일당 최대 25만 작업 또는 50MB. UI 업로드는 대규모·업무 핵심 프로젝트에 권장하지 않고, Label Studio는 호스팅 서비스가 아니며 가져온 미디어의 백업이 없다. URL 데이터는 Label Studio에 저장되지 않아 내보내기에 포함되지 않는다. 로컬 디렉터리 가져오기는 웹 서버(CORS 설정)가 필요하고 `--allow-serving-local-files`는 로컬 인스턴스 전용이다.
- **설정 일치(제안)**: 가져오기 전에 라벨링 설정의 `$키`와 데이터 키 이름이 같은지 확인한다([라벨링 설정 점검 체크리스트](#labeling-config-checklist)).

## 그림으로 보기
```mermaid
flowchart LR
  T["TXT"] -->|"한 줄 = 한 작업"| K["작업 목록"]
  C["CSV/TSV"] -->|"열 이름 = data 키"| K
  J["JSON"] -->|"data 아래 필드 = data 키"| K
  U["URL 목록·미디어"] -->|"참조만, 저장 안 함"| K
```
```mermaid
flowchart TD
  D["데이터 키 my_text"] --- V["설정의 value=$my_text"]
  V --> OK["일치해야 화면에 표시"]
```

## 예시
- 상담 문장 1만 줄은 TXT로 올리면 바로 1만 작업이 되고, 메타데이터(상담 ID·날짜)를 함께 넣으려면 CSV나 JSON으로 올린다.
- 교육 활용: 같은 데이터를 TXT·CSV·JSON 세 형식으로 올려 작업 구조가 어떻게 달라지는지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TXT | 한 줄 = 한 작업, 메타데이터 없음 |
| CSV | 열 이름이 데이터 키 |
| JSON | `data`·`annotations`·`predictions`까지 담을 수 있음 |
| URL 참조 | 파일을 저장하지 않음 |

## 더 읽을거리
- [Label Studio Tasks 가이드](https://labelstud.io/guide/tasks) — 형식별 변환, 제한.
