---
title: "들어가며 — 코딩을 몰라도 AI에게 업무를 맡기는 법"
date: 2027-01-02
tags: [Langflow, 업무자동화, 에이전트, 워크플로, 입문, 시리즈개요]
canonical_url: https://daehyoung.github.io/blog/langflow-series/00-overview/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
description: "Langflow로 업무 자동화를 하나씩 따라 만드는 시리즈의 차례입니다. 내 업무에 맞는 편을 골라 바로 시작할 수 있습니다."
---

> 시리즈 「업무 자동화 — Langflow로 따라 만들기」의 들어가는 글입니다. 아래에서 내 상황에 맞는 편으로 바로 가면 됩니다.

AI로 업무를 자동화하고 싶은데 코드를 모른다면, 화면에 Component(컴포넌트)라는 상자를 놓고 선으로 이어서 만드는 도구로 시작할 수 있습니다. 이 시리즈에서는 그중 하나인 무료 프로그램 [Langflow](https://docs.langflow.org/)를 씁니다.

처음에는 이미 들어 있는 견본(템플릿)을 그대로 돌려 보고, 몇 군데만 바꿔 내 업무에 맞춥니다. 그다음 문서를 읽히고, 메일이나 회사 시스템과 연결합니다.

이 시리즈는 [「업무 자동화 — 나의 일을 AI에게 떠넘기기」](/blog/agent-loop-series/00-overview/)에서 이어집니다. 앞 시리즈에서는 **업무에 맞는 도구를 고르는 법**을 다뤘고, 여기서는 그중 Langflow로 **직접 만들어 봅니다.** 어떤 도구를 쓸지 아직 정하지 못했다면 [「업무를 AI에게 맡길 때, 적당한 도구를 고르는 법」](/blog/agent-loop-series/00-overview/)부터 읽어 보세요. Langflow로 바로 시작하고 싶다면 앞 시리즈를 읽지 않아도 됩니다.

## 어디부터 읽을까

| 지금 상황 | 읽을 곳 |
|---|---|
| 무엇부터 해야 할지 모르겠다 | [1편](/blog/langflow-series/01-three-patterns/) |
| 고객이나 직원의 질문에 답하게 하고 싶다 | [2편](/blog/langflow-series/02-search-and-answer/) |
| 지난번 대화를 기억하게 하고 싶다 | [3편](/blog/langflow-series/03-remember-and-answer/) |
| 쌓인 문의나 문서를 한꺼번에 처리하고 싶다 | [4편](/blog/langflow-series/04-process-many/) |
| 만든 작업이 잘 안 되는데 어디가 틀렸는지 모르겠다 | [5편](/blog/langflow-series/05-debug-flows/) |
| PDF, 스캔 문서, 워드, 엑셀을 읽혀야 한다 | [6편](/blog/langflow-series/06-beyond-templates/) |
| 메일, 메신저, 회사 시스템과 이어야 한다 | [7편](/blog/langflow-series/07-connect-services/) |
| 여러 AI가 나눠서 일하게 하고 싶다 | [8편](/blog/langflow-series/08-agent-patterns/) |

처음이라면 1편에서 Langflow를 설치하고 모델을 연결한 다음, 2편을 따라 해 보기를 권합니다.

읽다가 모르는 말이 나오면 [용어 사전](/blog/glossary/)에서 찾아보세요. 어려운 말에는 사전으로 가는 링크를 달아 두었습니다.

## 차례

### 준비하기

**[1편 · 내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)** — 업무를 세 가지 모양으로 나누고, Langflow 설치하기

- [세 가지 패턴](/blog/langflow-series/01-three-patterns/#1-세-가지-패턴)
- [Claude Code에게 시키기](/blog/langflow-series/01-three-patterns/#3-치트키-claude-code에게-시키기)
- [직접 준비하기](/blog/langflow-series/01-three-patterns/#4-직접-준비하기)
- [화면을 둘러봅니다](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)

**[1편 부록 1 · NVIDIA 무료 모델 연결하기](/blog/langflow-series/01b-nvidia-api-key/)** — 가입, API 키 발급, Langflow 설정을 화면으로 따라 하기

**[1편 부록 2 · AI 모델 연결하기](/blog/langflow-series/01c-connect-models/)** — Claude, Google, OpenAI, 로컬 모델을 연결하고, 업무에 쓸 모델 고르기

### 템플릿으로 만들기

**[2편 · 찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)** — 정해 준 웹 페이지를 읽고 답하는 상담 AI

- [지침을 바꿉니다](/blog/langflow-series/02-search-and-answer/#3-지침을-바꿉니다)
- [내 업무에 맞게 바꿉니다](/blog/langflow-series/02-search-and-answer/#5-내-업무에-맞게-바꿉니다)

**[3편 · 지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)** — 지난번 대화에서 필요한 내용을 찾아 답하는 AI

- [대화 기록과 기억은 다릅니다](/blog/langflow-series/03-remember-and-answer/#1-대화-기록과-기억은-다릅니다)
- [고객 상담이라면 로그인한 고객의 기록만 보게 합니다](/blog/langflow-series/03-remember-and-answer/#6-고객-상담이라면-로그인한-고객의-기록만-보게-합니다)

**[4편 · 여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)** — 고객 문의 파일을 종류별로 나누기

- [고객 문의 분류로 바꿉니다](/blog/langflow-series/04-process-many/#3-고객-문의-분류로-바꿉니다)
- [많이 돌리기 전에 확인할 것](/blog/langflow-series/04-process-many/#6-많이-돌리기-전에-확인할-것)

### 잘 안 될 때 확인하기

**[5편 · 잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)** — 실행 기록을 보고, 더미 모델로 연결을 시험하기

- [화면에서 한 단계씩 실행합니다](/blog/langflow-series/05-debug-flows/#1-화면에서-한-단계씩-실행합니다)
- [더미 모델을 연결해서 시험합니다](/blog/langflow-series/05-debug-flows/#4-더미-모델을-연결해서-시험합니다)

### 내 업무와 잇기

**[6편 · 문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)** — 스캔 문서, PDF, 워드, 엑셀을 AI가 읽을 수 있는 글로 바꾸기

- [몇 장뿐이라면 이미지를 읽는 모델에게 바로 맡깁니다](/blog/langflow-series/06-beyond-templates/#3-몇-장뿐이라면-이미지를-읽는-모델에게-바로-맡깁니다)
- [Langflow에서 자동으로 변환되게 연결합니다](/blog/langflow-series/06-beyond-templates/#6-langflow에서-자동으로-변환되게-연결합니다)

**[7편 · 메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)** — 바깥 서비스와 잇고, Langflow를 어디까지 쓸지 정하기

- [DB에서 자료를 찾습니다](/blog/langflow-series/07-connect-services/#3-db에서-자료를-찾습니다)
- [Langflow는 어디까지 쓰면 좋을까](/blog/langflow-series/07-connect-services/#9-langflow는-어디까지-쓰면-좋을까)

### 더 복잡한 일 설계하기

**[8편 · 에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)** — 여러 AI를 잇는 방법과 고르는 기준

- [여섯 가지를 한눈에 보면](/blog/langflow-series/08-agent-patterns/#2-여섯-가지를-한눈에-보면)
- [어떻게 고를까](/blog/langflow-series/08-agent-patterns/#5-어떻게-고를까)

---

#### 시리즈 내비게이션

- **앞 시리즈:** [업무를 AI에게 맡길 때, 적당한 도구를 고르는 법](/blog/agent-loop-series/00-overview/)
- **들어가는 글 (지금)**
- **다음 편:** [1편: 내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
