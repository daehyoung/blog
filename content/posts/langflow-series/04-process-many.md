---
title: "여러 건을 한꺼번에 처리하기 — Langflow Loop"
date: 2027-01-02
tags: [Langflow, 업무자동화, 워크플로, AI활용, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/04-process-many/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 4
description: "Langflow의 Research Translation Loop 템플릿으로 논문 여러 편을 번역해 보고, 같은 구조를 고객 문의 파일을 종류별로 나누는 일로 바꿔 봅니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **4편**입니다.

고객 문의 50건을 종류별로 나눠야 합니다. 대화창에 하나씩 붙여 넣으면 같은 일을 50번 반복해야 하고, 한꺼번에 붙여 넣으면 몇 건을 빠뜨리기 쉽습니다. 이번에는 **목록에서 한 건씩 꺼내 같은 지시로 처리하고, 결과를 모아 주는 작업**을 만듭니다.

---

## 1. 앞의 두 편과 다른 점

2편과 3편에서는 AI가 다음에 무엇을 할지 정했습니다. 이번에는 순서가 정해져 있고, AI는 한 건을 처리하는 일만 맡습니다.

```mermaid
flowchart LR
    L["목록"] --> N["한 건 꺼내기"] --> W["AI가 처리"] --> Q{"남았나?"}
    Q -- "예" --> N
    Q -- "아니오" --> R["결과 모으기"]
```

꺼내고 모으는 일은 **Loop** Component가 합니다. 목록이 끝나면 반드시 멈추기 때문에, 몇 번 실행될지 미리 알 수 있습니다.

## 2. 템플릿을 그대로 써 봅니다

**New Flow**, **Browse more**를 차례로 누르고 **Research Translation Loop**를 엽니다. 목록에 없으면 [1편의 방법](/blog/langflow-series/01-three-patterns/#3-템플릿을-엽니다)대로 파일을 가져옵니다.

주제를 적으면 논문을 찾아서 한 편씩 번역하는 템플릿입니다.

| Component | 하는 일 |
|---|---|
| **Chat Input** | 찾을 주제를 받는다 |
| **arXiv** | 논문을 찾아 목록을 만든다 |
| **Loop** | 목록에서 한 편씩 꺼내고, 결과를 모은다 |
| **Parser** | 꺼낸 것을 AI가 읽을 글로 만든다 |
| **Language Model** | 한 편을 처리한다 |
| **Chat Output** | 모은 결과를 보여 준다 |

**Language Model**에서 모델을 고르고 실행했더니, 번역이 나오지 않고 **논문을 해설하는 영어 글**이 나왔습니다. **System Message** 칸이 비어 있어서, AI가 무엇을 해야 하는지 몰랐기 때문입니다. 그 칸에 이렇게 적습니다.

```text
당신은 번역가입니다. 입력으로 받은 논문의 제목과 요약을 한국어로 옮깁니다. 번역한 글만 출력합니다.
```

다시 실행하니 한국어 번역이 나왔습니다. 논문 두 편에 걸린 시간도 38초에서 7초로 줄었습니다. 시키지 않은 긴 해설을 쓰지 않았기 때문입니다.

## 3. 고객 문의 분류로 바꿉니다

같은 구조에서 **목록을 가져오는 곳과 지시만 바꾸면** 다른 업무가 됩니다.

### (1) 파일을 준비합니다

엑셀에서 문의를 한 줄에 한 건씩 적고, **CSV UTF-8** 형식으로 저장합니다. 첫 줄에는 칸 이름을 적습니다.

```text
번호,내용
1,지난주에 산 선풍기가 켜지지 않아요. 교환할 수 있나요?
2,주문한 책상이 아직 안 왔어요. 언제 도착하나요?
3,세금계산서를 다시 보내 주세요.
4,의자 높이를 조절하는 방법을 알려 주세요.
5,두 번 결제된 것 같아요. 확인해 주세요.
```

### (2) 목록을 가져오는 곳을 바꿉니다

1. **Chat Input**과 **arXiv** Component를 지웁니다.
2. 왼쪽 **Components** 패널의 **Files & Knowledge**에서 **Read File**을 끌어다 놓고, 준비한 파일을 올립니다. 패널이 보이지 않으면 왼쪽 [아이콘 메뉴](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)의 맨 위 **Components**를 누릅니다.
3. Read File 아래쪽의 출력 이름을 눌러 오른쪽에 **Table**이라고 적힌 것을 고르고(이름은 **Structured Content**나 **Raw Content**로 나옵니다), **Loop**의 **Inputs**로 선을 잇습니다.

### (3) 한 건을 글로 만드는 방법을 바꿉니다

**Parser**의 **Template** 칸을 이렇게 바꿉니다. 중괄호 안에는 파일 첫 줄에 적은 칸 이름을 그대로 씁니다.

```text
{번호}: {내용}
```

### (4) 지시를 바꿉니다

**Language Model**의 **System Message**에 적습니다.

```text
고객 문의 한 건을 읽고 아래 종류 가운데 하나로 나눕니다.
교환·환불 / 배송 / 결제·세금계산서 / 사용 방법 / 기타

아래 형식으로 한 줄만 출력합니다.
번호 | 종류 | 한 줄 요약
```

AI는 한 번에 한 건만 봅니다. 그래서 "전체를 표로 정리해 줘"가 아니라 **한 건을 어떻게 처리할지**를 적어야 합니다.

다 바꾸면 이렇게 됩니다.

<div class="only-light">

![고객 문의 분류 작업. Read File이 Loop로 이어지고, Loop의 Item은 Parser와 Language Model을 거쳐 점선으로 Loop에 돌아온다. Loop의 Done은 Chat Output으로 이어진다](../../../src/assets/langflow-series/loop-canvas-light.png)

</div>
<div class="only-dark">

![고객 문의 분류 작업. Read File이 Loop로 이어지고, Loop의 Item은 Parser와 Language Model을 거쳐 점선으로 Loop에 돌아온다. Loop의 Done은 Chat Output으로 이어진다](../../../src/assets/langflow-series/loop-canvas-dark.png)

</div>

Loop에서 나가는 선은 둘입니다. **Item**은 꺼낸 한 건이 나가는 곳이고, **Done**은 모두 끝난 뒤 모은 결과가 나가는 곳입니다.

## 4. 실행합니다

**Playground**를 열고 **Run Flow**를 누릅니다.

<div class="only-light">

![실행 결과. 문의 다섯 건이 번호, 종류, 한 줄 요약으로 정리돼 있다. 1번은 교환·환불, 2번은 배송, 3번과 5번은 결제·세금계산서, 4번은 사용 방법이다](../../../src/assets/langflow-series/loop-result-light.png)

</div>
<div class="only-dark">

![실행 결과. 문의 다섯 건이 번호, 종류, 한 줄 요약으로 정리돼 있다. 1번은 교환·환불, 2번은 배송, 3번과 5번은 결제·세금계산서, 4번은 사용 방법이다](../../../src/assets/langflow-series/loop-result-dark.png)

</div>

다섯 건을 처리하는 데 6초가 걸렸습니다. 네 번 실행했는데 분류는 모두 같았고, 요약 문장만 조금씩 달랐습니다. 다섯 건 모두 종류가 분명한 문의라서 쉬운 시험이었습니다. 실제 문의에는 두 종류에 걸친 것도 있으니, **내 자료로 먼저 시험해 보세요.**

## 5. 내 업무에 맞게 바꿉니다

| 업무 | 파일에 넣을 것 | 지시 |
|---|---|---|
| 고객 의견 요약 | 의견을 한 줄에 하나씩 | 좋은 점과 불편한 점을 한 줄씩 적는다 |
| 상품 설명 쓰기 | 상품 이름, 재질, 크기 | 세 문장으로 상품 설명을 쓴다 |
| 번역 | 문장을 한 줄에 하나씩 | 영어로 옮긴 글만 출력한다 |

Claude Code를 연결했다면 이렇게 부탁해도 됩니다.

```text
Langflow의 Research Translation Loop 템플릿을 바탕으로,
내가 올린 CSV 파일의 고객 문의를 한 건씩 분류하는 작업을 만들어 줘.
종류는 교환·환불, 배송, 결제·세금계산서, 사용 방법, 기타로 하고,
다섯 건으로 먼저 시험해서 결과를 보여 줘.
```

## 6. 많이 돌리기 전에 확인할 것

1. **다섯 건으로 먼저 시험합니다.** 지시가 틀렸으면 500건이 모두 틀립니다.
2. **넣은 건수와 나온 건수가 같은지 셉니다.** 번호를 함께 출력하게 하면 빠진 것을 찾기 쉽습니다.
3. **몇 건을 골라 사람이 확인합니다.** AI는 틀린 답도 맞는 답과 같은 모양으로 씁니다.
4. **요금은 건수만큼 늘어납니다.** 다섯 건의 요금을 보고 전체 요금을 미리 계산합니다. 1분에 부를 수 있는 횟수가 정해진 무료 모델은 건수가 많으면 중간에 막힐 수 있습니다.

틀린 것만 골라 다시 시키거나, 중간에 끊긴 자리부터 이어서 하는 일은 이 구조로 어렵습니다.

---

## 정리

1. Loop는 **목록에서 한 건씩 꺼내 같은 지시로 처리하고 결과를 모읍니다.**
2. **목록을 가져오는 곳, 한 건을 글로 만드는 방법, 지시** 세 곳을 바꾸면 다른 업무가 됩니다.
3. 지시에는 **한 건을 처리하는 방법**만 적습니다.

여기까지 세 패턴을 모두 만들었습니다. 다음 편에서는 만든 작업이 잘 안 될 때 어느 단계에서 틀렸는지 찾는 방법을 봅니다.

---

Langflow 1.14.1과 로컬 모델 Qwen4 35B로 시험했고, 작업 화면은 NVIDIA의 Nemotron 3.5 Super VL로 바꿔 찍었습니다. 그 모델로도 한 번 실행해 다섯 건이 모두 분류되는 것을 확인했습니다. 고객 문의 다섯 건은 시험하려고 지어낸 것입니다. Component를 바꾸는 일은 화면에서 손으로 하지 않고 Claude Code가 프로그램으로 했고, 완성된 작업을 화면에서 열어 실행했습니다. 5절 표의 업무는 해 보지 않은 예입니다.

## 참고 문헌

- 템플릿: [Research Translation Loop](https://github.com/langflow-ai/langflow-templates/tree/main/embedded_flows/document_intelligence/research_translation_loop)
- Langflow 문서, 「Loop」. <https://docs.langflow.org/loop>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- 2편: [찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
- 3편: [지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)
- **4편 (지금):** 여러 건을 한꺼번에 처리하기
- 5편: [잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)
- 6편: [문서 변환 다루기](/blog/langflow-series/06-beyond-templates/)
- 7편: [메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)
