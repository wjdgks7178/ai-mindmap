# NaN의 자기 불일치

> **NaN은 자기 자신과도 같지 않다.** `x != x`가 참이면 x는 NaN이므로, 동등 비교로 NaN을 찾을 수 없고 `isna()` 같은 전용 함수를 써야 한다.

## 쉽게 말하면
"이름 모를 사람 = 이름 모를 사람"이 참인지 판단할 수 없는 것과 비슷하다. 알 수 없는 값끼리는 같다고 할 수 없다.

## 자세히
(Wikipedia NaN, pandas 문서 직접 확인.)
- IEEE 754에서 NaN을 포함한 비교는 **순서 없음(unordered)** 이다. 순서 비교는 false, `≠`는 true. x≠x로 NaN을 판별할 수 있다.
- pandas: `np.nan == np.nan`은 `False`, `pd.NaT == pd.NaT`도 `False`, `pd.NA == pd.NA`는 `<NA>`다. `None == None`만 `True`.
- 그래서 필터 `df[df.x == np.nan]`은 항상 빈 결과다. `df[df.x.isna()]`를 쓴다.
- 중복 제거·그룹·조인에서 NaN을 같은 키로 볼지는 도구마다 다르므로 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["np.nan == np.nan"] --> F["False"]
  B["x != x"] --> T["True면 NaN"]
  C["isna(x)"] --> OK["권장"]
```

## 예시
`df.loc[df["price"] == np.nan]`은 아무 행도 못 찾는다 → `df["price"].isna()`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| == 비교 | NaN은 항상 거짓 |
| isna() | NaN·None·NaT·NA 감지 |

## 더 읽을거리
- [Wikipedia: NaN](https://en.wikipedia.org/wiki/NaN) — 직접 읽음.
- [pandas: Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) — 직접 읽음.
