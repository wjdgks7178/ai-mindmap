# JAX의 grad·jit·vmap

> JAX는 **함수를 받아 새 함수를 돌려주는 변환**(transformation)으로 기능을 제공한다. `grad`는 미분, `jit`은 컴파일, `vmap`은 배치 벡터화를 한다. 변환끼리 **겹쳐 쓸 수 있어**(예: `jit(vmap(grad(f)))`) 수치 계산과 ML 연구 코드가 간결해진다.

## 쉽게 말하면
함수를 **요리 레시피**라고 하면, `grad`는 "레시피를 분석해 **맛이 재료 변화에 얼마나 민감한지** 알려 주는 레시피"를 만들고, `vmap`은 "한 접시 레시피를 **100접시용**으로 자동 확장", `jit`은 "레시피를 **주방 전용 기계어**로 번역해 빠르게 실행"합니다. 세 변환은 서로 조립이 됩니다.

## 자세히
(JAX 공식 Key concepts 문서 기준)
- **변환의 정의**: "변환은 함수를 인수로 받아 **변환된 새 함수**를 반환한다." 대표: `jax.jit()`(JIT 컴파일), `jax.vmap()`(벡터화), `jax.grad()`(기울기).
- **내부 동작**: 변환은 **트레이서**(배열을 대신하는 추상 객체)로 함수가 수행하는 연산 순서를 **기록**하고, 이 기록이 **jaxpr**(원시 연산으로 이뤄진 중간 표현, `jax.make_jaxpr()`로 확인)이다. 모든 JAX 연산은 결국 **XLA 연산**으로 표현되어 JIT 컴파일이 가능하다.
- **데이터 구조**: **pytree**(리스트·딕셔너리·네임드튜플 등의 배열 묶음)를 균일하게 다루고 `jax.tree.map()`·`jax.tree.reduce()`로 잎(leaf)에 연산한다. `jax.numpy`는 고수준, `jax.lax`는 더 엄격한 저수준 API(혼합 타입 자동 승격을 안 함).
- **직접 확인(numpy, 2027-01-02, vmap의 아이디어)**: 선형 회귀 손실의 **샘플별 기울기** 5개를 ① 파이썬 for 루프로, ② 배치 축으로 벡터화해 계산하면 결과가 **완전히 동일**(차이 0.0)하고 평균은 배치 기울기와 일치(2.2e-16). JAX `vmap(grad(loss))`는 이 "루프를 배치 축으로 자동 벡터화"를 프레임워크가 해 준다.
- **순수 함수 요건 등(이 글의 출처에서 다루지 않은 주제)**: 부작용 없는 순수 함수, 배열의 불변성, PRNG 키 사용은 JAX의 중요한 규칙이지만 이 글이 읽은 페이지에는 없어 다른 문서에서 확인해야 한다.
- **다른 프레임워크와의 차이(일반 설명)**: PyTorch는 객체·`loss.backward()` 중심, JAX는 **함수형** 변환 중심이다. JAX의 `jvp`·`vjp`는 [JVP와 VJP](#jvp-vjp)에서 설명한 기본 도구이고 `grad`는 그 위에 만든 것이다.

## 그림으로 보기
```mermaid
flowchart LR
  F["함수 f"] --> G["grad(f): 기울기 함수"]
  F --> V["vmap(f): 배치 함수"]
  F --> J["jit(f): 컴파일된 함수"]
  G --> C["조합: jit(vmap(grad(f)))"]
  V --> C
  J --> C
```
```mermaid
flowchart TD
  P["파이썬 함수"] --> T["트레이서로 실행(기록)"]
  T --> X["jaxpr: 원시 연산 목록"]
  X --> L["XLA로 컴파일·실행"]
```

## 예시
- 샘플별 기울기(차등 프라이버시·영향 분석): `jax.vmap(jax.grad(loss), in_axes=(None, 0, 0))(params, x, y)` 형태(일반 사용 형태).
- 교육: numpy로 for 루프와 벡터화 계산을 비교해 vmap의 발상을 먼저 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `grad` | 스칼라 함수의 기울기 함수를 만든다 |
| `jit` | 같은 계산을 컴파일해 빠르게 — 결과는 같음 |
| `vmap` | 단일 샘플 함수를 배치로 자동 확장 |
| `jax.numpy` vs `jax.lax` | 고수준(타입 자동 승격) vs 저수준(엄격) |

## 더 읽을거리
- [JAX Key concepts — JAX docs](https://docs.jax.dev/en/latest/key-concepts.html) — 변환, 트레이서, jaxpr, pytree.
- [The Autodiff Cookbook — JAX docs](https://docs.jax.dev/en/latest/notebooks/autodiff_cookbook.html) — jvp·vjp와 grad.
