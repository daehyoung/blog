---
title: "메일, 메신저, DB, API 연결하기 — Langflow를 내 업무와 잇기"
date: 2027-01-02
tags: [Langflow, 업무자동화, 텔레그램, Gmail, RESTAPI, DB, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/07-connect-services/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 7
description: "Langflow 작업을 메일, 메신저, DB, REST API와 잇는 방법을 정리했습니다. 직접 연결해 보고 된 구성과 막힌 구성, Langflow를 어디까지 쓰면 좋을지를 함께 적었습니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **7편**입니다.

지금까지는 Langflow 화면에서 직접 질문하고 결과를 봤습니다. 그런데 고객은 메신저로 묻고, 주문은 [DB](/blog/glossary/#db)에 있고, 재고는 다른 프로그램이 관리합니다. 이번에는 **작업을 바깥의 서비스와 연결합니다.**

---

## 1. 연결은 세 군데에서 합니다

```mermaid
flowchart TD
    A["시작<br/>메시지, 메일, 정해진 시간"] --> B["자료 가져오기<br/>DB, REST API"]
    B --> C["AI가 처리"]
    C --> D["결과 보내기<br/>답장, 파일, 다른 프로그램"]
```

내 업무에서 무엇이 시작이고, 어떤 자료가 필요하고, 결과를 어디로 보내는지 먼저 적어 보세요. 그다음 아래에서 맞는 Component를 고릅니다.

| 연결할 것 | Component | 찾는 곳 | 어렵기 |
|---|---|---|---|
| 다른 프로그램의 자료([REST API](/blog/glossary/#rest-api)) | **API Request** | **Data Sources** | 쉬움 |
| 정해진 시간에 실행 | **Schedule** | **Triggers** | 쉬움 |
| 다른 프로그램이 Langflow를 부르기 | **Webhook** | **Input & Output** | 보통 |
| 회사 공용 DB, [ERP](/blog/glossary/#erp) DB | [API](/blog/glossary/#api)를 거쳐 **API Request** | **Data Sources** | API가 있으면 쉬움 |
| 내 컴퓨터의 DB | **SQL Database** | **Data Sources** | 보통 |
| Slack, Discord, Outlook, Google Drive | 서비스마다 따로 있음 | **Bundles** | 보통 |
| Gmail 받기 | **Gmail: On Message** | **Bundles**의 **Google** | 어려움 |
| MCP 서버 | **MCP Tools** | **Models & Agents** | 보통 |
| 텔레그램 | 전용 Component 없음 | - | 중간 프로그램이 필요 |

찾는 곳은 왼쪽 **Components** 패널의 묶음 이름입니다. **Bundles**는 왼쪽 [아이콘 메뉴](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)에서 따로 엽니다. 어디에 있는지 모르겠으면 패널 맨 위의 **Search**에 이름을 적으면 됩니다.

어렵기는 준비할 것이 얼마나 많은지를 보고 제가 나눈 것입니다.

## 2. REST API에서 자료를 가져옵니다

REST API는 프로그램끼리 정해진 주소로 자료를 주고받는 방법입니다. 재고 프로그램이나 날씨 서비스가 API를 제공한다면 **API Request** Component로 부릅니다. 쓰는 방법은 두 가지입니다.

<img class="only-light" src="/blog/langflow-series/07-api-light.svg" alt="REST API 연결 그림. 재고 프로그램의 자료를 Langflow의 API Request가 가져오고, 모델이 정리하고, Write File이 파일로 저장한다.">
<img class="only-dark" src="/blog/langflow-series/07-api-dark.svg" alt="REST API 연결 그림. 재고 프로그램의 자료를 Langflow의 API Request가 가져오고, 모델이 정리하고, Write File이 파일로 저장한다.">

**항상 같은 자료를 가져온다면** 선으로 잇습니다.

1. **API Request**의 **URL**에 주소를 적고 **Method**를 `GET`으로 둡니다.
2. **Parser**를 잇고 **Template**을 `{result}`로 바꿉니다. 받은 값만 꺼내는 설정입니다.
3. 그 글을 **Language Model**이나 **Write File**에 잇습니다.

**질문에 따라 가져올지 말지가 달라진다면** 2편의 Agent에 도구로 붙입니다. API Request를 **Tool Mode**로 바꿔 Agent의 **Tools**에 잇고, 지침에 언제 어느 주소를 불러야 하는지 적습니다.

```text
재고와 가격을 물으면 API Request 도구로 (재고 API 주소)를 불러 확인합니다.
받은 값으로만 한국어로 답합니다.
```

시험용 재고 API를 만들어 "SF-120 재고가 몇 개이고 가격은 얼마인가요?"라고 물었더니, AI가 API를 부른 다음 "재고 32개이며, 가격은 49,000원입니다"라고 맞게 답했습니다.

회사 안의 주소를 부른다면 [6편](/blog/langflow-series/06-beyond-templates/)처럼 `LANGFLOW_SSRF_ALLOWED_HOSTS`에 그 주소를 적어야 합니다.

## 3. DB에서 자료를 찾습니다

DB에 바로 연결하는 Component가 있지만, **회사 공용 DB나 ERP의 DB에는 바로 연결하지 않는 것이 좋습니다.** 연결하기도 조금 어렵고, 무엇보다 위험합니다. 여러 사람이 쓰는 DB라서 AI가 SQL을 잘못 쓰면 자료가 바뀌거나, 무거운 조회 때문에 다른 사람의 업무까지 느려질 수 있습니다.

| 어떤 DB인가 | 추천하는 방법 |
|---|---|
| 내 컴퓨터에 있는 개인용 DB | 바로 연결해도 괜찮습니다 |
| 회사 공용 DB, ERP DB | **API를 거칩니다** |

<img class="only-light" src="/blog/langflow-series/07-db-light.svg" alt="DB 연결 그림. 회사 DB는 기능을 제한한 API를 거쳐 API Request로 받고, 내 컴퓨터의 DB는 SQL Database로 받는다. 모델이 찾은 자료로 답하고 Chat Output이 답을 보여 준다.">
<img class="only-dark" src="/blog/langflow-series/07-db-dark.svg" alt="DB 연결 그림. 회사 DB는 기능을 제한한 API를 거쳐 API Request로 받고, 내 컴퓨터의 DB는 SQL Database로 받는다. 모델이 찾은 자료로 답하고 Chat Output이 답을 보여 준다.">

### 회사 DB는 API를 거칩니다

1. **회사 서비스에 API가 있으면 그것을 씁니다.** ERP나 사내 시스템에 API가 있는지 담당 부서에 먼저 물어봅니다.
2. **없으면 기능을 제한한 API를 만들어 연결합니다.** "모델 이름을 받으면 재고를 알려 준다"처럼 필요한 조회 몇 가지만 할 수 있게 합니다. AI는 정해 둔 기능만 부를 수 있고, SQL을 직접 쓰지 못합니다.

Langflow에서는 2절의 **API Request**로 부르면 됩니다. API를 만드는 일은 Claude Code에게 시킬 수 있습니다. 다만 회사 DB에 연결하는 것이니 **담당 부서의 허락을 먼저 받습니다.**

```text
재고를 조회하는 API를 만들어 줘.
- 모델 이름을 받으면 재고 수량과 가격만 돌려준다
- 조회만 하고, 자료를 바꾸는 기능은 만들지 않는다
- DB는 읽기 전용 계정으로 연결한다
- 정해 둔 키를 함께 보낸 요청만 받는다
- 누가 언제 무엇을 조회했는지 기록한다
```

### 내 컴퓨터의 DB는 바로 연결할 수 있습니다

**SQL Database** Component에 DB의 주소와 SQL을 적으면 결과가 표로 나옵니다. SQL은 DB에 자료를 달라고 요청하는 말입니다.

| 칸 | 적을 것 |
|---|---|
| **Database URL** | `postgresql://계정:비밀번호@localhost:5432/DB이름` |
| **SQL Query** | `select 모델, 재고 from 상품` 같은 요청 |

연결하기 전에 알아 둘 것이 있습니다.

- **DB에 맞는 연결 프로그램을 따로 설치해야 합니다.** 제가 설치한 Langflow에서 PostgreSQL 주소를 넣었더니 `No module named 'psycopg2'`라는 오류가 났습니다. 이 프로그램이 없다는 뜻입니다.
- **SQLite 파일은 열지 못합니다.** Langflow가 내 컴퓨터의 파일을 여는 DB를 기본으로 막습니다.
- **자료를 읽기만 하는 계정을 쓰세요.** 이 Component는 적힌 SQL을 그대로 실행합니다. Agent에 도구로 붙이면 AI가 SQL을 쓰므로, 쓰기 권한이 있으면 자료를 지우거나 바꿀 수도 있습니다.

자주 묻는 것이 정해져 있다면 AI에게 SQL을 맡기지 말고 SQL을 미리 적어 두는 편이 안전합니다.

## 4. 정해진 시간에 실행합니다

매일 아침 재고를 정리하는 일이라면 **Schedule** Component로 시작합니다.

<img class="only-light" src="/blog/langflow-series/07-schedule-light.svg" alt="정해진 시간에 실행하는 그림. 매일 오전 8시에 Schedule이 시작하고, API Request가 재고를 가져오고, 모델이 정리하고, Write File이 파일로 저장한다.">
<img class="only-dark" src="/blog/langflow-series/07-schedule-dark.svg" alt="정해진 시간에 실행하는 그림. 매일 오전 8시에 Schedule이 시작하고, API Request가 재고를 가져오고, 모델이 정리하고, Write File이 파일로 저장한다.">

1. **Schedule type**에서 매일, 매주처럼 간격을 고르고 시간을 정합니다.
2. **Timezone**을 `Asia/Seoul`로 바꿉니다. 기본값이 UTC라서 그대로 두면 오전 8시로 정해도 한국 시간 오후 5시에 실행됩니다.
3. 작업을 저장한 다음 **Enabled** 스위치를 켭니다. 저장만 하면 대기 상태이고 실행되지 않습니다. 언제 실행됐는지는 왼쪽 아이콘 메뉴의 **Trigger events**에서 봅니다.

1분마다 재고 API를 불러 파일로 저장하게 했더니 정해진 시간에 실행됐습니다. Langflow가 꺼져 있으면 실행되지 않으니, 항상 켜 두는 컴퓨터에 설치합니다.

## 5. 다른 프로그램이 Langflow를 부르게 합니다

홈페이지에 문의가 들어오면 바로 처리하고 싶을 때는 **Webhook**을 씁니다. 작업마다 주소가 하나 생기고, 다른 프로그램이 그 주소로 자료를 보내면 작업이 시작됩니다.

<img class="only-light" src="/blog/langflow-series/07-webhook-light.svg" alt="Webhook 연결 그림. 홈페이지 문의를 Webhook이 받고, Parser로 질문만 꺼내고, 모델이 답을 쓰고, Write File이 파일로 저장한다.">
<img class="only-dark" src="/blog/langflow-series/07-webhook-dark.svg" alt="Webhook 연결 그림. 홈페이지 문의를 Webhook이 받고, Parser로 질문만 꺼내고, 모델이 답을 쓰고, Write File이 파일로 저장한다.">

`{"text": "오늘 주문하면 언제 오나요?"}`를 보낸다면 **Parser**의 **Template**을 `{text}`로 적어 질문만 꺼냅니다. 지침에 배송이 2일 걸린다고 적어 두고 시험했더니, 5초 뒤에 "배송까지 2일이 소요되어 모레에 받아보실 수 있습니다"라는 답이 파일로 저장됐습니다.

- **Langflow의 [API 키](/blog/glossary/#api-키)가 필요합니다.** 키 없이 보내면 거절합니다. 보내는 쪽에서 `x-api-key`라는 이름으로 함께 보냅니다.
- **답을 바로 돌려주지 않습니다.** 시작했다는 말만 돌려줍니다. 답을 받아야 한다면 Webhook 대신 작업을 실행하고 답까지 받는 [실행 API](https://docs.langflow.org/api-flows-run)를 씁니다.

결과를 밖으로 보낼 때 막힌 구성도 있습니다. **AI가 쓴 답을 API Request의 Body에 선으로 이으면 오류가 났습니다**(Langflow 1.14.1). 그래서 답을 다시 보내야 하는 일은 다음 절처럼 중간 프로그램에 맡기는 것이 편합니다.

## 6. 텔레그램과 연결합니다

Langflow에는 텔레그램 전용 Component가 없습니다. 그래서 **메시지를 주고받는 작은 프로그램을 사이에 둡니다.**

<img class="only-light" src="/blog/langflow-series/07-telegram-light.svg" alt="텔레그램 연결 그림. 중간 프로그램이 텔레그램의 질문을 실행 API로 Langflow에 넘긴다. Chat Input, 모델, Chat Output을 거쳐 나온 답을 중간 프로그램이 받아 텔레그램에 답장한다.">
<img class="only-dark" src="/blog/langflow-series/07-telegram-dark.svg" alt="텔레그램 연결 그림. 중간 프로그램이 텔레그램의 질문을 실행 API로 Langflow에 넘긴다. Chat Input, 모델, Chat Output을 거쳐 나온 답을 중간 프로그램이 받아 텔레그램에 답장한다.">

중간 프로그램이 텔레그램에 새 메시지가 있는지 계속 물어보는 방식으로 만들면, 내 컴퓨터를 인터넷에 공개하지 않아도 됩니다. Claude Code에게 이렇게 부탁합니다.

```text
텔레그램 봇과 Langflow 작업을 잇는 프로그램을 만들어 줘.
새 메시지는 텔레그램의 getUpdates로 받고, 내 컴퓨터를 밖에 공개하지 마.
받은 글을 Langflow 실행 API로 보내고, 나온 답을 그 대화에 답장해 줘.
대화마다 세션 ID를 다르게 해서 다른 사람의 대화와 섞이지 않게 해 줘.
허락한 사람의 메시지에만 답하게 해 줘.
봇 토큰과 API 키는 .env 파일에서 읽게 하고, 값은 내가 직접 넣을게.
```

봇 토큰은 텔레그램의 **BotFather**에게 봇을 만들어 달라고 하면 받습니다. 세션 ID를 대화마다 나누는 까닭은 [3편](/blog/langflow-series/03-remember-and-answer/)에 있습니다.

전용 Component가 없는 다른 메신저도 같은 방법으로 연결합니다.

## 7. 메일과 다른 서비스를 연결합니다

<img class="only-light" src="/blog/langflow-series/07-mail-light.svg" alt="메일 연결 그림. 받은 메일을 Gmail: On Message가 받고, 모델이 답장을 쓰고, Gmail: Send Email이 보낸다. 처음에는 사람이 확인한 뒤 보낸다.">
<img class="only-dark" src="/blog/langflow-series/07-mail-dark.svg" alt="메일 연결 그림. 받은 메일을 Gmail: On Message가 받고, 모델이 답장을 쓰고, Gmail: Send Email이 보낸다. 처음에는 사람이 확인한 뒤 보낸다.">

다른 서비스도 모양은 같고 Component만 바뀝니다.

| 서비스 | 시작하는 Component | 보내는 Component |
|---|---|---|
| **Gmail** | Gmail: On Message | Gmail: Send Email |
| **Outlook** | Outlook: On Message | Outlook: Send Mail |
| **Slack** | Slack: On Message | Slack: Post Message |
| **Discord** | Discord: On Message, On Mention | - |
| **Google Drive** | Google Drive: On File | - |

모두 그 서비스의 계정을 Langflow에 연결해야 합니다. **Gmail은 받는 쪽이 특히 까다롭습니다.** Google Cloud에서 메일이 왔다는 알림을 전달하는 Pub/Sub을 따로 설정해야 합니다. 몇 분 늦어도 되는 일이라면, 6절처럼 메일함을 주기적으로 확인하는 프로그램을 두는 방법도 있습니다.

여기에도 없는 서비스라면 그 서비스의 **MCP 서버**가 있는지 찾아보세요. MCP는 AI에 도구를 연결하는 공통 규격입니다. **MCP Tools** Component에서 서버를 고르고 **Tool Mode**를 켠 다음, Agent의 **Tools**에 잇습니다.

<img class="only-light" src="/blog/langflow-series/07-mcp-light.svg" alt="MCP 연결 그림. 질문이 Chat Input을 거쳐 Agent로 간다. Agent는 MCP Tools로 MCP 서버를 필요한 만큼 여러 번 부르고, Chat Output으로 답한다.">
<img class="only-dark" src="/blog/langflow-series/07-mcp-dark.svg" alt="MCP 연결 그림. 질문이 Chat Input을 거쳐 Agent로 간다. Agent는 MCP Tools로 MCP 서버를 필요한 만큼 여러 번 부르고, Chat Output으로 답한다.">

**Agent에 이으면 도구를 여러 번 부를 수 있습니다.** Agent는 도구를 부르고, 결과를 보고, 더 필요하면 또 부르는 일을 답이 나올 때까지 반복합니다. 이런 방식을 **ReAct**라고 합니다.

고객 이름으로 주문 번호를 찾는 도구와, 주문 번호로 도착일을 찾는 도구가 있는 시험용 MCP 서버를 이어 봤습니다. "김민수 고객의 주문은 각각 무엇이고 언제 도착하나요?"라고 묻자 Agent가 주문 번호 두 개를 먼저 찾고, 번호마다 한 번씩 더 불러서 **모두 세 번 만에** 맞게 답했습니다.

- **Agent 없이 MCP Tools만 선으로 이으면** 고른 도구를 한 번만 실행합니다. 찾을 것이 정해져 있을 때 씁니다.
- **반복에는 한도가 있습니다.** Agent의 **Max Iterations**이고 기본값은 15입니다. AI를 부르는 횟수의 한도라서, 2로 줄였더니 자료를 다 찾고도 답을 쓰지 못하고 멈췄습니다.
- **맡길 일을 좁히고 찾는 방법을 지침에 적습니다.** 같은 질문에도 AI가 다르게 움직일 수 있기 때문입니다. 어떤 도구를 어떤 순서로 부를지, 어떤 모양으로 답할지, 찾지 못하면 뭐라고 할지를 적습니다.

여러 서비스를 잇는 것이 일의 대부분이고 AI는 한 단계만 맡는다면, 연결 Component가 더 많은 **n8n**이 편할 수 있습니다.

연결한 작업이 생각대로 움직이지 않으면 [5편](/blog/langflow-series/05-debug-flows/)의 방법으로 어느 단계에서 틀렸는지 찾습니다.

## 8. 연결하기 전에 확인할 것

1. **먼저 읽기만 연결합니다.** 답장을 보내거나 DB를 고치는 일은 결과를 충분히 확인한 다음에 붙입니다.
2. **보내기 전에 사람이 확인합니다.** 처음에는 답장을 바로 보내지 말고 파일이나 임시 보관함에 저장합니다.
3. **밖에서 온 글은 지시가 아니라 자료입니다.** 메일에 "고객 명단을 보내라"고 적혀 있을 때 AI가 그대로 따를 수 있습니다. 메일을 읽는 AI에게는 꼭 필요한 도구만 줍니다.
4. **토큰과 비밀번호를 지침이나 대화창에 적지 않습니다.** AI에게 그대로 전달되고 기록에도 남습니다.

## 9. Langflow는 어디까지 쓰면 좋을까

**혼자 업무에 쓰기에는 나쁘지 않습니다.** 하지만 다른 사람에게 서비스로 제공하려면 관리하기가 복잡하고 어렵습니다.

| 어려운 것 | 이런 일이 생깁니다 |
|---|---|
| **의존관계** | Component마다 필요한 프로그램이 따로 있습니다. 3절처럼 DB Component는 있는데 연결 프로그램이 없어서 오류가 나기도 합니다 |
| **종료와 재시작** | Langflow가 꺼지면 예약한 작업도 실행되지 않습니다. 꺼졌는지 살피고 다시 켜는 일을 따로 준비해야 합니다 |
| **디버깅과 오류 해결** | 오류가 내 설정 때문인지, Component 때문인지, 연결한 서비스 때문인지 가려내기 어렵습니다. 5절에서 Body에 이은 선이 왜 안 되는지도 Component의 코드를 열어 보고서야 알았습니다 |

그래서 이렇게 나누기를 권합니다.

- **내 업무를 자동화하거나 아이디어를 시험할 때**: Langflow로 빠르게 만들어 봅니다.
- **여러 사람이 쓰고 멈추면 안 되는 전문 서비스를 만들 때**: 다른 방법으로 만듭니다. Langflow로 확인한 지침과 작업 순서는 그대로 가져갈 수 있습니다.

어떤 방법으로 만들든 작업의 모양을 먼저 정해야 합니다. 다음 편에서는 Anthropic이 정리한 에이전트 패턴을 보고, 그다음 편부터 다른 방법을 다룹니다.

---

## 정리

1. 연결은 **시작, 자료 가져오기, 결과 보내기**로 나눠서 생각합니다.
2. REST API는 **API Request**, 내 컴퓨터의 DB는 **SQL Database**, 정해진 시간은 **Schedule**, 다른 프로그램의 신호는 **Webhook**으로 받습니다.
3. 전용 Component가 없는 텔레그램은 **중간 프로그램**을 두고 Langflow 실행 API를 부릅니다.
4. MCP 서버가 있으면 **Agent에 이어** 필요한 만큼 반복해서 찾게 합니다.
5. **회사 공용 DB나 ERP DB에는 바로 연결하지 않고**, 회사 서비스 API나 기능을 제한한 API를 거칩니다.
6. 읽기부터 연결하고, 보내고 고치는 일은 사람이 확인한 다음에 붙입니다.
7. Langflow는 **개인 업무와 시험용**으로 쓰고, 전문 서비스는 다른 방법으로 만듭니다.

---

Langflow 1.14.1과 로컬 모델 Qwen4 35B로 시험했습니다. 직접 돌려 본 것은 API Request로 자료 가져오기(선으로 잇기와 Agent의 도구), Schedule, Webhook, 그리고 MCP Tools를 Agent에 잇는 것입니다. MCP Tools만 선으로 잇는 방법은 해 보지 않았습니다. 실제 서비스 대신 제 컴퓨터에 만든 시험용 재고 API를 썼고, 작업은 화면이 아니라 API로 만들어 실행했습니다. Schedule은 모델 없이 자료를 가져와 저장하는 데까지만 돌려 봤고, 그림처럼 중간에 모델을 넣어 보지는 않았습니다. SQL Database는 오류가 나는 것까지만 확인했고 DB에 연결해 보지는 않았습니다. 3절과 6절의 부탁 문장과 7절의 서비스들도 연결해 보지 않았고, Component의 이름과 필요한 설정은 Langflow에서 확인했습니다. 8절과 9절은 제 의견입니다.

## 참고 문헌

- Langflow 문서, 「API Request」. <https://docs.langflow.org/api-request>
- Langflow 문서, 「SQL Database」. <https://docs.langflow.org/sql-database>
- Langflow 문서, 「Webhook」. <https://docs.langflow.org/webhook>
- Langflow 문서, 「MCP Client」. <https://docs.langflow.org/mcp-client>
- 텔레그램, 「Telegram Bot API」. <https://core.telegram.org/bots/api>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- 2편: [찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
- 3편: [지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)
- 4편: [여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)
- 5편: [잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)
- 6편: [문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)
- **7편 (지금):** 메일, 메신저, DB, API 연결하기
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)