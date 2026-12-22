# 보조 정보 공격

> 익명화된 데이터를 **외부에서 구한 다른 정보**(공개 프로필, 후기, 투표 명부 등)와 대조해 개인을 다시 알아내는 재식별 공격(linkage attack).

## 쉽게 말하면
익명 일기장이라도 "화요일에 치과에 갔다"는 내용이 있고, 내가 아는 누군가가 화요일에 치과에 갔다는 걸 안다면 일기 주인이 누군지 짐작된다. 외부 정보가 열쇠 역할을 한다.

## 자세히
- **Netflix Prize**(Narayanan & Shmatikov): 공격자는 **IMDb**를 보조 정보로 써서 익명 평점 데이터의 기록과 대응시켰다. 알려진 사용자들의 Netflix 기록을 찾아 정치 성향 등 민감한 정보를 드러냈다고 보고한다(arXiv cs/0610105 초록).
- **Sweeney의 연결**: 의료 기록의 {생년월일, 우편번호, 성별}을 투표인 명부와 연결(k-익명성 논문 사례).
- **요건**: 두 데이터에 공통으로 있는 속성(준식별자), 공격자가 아는 약간의 정보, 오차를 견디는 매칭 알고리즘.
- **방어(해석)**: 공개 범위·세분화 축소, [k-익명성](#k-anonymity-recsys) 같은 일반화, [차등 프라이버시](#differential-privacy-recsys), 접근 통제와 계약. 어떤 보조 정보가 존재할지 모두 예측하기 어려워 익명 공개 자체를 신중히 한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["익명 데이터"] --> L["링크"]
    B["공개 데이터 (IMDb, 투표 명부)"] --> L
    L --> R["개인 재식별"]
```
```mermaid
flowchart TD
    P["공통 속성"] --> M["유사도 매칭"] --> I["신원 확정"]
```

## 예시
- 영화 평점 "익명" 데이터 + 공개 후기 사이트의 같은 영화·날짜 평점 → 같은 사람으로 매칭.
- 교육 포인트: "ID만 지우면 익명"이라는 믿음을 깨는 사례로 좋다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 보조 정보 공격 | 외부 데이터로 연결 |
| [희소성과 유일성](#sparsity-uniqueness) | 연결이 가능해지는 데이터 성질 |
| 해킹 | 시스템 침입 (여기는 공개 데이터 활용) |

## 더 읽을거리
- [How To Break Anonymity of the Netflix Prize Dataset (arXiv cs/0610105)](https://arxiv.org/abs/cs/0610105) — IMDb 보조 정보.
- [k-anonymity: a model for protecting privacy (Sweeney)](https://www.eng.auburn.edu/~xqin/courses/comp7370/k-anonymity-2002.pdf) — 의료 기록-명부 연결.
