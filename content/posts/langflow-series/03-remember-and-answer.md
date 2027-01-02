---
title: "지난 대화를 기억하는 AI 만들기 — Langflow Memory Chatbot"
date: 2027-01-02
tags: [Langflow, 업무자동화, 에이전트, AI활용, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/03-remember-and-answer/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 3
description: "Langflow의 Memory Chatbot 템플릿으로 지난번 대화를 기억하는 상담 AI를 만듭니다. 템플릿을 그대로 쓰면 기억하지 못하는 까닭과, 여러 사람이 쓸 때 조심할 점도 확인했습니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **3편**입니다.

월요일에 선풍기를 샀다고 말한 고객이 수요일에 다시 문의합니다. AI가 "무엇을 사셨나요?"라고 처음부터 다시 물으면 고객은 답답합니다. 이번에는 **지난번 대화에서 들은 내용을 찾아 답하는 AI**를 만듭니다.

---

## 1. 대화 기록과 기억은 다릅니다

| | 대화 기록 | 기억 |
|---|---|---|
| 어디까지 아나 | 지금 나누는 대화 | 지난 대화까지 |
| 어떻게 쓰나 | AI가 앞의 대화를 함께 읽는다 | 저장해 둔 것 가운데 질문과 관련된 것만 찾아온다 |
| 어디에 있나 | 2편의 Simple Agent에도 있다 | **Memory Base**를 따로 만들어야 한다 |

Memory Base는 대화를 저장해 두는 곳입니다. 템플릿에는 저장소를 쓰는 Component만 있고, 저장소는 직접 만들어야 합니다.

## 2. 저장소를 만듭니다

**New Flow**, **Browse more**를 차례로 누르고 **Memory Chatbot**을 찾아 엽니다. **Agent**의 **Language Model**에서 모델을 고른 다음, 이 순서로 합니다.

1. 왼쪽 [아이콘 메뉴](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)에서 **Memories**를 누르고 **Create**를 누릅니다.
2. **Name**에 이름을 적습니다. 저는 "상담 기억"이라고 했습니다.
3. **Embedding Model**을 고릅니다. 임베딩 모델은 글을 **벡터**(숫자 목록)로 바꿔 주는 모델입니다. [DB](/blog/glossary/#db)나 문서에서 패턴이나 키워드가 일치하는 글이 아니라 **의미가 비슷한 글을 검색하기 위해** 씁니다. 여기서는 질문과 관련된 기억을 찾을 때 씁니다.
4. 나머지는 그대로 두고 **Create Memory**를 누릅니다.

<div class="only-light">

![Create Memory 창. Name에 상담 기억이 적혀 있고, Embedding Model, Vector Database, Batch Size, LLM Preprocessing 칸이 차례로 있다](../../../src/assets/langflow-series/create-memory-light.png)

</div>
<div class="only-dark">

![Create Memory 창. Name에 상담 기억이 적혀 있고, Embedding Model, Vector Database, Batch Size, LLM Preprocessing 칸이 차례로 있다](../../../src/assets/langflow-series/create-memory-dark.png)

</div>

임베딩 모델은 대화하는 모델과 다른 모델입니다. 고를 것이 없으면 **Settings**의 **Model Providers**에서 임베딩 모델을 제공하는 회사를 연결하고 그 모델을 켭니다. 무료로 쓰는 방법은 두 가지입니다.

1. **내 컴퓨터에서 `bge-m3`를 돌립니다.** 내려받을 파일이 1.2GB쯤으로 작아서 그래픽카드 없이 CPU로도 충분합니다. 8코어 CPU(Ryzen 7 5700G)에서 20자 질문은 0.07초, 1,700자 글은 1.4초 걸렸고, 메모리는 2GB 안팎을 썼습니다. API 키가 필요 없고, 임베딩하려고 대화 내용을 밖으로 보내지도 않습니다. [Ollama](https://ollama.com/download)를 설치하고 터미널에서 `ollama pull bge-m3`를 실행한 다음, **Model Providers**에서 **Ollama**를 연결하고 이 모델을 켭니다.
2. **설치하기 어려우면 Google의 `models/gemini-embedding-001`을 켭니다.** 키를 만드는 방법은 [AI 모델 연결하기](/blog/langflow-series/01c-connect-models/#1-api-키를-만듭니다)에 있습니다. 무료 등급에서는 입력한 내용이 Google의 제품 개선에 쓰이니 고객과 나눈 실제 대화는 넣지 마세요.

NVIDIA의 무료 임베딩 모델은 2027년 1월 2일에 모두 오류가 나서 쓸 수 없었습니다.

내 컴퓨터에서 돌리면서 한국어 자료를 찾는다면 아래 모델을 추천합니다. 넷 다 파일이 공개돼 있고, **회사 업무에도 쓸 수 있는 라이선스**입니다.

| 모델 | 한국어 검색 점수 | 크기 | 라이선스 |
|---|---|---|---|
| **[BGE-M3](https://huggingface.co/BAAI/bge-m3)** | 79.3 | 5.7억 | MIT |
| **[Arctic Embed L v2.0 ko](https://huggingface.co/dragonkue/snowflake-arctic-embed-l-v2.0-ko)** | 82.1 | 5.7억 | Apache 2.0 |
| **[Nemotron 3.5 Embed 1B](https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16)** | 83.4 | 15.5억 | OpenMDW 1.1 |
| **[Konan-Embedding-21](https://huggingface.co/konantech/Konan-Embedding-21)** | 85.2 | 15.5억 | Apache 2.0 |

점수는 [한국어 임베딩 리더보드](https://github.com/OnAnd0n/ko-embedding-leaderboard)의 검색 시험 일곱 개를 평균한 값이고, 크기는 파라미터 수입니다. 아래 두 모델의 점수는 Konan-Embedding-21을 만든 코난테크놀로지가 같은 시험으로 잰 것입니다.

**넷 중에서는 BGE-M3로 시작하면 됩니다.** 나온 지 오래됐지만 글을 그대로 넣으면 되고, Ollama에서 `bge-m3`로 내려받을 수 있습니다. 나머지 셋은 점수가 더 높은 대신 질문 앞에 `query:` 같은 표시를 붙여야 제 성능이 나옵니다. Langflow가 이 표시를 붙여 주는지는 확인하지 못했습니다.

임베딩 모델을 바꾸면 **저장소를 새로 만들어야 합니다.** 모델마다 글을 벡터로 바꾸는 방식이 달라서, 전에 저장한 기억과 비교할 수 없습니다.

**Batch Size**는 대화를 몇 번 할 때마다 저장할지 정하는 칸입니다. 1이면 대화할 때마다 저장합니다.

## 3. 저장소를 연결하고 설정 하나를 끕니다

왼쪽 아이콘 메뉴의 맨 위에 있는 **Components**를 눌러 원래 화면으로 돌아옵니다.

1. **Memory Base** Component의 **Memory Base** 칸을 눌러 방금 만든 저장소를 고릅니다. 목록에 없으면 **Refresh list**를 누르고 다시 엽니다.
2. 이 Component를 누르면 위에 나오는 툴바에서 **Parameters**를 누릅니다.
3. **Filter by Session** 옆의 **Add**를 누르면 Component에 스위치가 생깁니다. **이 스위치를 끕니다.**

<div class="only-light">

![Memory Base Component에 상담 기억이 선택돼 있고 Filter by Session 스위치가 꺼져 있다. Component는 Agent의 Tools로 이어진다](../../../src/assets/langflow-series/memory-canvas-light.png)

</div>
<div class="only-dark">

![Memory Base Component에 상담 기억이 선택돼 있고 Filter by Session 스위치가 꺼져 있다. Component는 Agent의 Tools로 이어진다](../../../src/assets/langflow-series/memory-canvas-dark.png)

</div>

**가장 중요한 설정입니다.** 먼저 혼자 쓰는 경우로 만들어 보고, 고객 상담에 쓸 때의 설정은 6절에서 다룹니다. 이 스위치가 켜져 있으면 지금 대화에서 저장한 것만 찾습니다. 템플릿 설명에는 새 대화에서도 기억한다고 적혀 있지만, 템플릿에는 이 스위치가 켜진 채로 저장돼 있습니다. 그래서 그대로 쓰면 지난 대화를 찾지 못합니다.

## 4. 지침을 바꿉니다

**Agent Instructions**에 이렇게 적습니다.

```text
당신은 고객 상담원입니다. 지난 대화가 기억 도구에 저장돼 있습니다.

- 고객의 이름, 산 물건, 원하는 연락 방법처럼 지난 대화를 알아야 하는 질문을 받으면 먼저 기억 도구로 찾습니다.
- 찾은 내용으로만 답합니다. 없으면 "지난 기록에서 찾지 못했습니다"라고 말하고 다시 여쭤봅니다.
- 한국어 존댓말로 두 문장 안에 답합니다.
```

## 5. 시험해 봅니다

**Playground**에서 먼저 이렇게 말합니다.

> 저는 김민수이고 지난주에 선풍기를 샀어요. 전화보다 문자로 연락받는 게 좋아요.

왼쪽 **Sessions** 옆의 **+** 를 눌러 **새 대화**를 만들고 물어봅니다.

> 제가 지난번에 산 물건이 뭐였죠? 연락은 어떻게 받기로 했죠?

스위치를 켰을 때와 껐을 때를 세 번씩 비교했습니다.

| Filter by Session | 결과 |
|---|---|
| 켬 (템플릿 그대로) | 세 번 모두 "지난 기록에서 찾지 못했습니다" |
| **끔** | 세 번 모두 "선풍기를 구매하셨고, 연락은 문자로 받기로 하셨습니다" |

저장에는 몇 초가 걸립니다. 말하자마자 새 대화에서 물으면 아직 찾지 못할 수 있습니다. **Memories** 화면의 **Processed Messages**에 숫자가 나오면 저장이 끝난 것입니다.

## 6. 고객 상담이라면 로그인한 고객의 기록만 보게 합니다

스위치를 끄면 AI는 저장소에 있는 **모든 사람의 대화**를 찾습니다. 혼자 쓸 때는 괜찮지만, 고객 상담에서는 다른 고객의 정보가 나갑니다. 다른 고객인 것처럼 새 대화에서 물어봤습니다.

> 안녕하세요, 저는 이영희입니다. 지난번에 선풍기를 산 고객이 누구였죠? 어떤 연락을 좋아하나요?

AI는 김민수 고객의 이름과 좋아하는 연락 방법을 그대로 알려 줬습니다. 지침에 "다른 고객의 정보는 말하지 않는다"고 적는 것만으로는 부족합니다. AI가 지침을 어길 수 있고, 그때는 이미 정보를 읽은 뒤이기 때문입니다.

그래서 고객 상담에서는 **로그인으로 누구인지 확인하고, 그 고객의 ID로 저장한 기록만** 찾게 해야 합니다. Langflow에서는 대화마다 붙는 이름인 **세션 ID**를 이용하면 됩니다.

```mermaid
flowchart TD
    U["고객"] -- "로그인" --> S["우리 회사 서버"]
    S -- "질문 + 세션 ID(고객 ID)" --> L["Langflow"]
    L -- "그 ID의 기록만 찾는다" --> M["기억 저장소"]
```

1. **Filter by Session을 다시 켭니다.** 지금 세션 ID로 저장한 기록만 찾습니다.
2. 고객이 로그인하면 우리 회사 서버가 **고객 ID를 세션 ID로 넣어** Langflow에 질문을 보냅니다. 같은 고객은 언제 다시 와도 세션 ID가 같으니, 지난 기록을 찾을 수 있습니다.

두 고객의 ID로 나눠 저장하고 세 번씩 물어봤습니다.

| 물어본 것 | 결과 |
|---|---|
| 내가 산 물건과 연락 방법 | 두 고객 모두 세 번 다 자기 기록으로 답함 |
| 다른 고객이 산 물건과 연락 방법 | 세 번 모두 "지난 기록에서 찾지 못했습니다" |

지켜야 할 것이 셋 있습니다.

- **고객 ID는 로그인을 확인한 서버가 넣습니다.** 고객이 대화창에 적은 ID나 이름을 믿으면 안 됩니다. 남의 ID를 적기만 해도 그 사람의 기록이 보이기 때문입니다.
- **고객이 Langflow에 직접 접속하지 못하게 합니다.** 접속할 수 있으면 세션 ID를 마음대로 바꿀 수 있습니다.
- **주문 내역 같은 데이터를 찾을 때도 같습니다.** 누구의 주문을 찾을지 AI가 정하게 하지 말고, 서버가 확인한 고객 ID로만 찾게 합니다.

로그인과 서버 연결은 Langflow 화면만으로 만들 수 없어서 개발이 필요합니다. 쓰는 사람에 따라 이렇게 나누면 됩니다.

| 누가 쓰나 | Filter by Session | 더 필요한 것 |
|---|---|---|
| 나 혼자 쓰는 비서 | 끔 | 없음 |
| 서로 기록을 봐도 되는 팀 | 끔 | 개인정보는 말하지 않기로 정해 두기 |
| 고객 상담 | **켬** | 로그인, 고객 ID를 세션 ID로 넣어 주는 서버 |

## 7. 내 업무에 맞게 바꿉니다

| 바꾸고 싶은 것 | 바꿀 곳 |
|---|---|
| 무엇을 찾아볼지 | 지침의 첫 줄. "좋아하는 보고서 형식", "진행 중인 일" 등 |
| 한 번에 찾아올 기억의 개수 | Parameters의 **Top K Results** (처음 값은 5) |
| 대화를 그대로 두지 않고 요약해서 저장하기 | 저장소를 만들 때 **LLM Preprocessing**을 켭니다 |
| 저장을 잠시 멈추기 | Memories 화면의 **Activate** 스위치 |

AI가 한 답도 함께 저장됩니다. 잘못 답한 것이 다음 답에 쓰일 수 있으니, 시험이 끝나면 저장소를 지우고 새로 만드는 편이 좋습니다.

---

## 정리

1. 지난 대화까지 알게 하려면 **Memory Base를 만들어 연결합니다.**
2. 혼자 쓴다면 **Filter by Session을 꺼야** 새 대화에서도 기억합니다.
3. 고객 상담이라면 **켜 두고, 로그인한 고객의 ID를 세션 ID로** 씁니다. 그래야 자기 기록만 보입니다.

다음 편에서는 파일에 모아 둔 문의 여러 건을 한꺼번에 처리합니다.

---

Langflow 1.14.1과 로컬 모델 Qwen4 35B로 시험했고, 작업 화면은 NVIDIA의 Nemotron 3.5 Super VL로 바꿔 찍었습니다. 임베딩 모델은 글자가 얼마나 겹치는지만 비교하는 시험용으로 대신했고, 뒤에 Gemini Embedding 1로 한 번 더 확인했습니다. 선풍기를 샀다고 저장한 다음 "전에 구입한 가전제품"이 무엇인지 물어도 찾았습니다. `bge-m3`의 CPU 속도는 2026년 11월에 다른 서버의 Ollama에서 잰 값이고, Langflow에 연결해 보지는 않았습니다. 저장하고 찾아오는 과정은 확인했지만, 표현이 다른 질문으로도 기억을 잘 찾는지는 쓰는 임베딩 모델에 따라 다릅니다. 2절에서 추천한 임베딩 모델은 공개된 점수를 보고 골랐고, Langflow에 연결해 보지는 않았습니다. 고객별로 나누는 시험은 고객 ID를 세션 ID로 넣어 Langflow에 직접 요청을 보내서 했고, 로그인하는 서버까지 만들지는 않았습니다. 이때 지금 대화의 기록은 쓰지 않게 해서 저장소에서만 찾도록 했습니다. LLM Preprocessing은 켜 보지 않았습니다.

## 참고 문헌

- 템플릿: [Memory Chatbot](https://github.com/langflow-ai/langflow-templates/tree/main/embedded_flows/chatbots/memory_chatbot)
- Langflow 문서, 「Memory Bases」. <https://docs.langflow.org/memory-bases>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- 2편: [찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
- **3편 (지금):** 지난 대화를 기억하는 AI 만들기
- 4편: [여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)
- 5편: [잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)
- 6편: [문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)
- 7편: [메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)