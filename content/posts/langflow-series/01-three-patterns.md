---
title: "내 업무 패턴은 무엇일까 — Langflow로 시작하기"
date: 2027-01-02
tags: [Langflow, 업무자동화, 에이전트, AI활용, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/01-three-patterns/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 1
description: "AI에게 업무를 맡기는 간단한 방법을 세 가지로 나눴습니다. 어떤 업무가 어디에 해당하고 무엇을 바꿔 쓸 수 있는지 정리하고, Langflow를 설치해 첫 화면까지 가 봅니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **1편**입니다. 코드를 모르는 분도 따라 할 수 있게 썼습니다.

AI로 업무를 자동화하고 싶은데 무엇부터 해야 할지 모르겠다면, 먼저 **내 업무가 어떤 모양인지**를 보면 됩니다. 간단한 업무는 대부분 세 가지 가운데 하나로 시작할 수 있습니다.

이 시리즈에서는 세 가지를 [Langflow](https://docs.langflow.org/)로 하나씩 만듭니다. Langflow는 화면에 **Component**(컴포넌트)라는 상자를 놓고 선으로 이어서 AI 앱을 만드는 무료 프로그램입니다. 세 가지 모두 처음부터 들어 있는 견본(템플릿)이 있어서, 빈 화면에서 시작하지 않아도 됩니다.

---

## 1. 세 가지 패턴

| 패턴 | 하는 일 | 업무 예 |
|---|---|---|
| **1. 찾아보고 답하기** | AI가 필요한 것을 찾아보고 답한다 | 제품 문의 답변, 자료 조사 |
| **2. 기억하고 답하기** | 지난 대화까지 알고 답한다 | 단골 고객 상담, 개인 비서 |
| **3. 여러 건 처리하기** | 목록에 있는 것을 하나씩 같은 방법으로 처리한다 | 메일 분류, 문서 여러 개 번역 |

고르는 방법은 간단합니다.

```mermaid
flowchart TD
    A["맡기고 싶은 업무"] --> B{"처리할 것이<br/>여러 건 있나?"}
    B -- "예" --> P3["패턴 3<br/>여러 건 처리하기"]
    B -- "아니오, 질문에 답한다" --> C{"지난번 대화를<br/>알아야 하나?"}
    C -- "예" --> P2["패턴 2<br/>기억하고 답하기"]
    C -- "아니오" --> P1["패턴 1<br/>찾아보고 답하기"]
```

## 2. 패턴마다 맞는 업무와 바꿀 수 있는 곳

템플릿을 그대로 쓰는 것이 아니라, **몇 군데만 내 업무에 맞게 바꿔서** 씁니다.

### 패턴 1. 찾아보고 답하기

질문을 받으면 AI가 어떤 도구를 쓸지 스스로 정합니다. 도구는 웹 검색이나 계산기처럼 AI가 불러 쓰는 기능입니다. 한 번 찾아서 모자라면 더 찾아보고, 충분하면 답합니다.

- **맞는 업무**: 제품과 규정 문의에 답하기, 시장 자료 조사, 웹 페이지 내용 확인
- **바꿀 수 있는 곳**: 지침(말투, 지켜야 할 규칙), 도구(웹 검색을 사내 문서 검색으로), 모델
- **템플릿**: `Simple Agent`

### 패턴 2. 기억하고 답하기

패턴 1에 기억을 더한 것입니다. 지금 나누는 대화는 패턴 1도 기억합니다. 패턴 2는 **지난주에 나눈 다른 대화**에서도 필요한 내용을 찾아옵니다.

- **맞는 업무**: 내 일과 취향을 아는 비서, 고객의 지난 문의를 알고 상담하기(고객이 로그인해서 자기 기록만 보게 해야 합니다)
- **바꿀 수 있는 곳**: 무엇을 기억해서 쓸지 적은 지침, 한 번에 찾아올 기억의 개수, 누구의 기억까지 볼지
- **템플릿**: `Memory Chatbot`

### 패턴 3. 여러 건 처리하기

목록을 받아 하나씩 꺼내고, 같은 지시로 처리한 다음, 결과를 모읍니다. 다음에 무엇을 할지 AI가 정하지 않고, 목록이 끝나면 멈춥니다.

- **맞는 업무**: 받은 메일을 종류별로 나누기, 고객 의견 요약, 문서 여러 개 번역
- **바꿀 수 있는 곳**: 목록을 가져오는 곳(메일함, 표, 폴더), 한 건을 처리하는 지시, 결과를 저장할 곳
- **템플릿**: `Research Translation Loop`

### 시작하기 전에 정할 것

어느 패턴이든 사람이 세 가지를 먼저 정해야 합니다.

1. **데이터를 어디서 가져올지**: 웹, 사내 문서, 메일함, 엑셀 파일
2. **어떤 단계로 처리할지**: 찾는다, 정리한다, 답한다
3. **무엇이 되면 성공인지**: 예를 들어 "문의 열 건 가운데 아홉 건에 맞는 답을 한다"

## 3. 치트키: Claude Code에게 시키기

설치부터 템플릿 설명까지 **Claude Code에게 맡기면** 됩니다. Claude Code는 내 컴퓨터에서 프로그램을 설치하고 실행해 주는 AI입니다. 두 번만 부탁하면 됩니다.

<img class="only-light" src="/blog/agent-loop-series/01-ask-ai-light.svg" alt="자동화도 AI에게 시킨다. 사람이 「문의 메일에 답하는 일을 자동화해 줘」라고 말로 지시하면, AI가 메일 읽기, 주문 찾기, 답장 쓰기로 이어지는 자동화 워크플로를 만들고, 사람이 결과를 확인한다.">
<img class="only-dark" src="/blog/agent-loop-series/01-ask-ai-dark.svg" alt="자동화도 AI에게 시킨다. 사람이 「문의 메일에 답하는 일을 자동화해 줘」라고 말로 지시하면, AI가 메일 읽기, 주문 찾기, 답장 쓰기로 이어지는 자동화 워크플로를 만들고, 사람이 결과를 확인한다.">

**첫 번째 부탁: 설치와 연결**

```text
내 컴퓨터에 Langflow와 lfx-arxiv를 설치하고 실행해 줘.
그다음 Langflow의 MCP 서버(lfx-mcp)를 Claude Code에 연결해 줘.
설치 방법은 https://docs.langflow.org/get-started-installation 을,
연결 방법은 https://docs.langflow.org/lfx-mcp 를 보고 해.
비밀번호와 API 키는 내가 직접 넣을 테니, 어디에 넣는지 알려 줘.
```

`lfx-arxiv`는 논문을 찾는 Component입니다. 이것이 없으면 `Research Translation Loop`가 템플릿 목록에 나오지 않습니다. MCP는 AI가 다른 프로그램을 다룰 수 있게 하는 연결 방법입니다. 이것을 연결하면 Claude Code가 Langflow의 템플릿을 열고 실행할 수 있습니다.

설치가 끝나면 Langflow에 [AI 모델을 연결하고](#2-ai-모델을-연결합니다), Claude Code를 껐다가 다시 켭니다. 그래야 새로 연결한 MCP를 쓸 수 있습니다.

**두 번째 부탁: 템플릿 시험과 설명**

```text
Langflow에 있는 Simple Agent, Memory Chatbot, Research Translation Loop
템플릿을 하나씩 열어서 실행해 보고, 초보자도 알 수 있게 설명해 줘.
1. 어떤 업무에 쓸 수 있는지
2. 내 업무에 맞게 바꿀 수 있는 곳이 어디인지
3. 실행이 잘 됐는지, 안 됐으면 무엇이 더 필요한지
템플릿의 모델 칸이 비어 있으면 Langflow에 연결해 둔 모델을 골라 넣어 줘.
```

설명을 읽고 나면 "우리 회사 제품 문의에 답하도록 바꿔 줘"처럼 **내 업무에 맞게 고치는 일도 말로 부탁**하면 됩니다.

[API 키](/blog/glossary/#api-키)는 대화창에 붙여 넣지 말고 Langflow 화면에 직접 넣으세요. 템플릿을 실행할 때도 연결한 모델의 요금이 나옵니다.

## 4. 직접 준비하기

Claude Code를 쓰지 않는다면 아래 순서대로 하면 됩니다.

### (1) 설치합니다

가장 쉬운 방법은 공식 문서도 권하는 [Langflow Desktop](https://docs.langflow.org/get-started-installation)입니다. 맥(macOS 13 이상)과 윈도용이 있고, 내려받을 때 연락처를 적어야 합니다. 윈도에서는 C++ 빌드 도구를 더 설치하라는 안내가 나올 수 있는데, 화면의 안내를 따르면 됩니다.

### (2) AI 모델을 연결합니다

Langflow에는 AI 모델이 들어 있지 않아서, 쓸 모델을 연결해야 합니다. 이 순서로 고르면 됩니다.

1. **처음이라면 NVIDIA의 무료 모델 Nemotron 3.5 Super VL로 시작하세요.** 요금이 없고, 이 시리즈의 화면도 이 모델로 찍었습니다. 가입부터 Langflow 설정까지 [NVIDIA 무료 모델 연결하기](/blog/langflow-series/01b-nvidia-api-key/)에 화면과 함께 정리했습니다.
2. **이미 쓰는 것이 있으면 그것을 연결하세요.** 내 컴퓨터나 회사 서버에서 돌리는 [로컬 모델](/blog/glossary/#로컬-모델), 또는 OpenAI, Anthropic, Google, OpenRouter의 API 키가 있으면 그대로 쓰면 됩니다. 키를 만드는 방법과 모델을 고르는 기준은 [AI 모델 연결하기](/blog/langflow-series/01c-connect-models/)에 있습니다.

NVIDIA의 무료 모델은 **시험용**이라 실제 업무에는 쓸 수 없습니다. 입력한 내용이 기록되니 **고객 정보나 회사의 비밀 자료도 넣으면 안 됩니다.** 실제 업무에 쓸 때는 요금을 내는 API나 로컬 모델로 바꾸세요.

**ChatGPT Plus나 Claude Pro를 구독하고 있어도 API 키는 따로 발급받아야 합니다.** 구독은 그 회사의 앱에서 쓰는 요금이라 Langflow에는 연결할 수 없습니다. Claude Max나 Ultra를 구독하고 있다면 [매달 나오는 API 크레딧](/blog/langflow-series/01c-connect-models/#3-구독하고-있다면)을 쓸 수 있습니다.

### (3) 템플릿을 엽니다

첫 화면에서 **Create first flow**를 누릅니다. 이미 만든 것이 있으면 **New Flow**를 누릅니다. **Flow**는 Component를 이어 만든 작업 하나를 부르는 말입니다. 그러면 이런 화면이 나옵니다.

<div class="only-light">

![Langflow의 새 작업 화면. What do you want to build?라는 글 아래에 만들고 싶은 것을 적는 칸이 있고, 그 아래에 Simple Agent, Vector Store RAG, Browse more 단추가 있다](../../../src/assets/langflow-series/new-flow-light.png)

</div>
<div class="only-dark">

![Langflow의 새 작업 화면. What do you want to build?라는 글 아래에 만들고 싶은 것을 적는 칸이 있고, 그 아래에 Simple Agent, Vector Store RAG, Browse more 단추가 있다](../../../src/assets/langflow-series/new-flow-dark.png)

</div>

- `Simple Agent`는 아래쪽 단추를 바로 누르면 됩니다.
- 나머지 둘은 **Browse more**를 누르고 **All templates**에서 찾습니다. `Research Translation Loop`가 보이지 않으면 [템플릿 파일](https://github.com/langflow-ai/langflow-templates/blob/main/embedded_flows/document_intelligence/research_translation_loop/research_translation_loop.json)을 내려받아 Langflow 화면에 끌어다 놓습니다.

가운데 칸에 만들고 싶은 것을 말로 적어도 됩니다. 이 시리즈에서는 모두 같은 화면에서 시작하려고 템플릿을 씁니다.

### (4) 화면을 둘러봅니다

템플릿을 열면 작업 화면이 나옵니다. 메뉴와 단추의 이름이 영어라서, 이 시리즈에서는 **화면에 보이는 영어 이름을 그대로** 적습니다. **Settings**의 **General**에서 **Language**를 한국어로 바꿀 수도 있지만, 그러면 일부 이름이 이 글과 달라집니다.

<div class="only-light">

![Langflow 작업 화면. 1번은 왼쪽 끝의 아이콘 메뉴, 2번은 그 옆의 Components 패널, 3번은 Component 네 개가 선으로 이어진 가운데 화면, 4번은 오른쪽 위의 Playground, 5번은 아래쪽 툴바이다](../../../src/assets/langflow-series/workspace-light.png)

</div>
<div class="only-dark">

![Langflow 작업 화면. 1번은 왼쪽 끝의 아이콘 메뉴, 2번은 그 옆의 Components 패널, 3번은 Component 네 개가 선으로 이어진 가운데 화면, 4번은 오른쪽 위의 Playground, 5번은 아래쪽 툴바이다](../../../src/assets/langflow-series/workspace-dark.png)

</div>

| 번호 | 이름 | 하는 일 |
|---|---|---|
| 1 | 아이콘 메뉴 | 왼쪽에 어떤 패널을 열지 고릅니다 |
| 2 | **Components** 패널 | 쓸 Component를 찾습니다. 위의 **Search**에 이름을 적어도 됩니다 |
| 3 | 가운데 화면 | Component를 놓고 선으로 잇습니다 |
| 4 | **Playground** | 대화창을 열어 시험합니다. 대화 입력이 없는 작업에서는 눌리지 않습니다 |
| 5 | 아래쪽 툴바 | 화면을 키우고 줄이거나 메모를 붙입니다 |

**아이콘 메뉴**에는 그림만 있습니다. 위에서부터 이름은 이렇습니다.

<div class="only-light">

![아이콘 메뉴의 이름. 위에서부터 Components, MCP, Bundles, Versions가 있고, 선 아래에 Agent, Memories, Trigger events, Traces가 있다](../../../src/assets/langflow-series/icon-bar-light.png)

</div>
<div class="only-dark">

![아이콘 메뉴의 이름. 위에서부터 Components, MCP, Bundles, Versions가 있고, 선 아래에 Agent, Memories, Trigger events, Traces가 있다](../../../src/assets/langflow-series/icon-bar-dark.png)

</div>

이 시리즈에서는 다섯 가지를 씁니다.

- **Components**: Component를 찾는 패널을 엽니다. 다른 화면에 있다가 작업 화면으로 돌아올 때도 누릅니다.
- **Bundles**: Google, Slack, Docling처럼 서비스별로 모아 둔 Component가 있습니다.
- **Memories**: 지난 대화를 저장할 곳을 만듭니다. [3편](/blog/langflow-series/03-remember-and-answer/)에서 씁니다.
- **Trigger events**: 정해진 시간에 실행되는 작업이 언제 실행됐는지 봅니다. [7편](/blog/langflow-series/07-connect-services/)에서 씁니다.
- **Traces**: 지난 실행의 기록을 봅니다. [5편](/blog/langflow-series/05-debug-flows/)에서 씁니다.

**Component를 누르면** 바로 위에 툴바가 나옵니다.

<div class="only-light">

![Language Model Component를 누른 화면. 1번은 위쪽 툴바로 Code, Parameters, Freeze가 있고, 2번은 오른쪽 위의 Run component, 3번은 오른쪽 아래의 Inspect output이다](../../../src/assets/langflow-series/component-toolbar-light.png)

</div>
<div class="only-dark">

![Language Model Component를 누른 화면. 1번은 위쪽 툴바로 Code, Parameters, Freeze가 있고, 2번은 오른쪽 위의 Run component, 3번은 오른쪽 아래의 Inspect output이다](../../../src/assets/langflow-series/component-toolbar-dark.png)

</div>

| 번호 | 이름 | 하는 일 |
|---|---|---|
| 1 | 툴바의 **Parameters** | 숨어 있는 설정 칸을 꺼냅니다. 글에 나온 칸이 화면에 없으면 여기서 **Add**를 누릅니다 |
| 2 | **Run component** | 처음부터 이 Component까지만 실행합니다 |
| 3 | **Inspect output** | 이 Component가 내보낸 결과를 봅니다. 실행한 다음에 누릅니다 |

새 Component를 쓸 때는 **Components** 패널에서 가운데 화면으로 끌어다 놓습니다. 그다음 오른쪽 가장자리의 점에서 다음 Component의 왼쪽 점까지 끌면 선이 이어집니다.

## 5. 이 방법으로 어려운 업무

세 패턴은 시작하기 쉬운 대신, 할 수 있는 일이 정해져 있습니다. 아래와 같은 업무라면 여기서 시작하더라도 나중에 다른 방법이 필요합니다.

- 결과를 검사해서 **틀린 것만 다시** 시켜야 한다
- 수천 건을 처리하다가 **끊기면 그 자리부터** 이어 가야 한다
- 담당자가 승인할 때까지 **며칠을 기다렸다가** 이어 가야 한다
- 쓸 수 있는 **비용의 상한**을 정확히 지켜야 한다

스캔 문서, 이미지, PDF도 그대로 넣기보다 먼저 글로 바꿔야 합니다. Docling이나 Nemotron 3.5 Parse 같은 전용 도구가 있고, [6편](/blog/langflow-series/06-beyond-templates/)에서 다룹니다.

이런 업무를 어떻게 해결하는지는 세 패턴을 모두 만들어 본 다음에 다룹니다. 처음에는 **틀려도 사람이 바로 보고 고칠 수 있는 업무**를 고르는 것이 좋습니다.

---

## 정리

1. **처리할 것이 여러 건이면 패턴 3, 지난 대화를 알아야 하면 패턴 2, 나머지는 패턴 1**로 시작합니다.
2. **템플릿에서 시작해 지침, 도구, 데이터를 가져오는 곳만 바꿉니다.**
3. **데이터, 단계, 성공 기준**은 사람이 정합니다.
4. **설치, 연결, 템플릿 시험은 Claude Code에게 맡겨도 됩니다.**

다음 편에서는 `Simple Agent`를 열어 찾아보고 답하는 AI를 만듭니다.

---

이 글의 화면과 템플릿 이름은 Langflow 1.14.1에서 확인했습니다. 저도 설치와 MCP 시험, 템플릿 실행을 Claude Code에게 맡겼습니다. 다만 위의 부탁 문장은 그 과정을 바탕으로 새로 정리한 것입니다. 시험은 대부분 로컬에서 돌린 Qwen4 35B로 했고, 화면은 따라 하기 쉽게 NVIDIA의 Nemotron 3.5 Super VL로 바꿔 찍었습니다. Langflow Desktop의 설치 방법은 공식 문서를 보고 적었습니다.

## 참고 문헌

- Langflow 문서, 「Install Langflow」. <https://docs.langflow.org/get-started-installation>
- Langflow 문서, 「Quickstart」. <https://docs.langflow.org/get-started-quickstart>
- Langflow 문서, 「Build flows with the LFX MCP server」. <https://docs.langflow.org/lfx-mcp>
- NVIDIA, 「Nemotron 3.5 Super VL」 모델 페이지. <https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b>
- NVIDIA, 「NVIDIA API Trial Terms of Service」. <https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf>
- 템플릿 모음: [langflow-ai/langflow-templates](https://github.com/langflow-ai/langflow-templates)
  - 패턴 1: [Simple Agent](https://github.com/langflow-ai/langflow-templates/tree/main/embedded_flows/agents/simple_agent)
  - 패턴 2: [Memory Chatbot](https://github.com/langflow-ai/langflow-templates/tree/main/embedded_flows/chatbots/memory_chatbot)
  - 패턴 3: [Research Translation Loop](https://github.com/langflow-ai/langflow-templates/tree/main/embedded_flows/document_intelligence/research_translation_loop)

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- **1편 (지금):** 내 업무 패턴은 무엇일까
- 1편 부록 1: [NVIDIA 무료 모델 연결하기](/blog/langflow-series/01b-nvidia-api-key/)
- 1편 부록 2: [AI 모델 연결하기](/blog/langflow-series/01c-connect-models/)
- 2편: [찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
- 3편: [지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)
- 4편: [여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)
- 5편: [잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)
- 6편: [문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)
- 7편: [메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)
