---
title: "잘 안 될 때 단계별로 확인하기 — 실행 기록과 더미 모델"
date: 2027-01-02
tags: [Langflow, 업무자동화, 디버깅, 더미모델, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/05-debug-flows/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 5
description: "Langflow 작업의 결과가 이상할 때 어느 단계에서 틀렸는지 찾는 방법입니다. 한 단계씩 실행하기, 지난 기록 보기, 파일로 남기기, 더미 모델로 시험하기를 차례로 해 봅니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **5편**입니다.

앞의 세 편에서 작업을 만들어 봤습니다. 그런데 Component를 여러 개 이으면 마지막 답이 틀려도 어디서 틀렸는지 알기 어렵습니다. **한 단계씩 입력과 출력을 확인하면** 틀린 곳이 드러납니다.

방법은 네 가지이고, 위에서부터 차례로 해 보면 됩니다.

| 방법 | 언제 쓰나 |
|---|---|
| **1. 한 단계씩 실행하기** | 만들면서 바로 확인할 때 |
| **2. 지난 기록 보기** | 이미 실행한 것이 왜 그랬는지 볼 때 |
| **3. 파일로 남기기** | 여러 번 실행한 결과를 모아 비교할 때 |
| **4. 더미 모델로 시험하기** | 연결이 틀렸는지, AI가 다르게 답한 것인지 가릴 때 |

---

## 1. 화면에서 한 단계씩 실행합니다

Component를 누르면 확인에 쓸 단추가 보입니다.

<div class="only-light">

![Language Model Component를 누른 화면. 1번은 위쪽 툴바로 Code, Parameters, Freeze가 있고, 2번은 오른쪽 위의 Run component, 3번은 오른쪽 아래의 Inspect output이다](../../../src/assets/langflow-series/component-toolbar-light.png)

</div>
<div class="only-dark">

![Language Model Component를 누른 화면. 1번은 위쪽 툴바로 Code, Parameters, Freeze가 있고, 2번은 오른쪽 위의 Run component, 3번은 오른쪽 아래의 Inspect output이다](../../../src/assets/langflow-series/component-toolbar-dark.png)

</div>

1. 오른쪽 위의 **Run component**(그림의 2번)를 누릅니다. 처음부터 그 Component까지만 실행됩니다.
2. 오른쪽 아래의 **Inspect output**(그림의 3번)을 누릅니다. 그 Component가 내보낸 결과가 나옵니다.
3. 결과가 맞으면 다음 Component로 넘어갑니다. 처음으로 결과가 이상해진 Component가 고칠 곳입니다.

## 2. 지난 실행의 기록을 봅니다

왼쪽 [아이콘 메뉴](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)의 맨 아래에 있는 **Traces**를 누릅니다. 아이콘에 마우스를 올리면 이름이 나옵니다.

<div class="only-light">

![작업 화면의 왼쪽 부분. 세로로 늘어선 아이콘 메뉴의 맨 아래에 있는 Traces 아이콘에 주황색 테두리를 둘렀다](../../../src/assets/langflow-series/traces-button-light.png)

</div>
<div class="only-dark">

![작업 화면의 왼쪽 부분. 세로로 늘어선 아이콘 메뉴의 맨 아래에 있는 Traces 아이콘에 주황색 테두리를 둘렀다](../../../src/assets/langflow-series/traces-button-dark.png)

</div>

그러면 **Flow Activity**라는 화면에 지금까지 실행한 목록이 나옵니다. 하나를 고르면 **Trace Details**가 열리고, 단계마다 **입력, 출력, 걸린 시간**을 볼 수 있습니다.

<div class="only-light">

![Trace Details 화면. 왼쪽에 Chat Input과 Language Model 두 개가 실행된 순서와 걸린 시간이 있고, 오른쪽에 고른 단계의 Output이 나온다](../../../src/assets/langflow-series/trace-details-light.png)

</div>
<div class="only-dark">

![Trace Details 화면. 왼쪽에 Chat Input과 Language Model 두 개가 실행된 순서와 걸린 시간이 있고, 오른쪽에 고른 단계의 Output이 나온다](../../../src/assets/langflow-series/trace-details-dark.png)

</div>

왼쪽 목록의 **Language Model** 아래에 있는 모델 이름을 누르면 **지침과 질문이 실제로 어떻게 전달됐는지** 그대로 보입니다. 빈 글이 들어갔거나 엉뚱한 자료가 들어간 것을 여기서 찾습니다.

화면을 보고 있지 않을 때 실행된 작업도 여기에 남습니다. 정해진 시간에 실행하거나 다른 프로그램이 부르는 작업은 [7편](/blog/langflow-series/07-connect-services/)에서 만듭니다.

## 3. 단계마다 파일로 남깁니다

결과를 모아 두고 비교하려면 단계마다 **Write File**을 붙입니다. 왼쪽 **Components** 패널의 **Files & Knowledge**에 있습니다.

1. 확인할 Component의 출력에서 선을 하나 더 뽑아 **Write File**에 잇습니다. 다음 Component로 가는 선은 그대로 둡니다.
2. **File Name**을 `step1`, `step2`처럼 단계 이름으로 적습니다.
3. **File Format**은 `txt`로 바꾸고 **Append**를 켭니다. 켜지 않으면 실행할 때마다 앞의 기록을 덮어씁니다.

두 번 실행했더니 단계별 파일에 결과가 두 줄씩 쌓였습니다. 이 파일에는 결과만 남고 시간은 남지 않습니다. 언제 실행했는지는 **Traces**에서 봅니다.

## 4. 더미 모델을 연결해서 시험합니다

진짜 모델은 같은 질문에도 답이 조금씩 달라집니다. 그래서 연결이 틀린 것인지, AI가 다르게 답한 것인지 구분하기 어렵습니다. 이럴 때 **정해 둔 답만 돌려주는 더미 모델**을 연결합니다. 요금이 들지 않고, 모델에 무엇이 들어갔는지도 기록으로 남습니다.

<img class="only-light" src="/blog/langflow-series/05-debug-light.svg" alt="더미 모델 시험 그림. 번역과 검수를 맡은 두 Language Model이 진짜 모델 대신 더미 모델 서버를 부른다. 서버는 정해 둔 답을 돌려주고, 들어온 글을 기록한다.">
<img class="only-dark" src="/blog/langflow-series/05-debug-dark.svg" alt="더미 모델 시험 그림. 번역과 검수를 맡은 두 Language Model이 진짜 모델 대신 더미 모델 서버를 부른다. 서버는 정해 둔 답을 돌려주고, 들어온 글을 기록한다.">

직접 만들지 않아도 됩니다. 무료로 공개된 [aimock](https://github.com/CopilotKit/aimock)이 이 일을 합니다. 여기서는 **Language Model** 두 개를 이어 번역과 검수를 시키는 작업을 예로 듭니다.

### (1) 돌려줄 답을 정합니다

`dummy.json` 파일을 만들고 아래처럼 적습니다. 위에서부터 차례로 맞춰 보고, 처음 맞은 답을 돌려줍니다.

```json
{
  "fixtures": [
    {
      "match": { "systemMessage": "번역" },
      "response": { "content": "[1단계] 더미 번역문입니다." }
    },
    {
      "match": { "systemMessage": "검수" },
      "response": { "content": "[2단계] 더미 검수 결과: 통과" }
    },
    {
      "match": {},
      "response": { "content": "더미 답입니다." }
    }
  ]
}
```

`systemMessage`는 Language Model의 **System Message**에 그 낱말이 있는지 보는 것입니다. "번역"이 있으면 첫 번째 답이 나갑니다. 마지막의 `{}`는 어디에도 맞지 않을 때 쓸 답입니다.

### (2) 설치와 실행은 Claude Code에게 부탁합니다

`dummy.json`이 있는 폴더에서 Claude Code를 열고 이렇게 부탁합니다.

```text
이 폴더의 dummy.json을 쓰는 더미 모델 서버를 켜 줘.
- https://github.com/CopilotKit/aimock 의 @copilotkit/aimock을 써
- Node.js가 없으면 먼저 설치해 줘
- 내 컴퓨터의 4010번에서만 열리게 해 줘
- dummy.json을 고치면 바로 반영되게 해 줘
- 켜는 명령과 끄는 방법을 알려 줘
```

Claude Code가 켠 서버는 **Claude Code를 닫으면 함께 꺼질 수 있습니다.** 시험이 끝날 때까지 열어 두세요.

직접 켜려면 [Node.js](/blog/glossary/#nodejs)를 설치하고, [터미널](/blog/glossary/#터미널)에서 그 폴더로 가서 아래 명령을 실행합니다. 끌 때는 그 터미널에서 Ctrl+C를 누릅니다.

```bash
npx -p @copilotkit/aimock llmock -p 4010 -f dummy.json -w
```

맨 뒤의 `-w`는 `dummy.json`을 고칠 때마다 서버가 다시 읽게 하는 것입니다. 빼면 서버를 껐다 켜야 바뀐 답이 나옵니다.

### (3) curl로 서버가 답하는지 확인합니다

Langflow에 연결하기 전에 더미 모델만 따로 확인합니다. `curl`은 터미널에서 서버에 요청을 보내는 프로그램입니다. 서버를 켠 터미널은 그대로 두고, 새 터미널을 열어 실행합니다.

**먼저 서버가 켜졌는지 봅니다.**

```bash
curl http://localhost:4010/health
```

`{"status":"ok"}`가 나오면 켜진 것입니다.

**다음으로 번역을 시켜 봅니다.** Langflow가 모델을 부를 때와 같은 방식의 요청입니다.

```bash
curl http://localhost:4010/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "영어를 한국어로 번역합니다."},
      {"role": "user", "content": "The pump stops."}
    ]
  }'
```

긴 답이 나오는데, 그 안에 `"content":"[1단계] 더미 번역문입니다."`가 있으면 됩니다. `dummy.json`에 적어 둔 답이 그대로 나온 것입니다. `영어를 한국어로 번역합니다.`를 `문장을 검수합니다.`로 바꿔 보내면 두 번째 답이 나옵니다.

| 결과 | 확인할 것 |
|---|---|
| `Connection refused`나 `Failed to connect`가 나온다 | 서버가 꺼져 있습니다. (2)로 돌아가 켭니다 |
| `더미 답입니다.`가 나온다 | `system`에 "번역"이나 "검수"라는 낱말이 있는지 봅니다 |

위 명령은 맥과 리눅스 기준입니다. 윈도우에서는 따옴표를 쓰는 방법이 다르니, Claude Code에게 "이 curl 명령을 실행하고 결과를 보여 줘"라고 부탁하는 것이 쉽습니다.

### (4) Langflow에 연결합니다

Langflow는 내 컴퓨터 안의 주소를 기본으로 막으므로, Langflow를 켤 때 [환경변수](/blog/glossary/#환경변수) `LANGFLOW_SSRF_ALLOWED_HOSTS`에 [`localhost`](/blog/glossary/#localhost)를 적습니다. 이미 적어 둔 주소가 있으면 쉼표로 이어 적습니다.

그다음 **Settings**, **Model Providers**의 **OpenAI Compatible**에 아래 값을 넣습니다.

| 칸 | 값 |
|---|---|
| **Base URL** | `http://localhost:4010/v1` |
| **API Key** | `dummy`처럼 아무 글자 |

모델 목록에서 `gpt-4o`를 켜고, Language Model의 **Language Model** 칸에서 고릅니다. 이름만 같을 뿐 진짜 GPT가 아니라 더미입니다. 이 칸에 NVIDIA 같은 다른 주소를 쓰고 있었다면 **시험이 끝난 뒤 원래 주소와 키로 되돌립니다.**

### (5) 실행하고 기록을 봅니다

작업을 실행한 다음 브라우저에서 `http://localhost:4010/__aimock/journal`을 엽니다. 모델이 받은 글이 차례로 나옵니다. (3)에서 `curl`로 보낸 요청도 맨 앞에 함께 있습니다. 번역과 검수를 이은 작업에 "The pump stops."를 넣었더니 이렇게 나왔습니다.

| 순서 | 받은 지침 | 받은 글 | 돌려준 답 |
|---|---|---|---|
| 1 | 영어를 한국어로 번역합니다. | The pump stops. | [1단계] 더미 번역문입니다. |
| 2 | 문장을 검수합니다. | [1단계] 더미 번역문입니다. | [2단계] 더미 검수 결과: 통과 |

2번이 받은 글이 1번의 답과 같으니 **두 단계가 제대로 이어진 것**입니다. 비어 있거나 다른 글이라면 Component 사이의 선이나 Parser의 **Template**을 고칩니다. 기록은 서버를 끄면 사라집니다.

### (6) 도구와 오류도 시험합니다

`fixtures`의 맨 앞에 아래 내용을 더합니다.

```json
{
  "match": { "userMessage": "계산", "hasToolResult": false },
  "response": {
    "toolCalls": [
      { "name": "evaluate_expression", "arguments": "{\"expression\": \"3*49000\"}" }
    ]
  }
},
{
  "match": { "userMessage": "오류" },
  "response": { "error": { "message": "더미 오류입니다", "type": "server_error" }, "status": 500 }
},
```

- 2편의 Simple Agent에 "계산"이 든 질문을 넣으면 계산기 도구를 부릅니다. AI의 판단과 상관없이 **도구가 잘 연결됐는지** 확인할 수 있습니다.
- "오류"가 든 질문을 넣으면 모델이 고장 난 것처럼 답합니다. **모델이 멈췄을 때 내 작업이 어떻게 되는지** 미리 볼 수 있습니다.

더미 모델로 연결을 확인했으면 진짜 모델로 바꿔 답의 품질을 봅니다. **연결과 품질을 따로 확인하는 것**이 이 방법의 핵심입니다.

## 5. 작업 시험도 Claude Code에게 시킬 수 있습니다

서버를 켜는 것뿐 아니라, 내 작업에 맞는 답을 정하고 결과를 확인하는 일까지 맡길 수 있습니다.

```text
4010번에 켜 둔 더미 모델 서버(aimock)로 내 Langflow 작업을 시험해 줘.
- 작업의 단계마다 지침의 낱말로 구분해서 정해 둔 답을 돌려주게 dummy.json을 고쳐 줘
- 작업을 한 번 실행하고, 단계마다 모델이 받은 글과 돌려준 답을 표로 보여 줘
- 앞 단계의 답이 다음 단계에 그대로 들어갔는지 확인해 줘
```

---

## 정리

1. 만들면서는 **Run component**와 **Inspect output**으로 한 단계씩 확인합니다.
2. 이미 실행한 것은 **Traces**에서 봅니다.
3. 여러 번 비교하려면 단계마다 **Write File**을 붙입니다.
4. 연결이 의심되면 **더미 모델**로 먼저 확인하고, 그다음 진짜 모델로 바꿔 품질을 봅니다.

다음 편에서는 스캔 문서와 PDF, 워드, 엑셀 파일을 AI가 읽을 수 있는 글로 바꿉니다.

---

Langflow 1.14.1에서 시험했습니다. 더미 모델은 aimock 1.62.0으로 두 단계 작업, Agent의 도구 호출, 오류까지 돌려 봤습니다. `curl` 명령은 맥에서 실행해 확인했고, 윈도우에서는 해 보지 않았습니다. 4절과 5절의 부탁 문장은 Claude Code 2.1.358에 한 번씩 넣어 확인했습니다. 4절에서는 서버를 켜고 답이 오는지까지 확인해 줬고, 5절에서는 문의를 요약하고 답장을 쓰는 작업에 맞게 `dummy.json`을 고쳐 두 단계가 이어진 것을 표로 보여 줬습니다. Node.js가 이미 있는 컴퓨터라 Node.js를 설치하는 과정은 확인하지 못했고, `dummy.json`을 고치면 반영되게 해 달라는 줄은 시험한 뒤에 더했습니다.

## 참고 문헌

- CopilotKit, 「aimock」. <https://github.com/CopilotKit/aimock>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- 2편: [찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
- 3편: [지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)
- 4편: [여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)
- **5편 (지금):** 잘 안 될 때 단계별로 확인하기
- 6편: [문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)
- 7편: [메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)
