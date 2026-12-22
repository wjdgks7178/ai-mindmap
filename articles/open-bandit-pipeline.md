# Open Bandit Pipeline

> 오프-폴리시 평가(OPE)와 오프-폴리시 학습(OPL)을 표준화된 방법으로 실험할 수 있게 만든 **오픈소스 파이썬 패키지**(`obp`, 저장소 zr-obp). 공개 데이터셋 Open Bandit Dataset(ZOZOTOWN)과 함께 발표됐다.

## 쉽게 말하면
추천 알고리즘을 새로 만들 때 "실서비스에 올리기 전에 로그만으로 얼마나 좋은지 미리 재 보는" 연습장이다. 로그 읽기, 후보 정책 구현, 여러 추정기(IPW·DR 등) 적용, 결과 비교가 한 틀로 정리돼 있어서 매번 코드를 새로 짜지 않아도 된다.

## 자세히
(Saito 외, "Open Bandit Dataset and Pipeline", NeurIPS 2021 데이터셋·벤치마크 계열, arXiv 2008.07146 — PDF를 변환해 3절·부록 E 읽음)
- **세 모듈**
  - `dataset`: Open Bandit Dataset 로더, 합성 밴딧 데이터 생성기, 다중 분류 데이터를 밴딧 데이터로 바꾸는 함수.
  - `policy`: 온라인 밴딧 알고리즘(Uniform Random, Epsilon Greedy, Bernoulli Thompson Sampling; 맥락형 Linear/Logistic ε-greedy·TS·UCB)과 오프라인(배치) 학습(IPW Learner + scikit-learn 분류기, PyTorch 신경망 정책 학습기).
  - `ope`: DM, IPW, SNIPW, DR, SNDR, Switch-DR, MRDR, DRos 같은 표준 추정기 + 슬레이트 추천용(Independent IPS, Reward Interaction IPS) + 연속 행동용(커널 IPW 계열). 추상 인터페이스로 사용자 정의 추정기를 얹을 수 있다.
- **Open Bandit Dataset**: ZOZOTOWN에서 2019-11 말 7일 실험, 사용자 노출마다 Random 또는 Bernoulli TS 정책을 무작위 적용, 3개 캠페인(ALL·Men's·Women's). 데이터는 CC BY 4.0, 전체 버전은 research.zozo.com/data.html, 작은 예시는 저장소 `obd` 폴더. 한 정책으로 모은 로그와 **다른 정책의 로그**를 모두 가진 첫 공개 데이터라 OPE 추정치를 실제 A/B 결과로 검증할 수 있다고 주장한다.
- **10줄 예제(부록 E.2)**: 데이터 로드(`OpenBanditDataset(behavior_policy="random", campaign="all")`) → 평가 정책 `BernoulliTS` 복제 → `OffPolicyEvaluation(ope_estimators=[IPW()])`로 가치 추정 → Random 대비 약 1.198배(출력 1.198126…).
- **비교(표 3)**: Vowpal Wabbit, contextualbandits, RecoGym과 비교해 합성 데이터 생성, 분류 데이터 처리, 실데이터 지원, 밴딧 알고리즘, 기본·고급 OPE 추정기, **OPE 평가** 기능을 모두 갖춘 것은 자신뿐이라고 논문이 정리한다.
- **벤치마크 결과**: DM, IPW, SNIPW, DR, SNDR, Switch-DR, DRos를 비교했다(논문 5절). 구체 순위는 이 글에서 옮기지 않았다.
- **설치·사용**: `pip install obp`(패키지명은 확인되나 설치는 이 글에서 시험하지 않음). 문서: zr-obp.readthedocs.io, 튜토리얼: 저장소 examples/quickstart.

## 그림으로 보기
```mermaid
flowchart LR
    D["dataset 모듈<br/>로그·합성 데이터"] --> P["policy 모듈<br/>평가 정책 구현"]
    D --> O["ope 모듈<br/>DM·IPW·DR..."]
    P --> O
    O --> V["정책 가치 추정"]
```
```mermaid
flowchart TD
    A["10줄 파이프라인"] --> A1["데이터 로드"]
    A1 --> A2["평가 정책 복제"]
    A2 --> A3["OPE 추정"]
    A3 --> A4["기준 대비 비율"]
```

## 예시
```python
from obp.dataset import OpenBanditDataset
from obp.policy import BernoulliTS
from obp.ope import OffPolicyEvaluation, InverseProbabilityWeighting as IPW

dataset = OpenBanditDataset(behavior_policy="random", campaign="all")
bandit_feedback = dataset.obtain_batch_bandit_feedback()
pi_e = BernoulliTS(n_actions=dataset.n_actions, len_list=dataset.len_list,
                   is_zozotown_prior=True, campaign="all", random_state=0)
action_dist = pi_e.compute_batch_action_dist(n_sim=100000, n_rounds=bandit_feedback["n_rounds"])
ope = OffPolicyEvaluation(bandit_feedback=bandit_feedback, ope_estimators=[IPW()])
print(ope.estimate_policy_values(action_dist=action_dist))
```
(논문 부록의 코드를 옮겨 적은 것. 최신 버전에서 API가 달라졌을 수 있다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OPE | 로그로 정책 성과를 *추정* |
| OPL | 로그로 정책을 *학습* |
| obp | 두 작업을 위한 패키지 |
| [IPS 추정기](#ips-estimator) | obp의 `ope` 모듈에 구현된 기본 추정기 |

## 더 읽을거리
- [Open Bandit Dataset and Pipeline (arXiv 2008.07146)](https://arxiv.org/pdf/2008.07146) — 직접 읽은 원문.
- 문서: zr-obp.readthedocs.io — 논문에 적힌 주소이며 직접 열지는 않았다.
