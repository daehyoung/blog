---
title: "찾아보고 답하는 AI 만들기 — Langflow Simple Agent"
date: 2027-01-02
tags: [Langflow, 업무자동화, 에이전트, AI활용, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/02-search-and-answer/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 2
description: "Langflow의 Simple Agent 템플릿으로 정해 준 웹 페이지를 읽고 답하는 상담 AI를 만듭니다. 지침 몇 줄을 바꾸면 답이 어떻게 달라지는지 직접 비교해 봤습니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **2편**입니다. Langflow를 설치하고 모델을 연결하는 방법은 1편에 있습니다.

AI에게 회사 제품이나 규정을 물으면 그럴듯하지만 틀린 답을 할 때가 있습니다. 우리 자료를 보지 않고 답하기 때문입니다. 이번에는 **정해 준 페이지를 먼저 읽고, 거기 있는 내용으로만 답하는 AI**를 만듭니다.

예로 만들 것은 Langflow 설치를 도와주는 상담 AI입니다. 읽을 페이지 주소만 바꾸면 제품 안내, 이용 규정, 자주 묻는 질문에도 똑같이 쓸 수 있습니다.

---

## 1. 템플릿을 열어 봅니다

**New Flow**를 누르고 **Simple Agent**를 고르면 이런 화면이 나옵니다. 메뉴와 단추의 이름은 [1편의 화면 설명](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)에 있습니다.

<div class="only-light">

![Simple Agent 템플릿. 왼쪽의 URL, Web Search, Chat Input Component가 가운데 Agent Component로 이어지고, Agent는 오른쪽 Chat Output으로 이어진다](../../../src/assets/langflow-series/agent-canvas-light.png)

</div>
<div class="only-dark">

![Simple Agent 템플릿. 왼쪽의 URL, Web Search, Chat Input Component가 가운데 Agent Component로 이어지고, Agent는 오른쪽 Chat Output으로 이어진다](../../../src/assets/langflow-series/agent-canvas-dark.png)

</div>

화면에 놓인 상자 하나하나를 **Component**라고 부릅니다.

| Component | 하는 일 |
|---|---|
| **Chat Input** | 내가 쓴 질문을 받는다 |
| **Agent** | 질문을 보고 어떤 도구를 쓸지 정하고, 답을 쓴다 |
| **Web Search** | 웹에서 검색한다 |
| **URL** | 웹 페이지 하나를 읽는다 |
| **Chat Output** | 답을 보여 준다 |

계산기와 오늘 날짜를 알려 주는 도구는 Agent 안에 들어 있습니다.

**Agent**의 **Language Model** 칸에서 1편에서 연결한 모델을 고릅니다. 화면의 `nvidia/nemotron-3.5-super-vl-120b-a12b`는 [NVIDIA 무료 모델](/blog/langflow-series/01b-nvidia-api-key/)을 연결하면 나오는 이름이고, 다른 모델을 골라도 됩니다. 이 칸이 비어 있으면 실행되지 않습니다. 고를 모델이 없으면 [1편의 모델 연결](/blog/langflow-series/01-three-patterns/#2-ai-모델을-연결합니다)을 먼저 하세요. ChatGPT나 Claude를 구독하고 있어도 **API 키는 따로 발급받아야** 합니다.

## 2. 그대로 물어봅니다

오른쪽 위 **Playground**를 누르면 대화창이 열립니다. 고치기 전에 먼저 물어봤습니다.

> Langflow를 설치하려면 메모리가 얼마나 필요한가요?

AI는 웹을 두 번 검색하고 페이지를 하나 읽은 뒤, 최소 2GB에 4GB 이상을 권한다고 답했습니다. 숫자는 맞습니다. 그런데 이런 말도 했습니다.

> Langflow 공식 문서에는 하드웨어 요구사항(메모리)이 별도로 명시되어 있지 않지만, …

사실이 아닙니다. [공식 설치 안내](https://docs.langflow.org/get-started-installation)에 적혀 있습니다. 어디를 봐야 하는지 알려 주지 않아서, AI가 검색에 나온 다른 글을 보고 답한 것입니다.

## 3. 지침을 바꿉니다

바꿀 곳은 **Agent Instructions** 한 칸입니다. AI가 지켜야 할 규칙을 적는 곳입니다. 칸 오른쪽의 네모 그림을 누르면 크게 열립니다. 원래 있던 영어 지침을 지우고 이렇게 적습니다.

```text
당신은 Langflow 설치를 도와주는 상담원입니다.

- 질문을 받으면 먼저 https://docs.langflow.org/get-started-installation 페이지를 읽습니다.
- 그 페이지에 있는 내용으로만 답합니다.
- 페이지에 없는 내용은 짐작하지 말고 "안내 페이지에서 확인하지 못했습니다"라고 답합니다.
- 한국어 존댓말로 세 문장 안에 답하고, 마지막 줄에 읽은 페이지 주소를 적습니다.
```

네 줄이 하는 일은 각각 다릅니다.

1. **어디를 볼지** 정합니다.
2. **무엇으로 답할지** 정합니다.
3. **모를 때 어떻게 할지** 정합니다. 이 줄이 없으면 AI는 모르는 것도 답하려고 합니다.
4. **어떤 모양으로 답할지** 정합니다. 주소를 적게 하면 사람이 눌러서 확인할 수 있습니다.

## 4. 다시 물어봅니다

이번에는 페이지에 답이 있는 질문 둘과 없는 질문 하나를 두 번씩 물었습니다.

| 질문 | 페이지에 있나 | 결과 |
|---|---|---|
| 메모리가 얼마나 필요한가요? | 있다 | 두 번 다 맞게 답함 |
| 파이썬은 몇 버전을 써야 하나요? | 있다 | 두 번 다 맞게 답함 |
| 한 달 요금이 얼마인가요? | **없다** | 두 번 다 "확인하지 못했다"고 답함 |

<div class="only-light">

![한 달 요금을 묻자 AI가 안내 페이지를 읽은 뒤, 페이지에 요금 내용이 없어 확인하지 못했다고 답하고 페이지 주소를 적은 화면](../../../src/assets/langflow-series/agent-answer-light.png)

</div>
<div class="only-dark">

![한 달 요금을 묻자 AI가 안내 페이지를 읽은 뒤, 페이지에 요금 내용이 없어 확인하지 못했다고 답하고 페이지 주소를 적은 화면](../../../src/assets/langflow-series/agent-answer-dark.png)

</div>

답 위에 있는 **FETCH CONTENT**는 AI가 페이지를 실제로 읽었다는 표시입니다. 누르면 무엇을 읽었는지 볼 수 있습니다. **답만 보지 말고 이 표시가 있는지도 확인하세요.**

시험할 때는 **답이 없는 질문도 꼭 넣으세요.** 답이 있는 질문만 넣으면 AI가 모르는 것을 지어내는지 알 수 없습니다.

## 5. 내 업무에 맞게 바꿉니다

| 바꾸고 싶은 것 | 바꿀 곳 |
|---|---|
| 읽을 자료 | 지침에 적은 페이지 주소. 여러 개를 적어도 됩니다 |
| 정해 준 페이지만 보게 하기 | Web Search와 Agent를 잇는 선을 지웁니다 |
| 자료 조사에 쓰기 | 반대로 Web Search를 남기고, 지침에 "출처를 세 곳 이상 적는다"처럼 씁니다 |
| 말투와 길이 | 지침의 마지막 줄 |

Claude Code를 연결했다면 말로 부탁해도 됩니다.

```text
Langflow에서 Simple Agent 템플릿으로 새 작업을 만들어 줘.
우리 회사 이용 안내 페이지(주소)를 읽고 그 내용으로만 답하게 지침을 바꾸고,
답이 있는 질문 세 개와 없는 질문 두 개로 시험한 결과를 보여 줘.
```

## 6. 알아 둘 것

- **이런 방식을 RAG라고 합니다.** 자료를 먼저 찾아보고, 그 내용을 근거로 답하게 하는 방식입니다. 이 글의 AI는 정해 준 페이지를 그때그때 읽는 간단한 RAG입니다. 문서가 수백 개라면 미리 나눠 저장해 두고 관련된 부분만 찾아오는 **Vector Store RAG** 템플릿이 맞습니다. **New Flow**를 누르면 나오는 화면에서 Simple Agent 옆에 있습니다.
- **로그인해야 보이는 페이지는 읽지 못합니다.** 사내 게시판의 글이라면 내용을 파일로 옮기거나 다른 연결 방법이 필요합니다.
- **오늘 날짜가 하루 어긋날 수 있습니다.** 제가 한국 시간 1월 2일 새벽에 물었더니 1월 1일이라고 답했습니다. Agent에 들어 있는 날짜 도구가 한국 시간보다 9시간 늦은 **UTC**(세계 표준시)를 쓰기 때문입니다. 그래서 한국에서는 자정부터 오전 9시 전까지 어제 날짜가 나옵니다. 날짜가 중요한 업무라면 왼쪽 **Components** 패널의 **Search**에서 **Current Date**를 찾아 화면에 끌어다 놓고, **Timezone**을 `Asia/Seoul`로 바꾸고 Agent의 **Tools**에 연결한 다음, Agent에 원래 있던 **Current Date**는 끕니다. 간단하게는 질문에 날짜를 직접 적어도 됩니다.
- **같은 대화에서는 이전 질문과 답이 쌓입니다.** 질문할 때마다 앞의 질문과 답을 최근 100개까지 함께 보냅니다. 그래서 대화가 길어지면 느려지고 비용이 늘며, 앞의 답이 다음 답에 영향을 주기도 합니다. 다른 일을 물을 때나 지침을 바꿔 시험할 때는 Playground의 **Sessions** 옆 **+** 를 눌러 새 대화를 시작하세요. 보내는 개수는 Agent의 **Number of Chat History Messages**에서 줄일 수 있습니다.
- **새 대화를 시작하면 앞의 대화를 모릅니다.** 같은 대화 안에서는 이름과 소속을 기억했지만, 새 대화에서는 몰랐습니다. 이것은 다음 편에서 해결합니다.

---

## 정리

1. Simple Agent는 **질문을 보고 AI가 도구를 골라 쓰는** 템플릿입니다.
2. 지침에는 **어디를 볼지, 무엇으로 답할지, 모르면 어떻게 할지, 어떤 모양으로 답할지**를 적습니다.
3. **답이 없는 질문**으로도 시험합니다.

다음 편에서는 지난번 대화까지 기억하는 AI를 만듭니다.

---

Langflow 1.14.1과 로컬 모델 Qwen4 35B로 시험했고, 작업 화면은 NVIDIA의 Nemotron 3.5 Super VL로 바꿔 찍었습니다. 그 모델로는 메모리와 요금 질문을 한 번씩 했고, 둘 다 맞게 답했습니다. 다른 모델을 쓰면 답이 다를 수 있습니다. 시험할 때는 Web Search를 이어 둔 채였고, 지침을 바꾼 뒤에는 AI가 웹 검색을 한 번도 쓰지 않았습니다.

## 참고 문헌

- 템플릿: [Simple Agent](https://github.com/langflow-ai/langflow-templates/tree/main/embedded_flows/agents/simple_agent)
- Langflow 문서, 「Quickstart」. <https://docs.langflow.org/get-started-quickstart>
- Langflow 문서, 「Install Langflow」. <https://docs.langflow.org/get-started-installation>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- **2편 (지금):** 찾아보고 답하는 AI 만들기
- 3편: [지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)
- 4편: [여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)
- 5편: [잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)
- 6편: [문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)
- 7편: [메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)
