# CycloneDX

> OWASP와 Ecma International이 만든 자재 명세서(Bill of Materials) 표준. ECMA-424로 발간되었고, 소프트웨어(SBOM)를 중심으로 SaaS·하드웨어·취약점(VEX) 정보를 JSON·XML·Protobuf로 표현한다. 보안 중심 설계가 특징이다.

## 쉽게 말하면
식품 포장에 적힌 "원재료 목록"의 소프트웨어 버전이다. 이 프로그램이 어떤 부품(라이브러리)으로 이루어졌고 부품끼리 어떻게 의존하는지, 알려진 결함이 있는지를 기계가 읽는 표로 정리한다. 문제가 생긴 부품을 쓰는 제품이 어디인지 빠르게 찾는다.

## 자세히
(출처: CycloneDX 공식 사양 개요 페이지를 열어 확인, 2026-12-04. 페이지가 제시하는 버전·날짜 기준이며 이후 바뀔 수 있다.)
- **정체**: 소프트웨어·시스템 투명성을 위한 BOM 표준. OWASP Foundation과 Ecma International이 개발해 **ECMA-424**로 발간했다.
- **버전**: 현재 **1.7**(2025-10-21 릴리스). ECMA-424 표준 발간일은 2025-12-10.
- **형식**: JSON, XML, Protobuf. 등록 미디어 타입은 `application/vnd.cyclonedx+json`, `application/vnd.cyclonedx+xml`이고 Protobuf는 `x.vnd.cyclonedx+protobuf`.
- **BOM 종류**: 공식 predicate 유형 `https://cyclonedx.org/bom`이 SBOM·SaaSBOM·HBOM을 명시한다. 페이지는 머신러닝 모델·암호 자산·VEX 사용 사례를 일반 설명에서 언급하지만 AI/ML-BOM·CBOM·OBOM·MBOM·VEX를 별도 BOM 종류로 나열하지는 않는다(내가 읽은 범위).
- **핵심 객체**: ① **components** — 1·3자 소프트웨어, 하드웨어, 머신러닝 모델 등의 목록과 라이선스·출처 ② **dependencies** — 컴포넌트·서비스 간 직접·전이 의존 관계 그래프 ③ **vulnerabilities** — 알려진·새로 공개된 취약점과 악용 가능성으로 취약점 공개와 VEX 사용 사례를 지원.
- **SPDX와의 차이(제안)**: 둘 다 SBOM 표준이다. SPDX는 ISO/IEC 5962로 라이선스 준수 쪽 역사가 깊고, CycloneDX는 보안·취약점 연계가 강점으로 소개된다([SPDX](#spdx)). 도구가 둘 다 지원하는 경우가 많아 변환·병행이 흔하다.
- **AI 시사점**: 머신러닝 모델을 컴포넌트로 담을 수 있어 [AI-BOM](#ai-bom)의 기반 형식으로 쓰인다.

## 그림으로 보기
```mermaid
flowchart TD
  B["CycloneDX BOM"] --> C["components: 부품 목록·라이선스"]
  B --> D["dependencies: 의존 관계 그래프"]
  B --> V["vulnerabilities: 취약점·악용 가능성(VEX)"]
```
```mermaid
flowchart LR
  S["빌드 시 도구가 생성"] --> J["JSON / XML / Protobuf"] --> U["취약점 스캐너·감사 도구가 소비"]
```

## 예시
최소 JSON 골격:
```json
{"bomFormat":"CycloneDX","specVersion":"1.7",
 "components":[{"type":"library","name":"left-pad","version":"1.3.0"}]}
```
새 취약점이 공개되면 조직은 보관 중인 BOM에서 `left-pad 1.3.0`을 쓰는 제품 목록을 즉시 조회한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CycloneDX | 보안 중심 BOM 표준(ECMA-424) |
| [SPDX](#spdx) | ISO/IEC 5962 SBOM 표준, 라이선스 전통 |
| [VEX](#vex) | 취약점의 영향 여부 진술 |
| [AI-BOM](#ai-bom) | 모델·데이터셋까지 목록화 |

## 더 읽을거리
- [CycloneDX Specification Overview](https://cyclonedx.org/specification/overview/) — 버전, 형식, 핵심 객체(열어서 확인).
