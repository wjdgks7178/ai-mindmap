# 문장 정렬

> 서로 번역 관계인 두 문서에서 대응하는 문장끼리 짝을 맞추는 작업. 병렬 말뭉치를 만들 때 문서 단위 데이터를 문장 단위 학습 데이터로 바꾸는 단계다.

## 쉽게 말하면
한국어 책과 영어 번역본을 나란히 펴 놓고 "이 문장은 저 문장"이라고 줄을 긋는 일이다. 번역 과정에서 문장 하나가 둘로 쪼개지거나 둘이 하나로 합쳐지기도 해서, 단순히 줄 번호를 맞추면 금방 어긋난다.

## 자세히
- **왜 필요한가**: [병렬 말뭉치](#parallel-corpus)는 보통 문서 쌍으로 얻는다. 기계번역 학습에는 문장 쌍이 필요하다. 정렬이 틀리면 잘못된 쌍이 학습 데이터에 섞인다.
- **길이 기반(Gale & Church, 1993)**: AT&T 벨 연구소의 Gale과 Church가 *Computational Linguistics* 19(1)에 발표했다. 대응하는 문장은 길이가 비슷하다는 원리로, 두 문장의 글자 길이 차이를 확률로 점수 매기고 동적 계획법으로 전체의 최대 가능도 정렬을 찾는다. 캐나다 의회 기록(Hansards) 약 9천만 단어로 평가했다. 이후 Simard 등이 길이만 쓰고도 약 96% 성공률이라고 보고했다. 짧은 문장 여러 개가 긴 문장 하나로 번역된 경우에 약하다는 한계도 지적됐다.
- **1:1 이외의 대응**: 1:2, 2:1, 삽입·삭제 등이 있어 정렬은 문장 수가 다른 경우까지 처리해야 한다.
- **임베딩 기반(Vecalign, 2019)**: Thompson과 Koehn(EMNLP-IJCNLP 2019)의 방법. 다국어 문장 임베딩(주로 LASER) 유사도로 대응을 판단하고, 동적 계획법을 Fast DTW 근사로 풀어 문장 수에 선형인 시간과 공간을 쓴다. LASER와 쓰면 약 200개 언어에 번역 시스템이나 사전 없이 쓸 수 있다고 README가 밝힌다.
- **실제 순서**: 문장 분리 → 연속 문장을 이어 붙인 겹침 파일 생성 → 임베딩 → `vecalign`으로 정렬 → 정답이 있으면 정밀도·재현율·F1로 평가.
- **주의**: 번역이 매우 자유로운 문서(문학, 요약 번역)는 정렬이 어렵다.

## 그림으로 보기
```mermaid
flowchart LR
    D["문서 쌍"] --> S["문장 분리"] --> E["길이 또는 임베딩 점수"] --> A["동적 계획법으로 최적 정렬"] --> P["문장 쌍 말뭉치"]
```

```mermaid
flowchart TB
    K["한국어 문장 1"] --- E1["영어 문장 1"]
    K2["한국어 문장 2"] --- E2["영어 문장 2 + 3"]
    K3["한국어 문장 3 + 4"] --- E4["영어 문장 4"]
```

## 예시
```bash
python -m vecalign.overlap -i ko.txt -o ko.overlaps -n 10
python -m vecalign.overlap -i en.txt -o en.overlaps -n 10
# 임베딩 생성 후
vecalign --alignment_max_size 8 --src ko.txt --tgt en.txt \
  --src_embed ko.overlaps ko.emb --tgt_embed en.overlaps en.emb
```
(옵션은 README 요약 기준이며 버전에 따라 다를 수 있다.)
- 교육: 짧은 두 언어 문단을 직접 줄 그어 정렬해 보고 1:2 대응을 찾게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 문장 정렬 | 이미 번역 쌍인 문서에서 문장 대응을 찾음 |
| [병렬 말뭉치](#parallel-corpus) | 정렬의 결과물 |
| [번역 메모리](#translation-memory) | 정렬된 쌍을 업무용으로 저장·재사용 |
| [기계번역](#machine-translation) | 정렬된 쌍으로 학습하는 응용 |

## 더 읽을거리
- [A Program for Aligning Sentences in Bilingual Corpora (ACL Anthology)](https://aclanthology.org/J93-1004/) — Gale·Church 원 논문의 서지(본문 수식은 못 읽음).
- [Gale–Church alignment algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Gale%E2%80%93Church_alignment_algorithm) — 짧은 개요.
- [Vecalign (GitHub)](https://github.com/thompsonb/vecalign) — 임베딩 기반 정렬의 방법·사용 순서.
