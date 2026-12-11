# WER 정규화

> WER·CER을 계산하기 전에 정답과 인식 결과의 **대소문자·구두점·숫자·철자 표기 차이를 같은 형태로 맞추는 전처리**. 이걸 안 하면 의미가 같은 문장도 "틀렸다"고 센다.

## 쉽게 말하면
"Dr. Kim paid $1,000"과 "doctor kim paid one thousand dollars"는 같은 말인데, 글자 그대로 비교하면 거의 다 틀린 것으로 채점된다. 채점 전에 둘 다 같은 양식(소문자, 숫자 표기, 약어 풀이)으로 바꿔 놓고 비교해야 공정하다.

## 자세히
- **왜 필요한가**: WER은 단어 단위 편집 거리라 표기가 다르면 치환 오류가 된다. 모델 간 비교에서 정규화 방식이 다르면 점수가 달라져 "누가 더 좋은지"가 뒤집힐 수 있다. 위키피디아의 WER 항목도 길이 정규화 외의 표기 정규화는 다루지 않는다 — 그만큼 실무에서 약속(관례)에 달려 있다.
- **대표 구현: Whisper의 `EnglishTextNormalizer`**(OpenAI Whisper 저장소 소스 기준) 처리 순서:
  1. 소문자화 2. 대괄호·괄호 안 내용 제거 3. "hmm, uh, um" 같은 군더더기 제거 4. 아포스트로피 앞 공백 정리 5. 축약·약어 풀기(won't, 'll, n't, mr, dr 등) 6. 숫자 사이 쉼표 제거(1,000→1000) 7. 숫자 뒤가 아닌 마침표 제거 8. 기호·발음 부호 제거(숫자 기호 . % $ ¢ € £ 는 유지) 9. 철자 숫자를 아라비아 숫자로(EnglishNumberNormalizer) 10. 영국식→미국식 철자(EnglishSpellingNormalizer) 11. 숫자에 안 붙은 통화·% 기호 제거 12. 연속 공백 정리.
  - 코드상 축약 풀이가 숫자 변환보다 먼저 돈다.
- **한국어에서는**: 영어용 정규화기를 그대로 쓰면 안 된다. 보통 구두점 제거, 숫자 표기(이십→20) 통일, 띄어쓰기 처리(공백 제거 후 [CER](#cer))를 따로 정한다.
- **주의**: 정규화를 과하게 하면 실제 오류(숫자 오인식 등)가 가려진다. 보고할 때 "어떤 정규화를 썼는지"를 반드시 적는다.
- 실무 팁: 정규화 전/후 WER을 모두 보고하고, 같은 정규화기로 모든 모델을 채점한다.

## 그림으로 보기
```mermaid
flowchart LR
    R["정답 문장"] --> N1["정규화기"]
    H["인식 결과"] --> N2["같은 정규화기"]
    N1 --> W["편집 거리 계산"]
    N2 --> W
    W --> S["WER / CER"]
```
```mermaid
flowchart TB
    A["Dr. Kim paid $1,000"] --> B["소문자 → 약어 풀기 → 쉼표 제거"]
    B --> C["doctor kim paid $1000"]
```

## 예시
```python
from whisper.normalizers import EnglishTextNormalizer
import jiwer
norm = EnglishTextNormalizer()
print(jiwer.wer(norm(ref), norm(hyp)))
```
정규화 없이 0.35였던 값이 정규화 후 0.08로 줄어드는 식의 차이가 흔하다(값은 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정규화(normalization) | 채점 전 표기 통일. 점수 계산의 일부 |
| 텍스트 후처리(ITN 등) | 사용자에게 보여줄 결과의 표기 개선 |
| [CER](#cer) | 정규화 후 글자 단위로 재는 지표 |
| [WER과 이해의 차이](#wer-vs-understanding) | 표기를 맞춰도 의미 이해는 별개 |

## 더 읽을거리
- [Whisper EnglishTextNormalizer 소스](https://github.com/openai/whisper/blob/main/whisper/normalizers/english.py) — 처리 순서(열어서 읽음)
- [Word error rate — Wikipedia](https://en.wikipedia.org/wiki/Word_error_rate) — WER 정의와 한계
