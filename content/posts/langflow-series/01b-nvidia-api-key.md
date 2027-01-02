---
title: "NVIDIA 무료 모델 연결하기 — 가입부터 API 키, Langflow 설정까지"
date: 2027-01-02
tags: [Langflow, NVIDIA, API키, 업무자동화, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/01b-nvidia-api-key/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 1.5
description: "요금 없이 Langflow를 따라 해 볼 수 있게 NVIDIA의 무료 모델을 연결합니다. 가입, API 키 발급, Langflow 설정, 모델 고르기를 화면과 함께 순서대로 정리했습니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **1편 부록 1**입니다. 로컬 모델이나 다른 회사의 API 키를 이미 쓰고 있다면 [부록 2: AI 모델 연결하기](/blog/langflow-series/01c-connect-models/)를 보세요.

Langflow에는 AI 모델이 들어 있지 않아서, 쓸 모델을 따로 연결해야 합니다. NVIDIA는 여러 회사의 공개 모델을 시험해 볼 수 있게 무료로 제공합니다. 여기서는 이 시리즈의 화면에 나오는 `nvidia/nemotron-3.5-super-vl-120b-a12b`(Nemotron 3.5 Super VL)를 연결합니다.

순서는 네 단계입니다.

1. NVIDIA에 가입하고 API 키를 만듭니다.
2. Langflow에 주소와 키를 넣습니다.
3. 쓸 모델을 켭니다.
4. 작업 화면에서 모델을 고릅니다.

---

## 먼저 알아 둘 조건

무료인 대신 조건이 있습니다.

- **시험용입니다.** 실제 업무나 고객에게 공개하는 서비스에는 쓸 수 없습니다.
- **고객 정보나 회사의 비밀 자료를 넣으면 안 됩니다.** 입력한 내용이 기록되어 제품 개선에 쓰일 수 있습니다.
- 대부분의 모델은 **1분에 40번**까지만 부를 수 있습니다.

모델 페이지에서도 처음에 이런 안내가 나옵니다. **Privacy** 부분에 입력과 출력이 기록된다는 것과, 비밀 정보나 개인정보를 올리지 말라는 내용이 적혀 있습니다.

![Before You Use AI Models 안내 창. Model Outputs와 Privacy 두 문단이 있고 아래에 Acknowledge & Continue 단추가 있다](../../../src/assets/langflow-series/nvidia-terms.png)

## 1. 가입하고 API 키를 만듭니다

[build.nvidia.com/settings/api-keys](https://build.nvidia.com/settings/api-keys)를 엽니다. 로그인하지 않았으면 이런 화면이 나옵니다.

![Sign In to Get Started with NVIDIA AI 화면. 이메일을 적는 칸과 Next 단추가 있다](../../../src/assets/langflow-series/nvidia-sign-in.png)

1. 이메일을 적고 **Next**를 누릅니다. 계속하면 NVIDIA Developer Program에 가입하고 이용 약관에 동의하는 것입니다.
2. 계정이 있으면 로그인합니다. 없으면 계정을 만드는 화면이 나옵니다. 비밀번호를 두 번 적고, **사람입니다**에 체크하고, **계정 만들기**를 누릅니다.

![NVIDIA 계정 만들기 화면. 이메일, 암호, 비밀번호 확인 칸과 사람입니다 확인 칸이 있고, 아래에 계정 만들기 단추가 있다. 이메일은 가렸다](../../../src/assets/langflow-series/nvidia-create-account.png)

3. 이메일로 받은 6자리 코드를 적고 **계속**을 누릅니다. 이메일에 있는 링크를 눌러도 됩니다.

![이메일 확인 화면. 6자리 코드를 적는 칸과 취소, 계속 단추가 있다. 이메일과 코드는 가렸다](../../../src/assets/langflow-series/nvidia-verify-email.png)

4. 패스키를 만들지 묻습니다. 패스키는 비밀번호 대신 지문이나 얼굴로 로그인하는 방법입니다. 지금 필요하지 않으면 **나중에**를 누릅니다.

![패스키 만들기 화면. 아래에 나중에와 지금 만들기 단추가 있다](../../../src/assets/langflow-series/nvidia-passkey.png)

5. 맞춤 추천과 소식 메일을 받을지 묻습니다. 원하는 것만 체크하고 **제출하기**를 누릅니다.

![거의 다 됐습니다 화면. 추천 설정 동의와 개발자 소식 받기 두 가지 체크 칸이 비어 있고, 아래에 제출하기 단추가 있다](../../../src/assets/langflow-series/nvidia-consent.png)

6. **NVIDIA Cloud Account**의 이름을 정합니다. 앞에서 만든 로그인 계정을 연결할 작업 공간의 이름입니다. **Account Name**에 `my-langflow`처럼 나중에 알아볼 이름을 적고 **Create NVIDIA Cloud Account**를 누릅니다.

![Create an NVIDIA Cloud Account 화면. Account Name을 적는 칸과 Create NVIDIA Cloud Account 단추가 있다](../../../src/assets/langflow-series/nvidia-cloud-account.png)

7. 전화번호를 확인합니다. **API 키를 만들려면 꼭 해야 합니다.** **Location**에서 나라를 고르고, 전화번호를 적고, **Send Code to Phone**을 누릅니다. **Skip**을 누르면 넘어갈 수는 있지만 키를 만들 수 없습니다.

![We'll need to verify your phone number 화면. Location과 Phone Number 칸이 있고, 아래에 Skip과 Send Code to Phone 단추가 있다](../../../src/assets/langflow-series/nvidia-verify-phone.png)

8. 문자로 받은 6자리 코드를 적고 **Verify Account**를 누릅니다. 문자가 오는 데 90초까지 걸릴 수 있습니다.

![Enter One-Time Password 화면. 6자리 코드를 적는 칸과 Verify Account 단추가 있다](../../../src/assets/langflow-series/nvidia-phone-code.png)

9. 확인이 끝나면 **API Keys** 화면이 나옵니다. **Generate API Key**를 누릅니다.

![API Keys 화면. 아직 만든 키가 없다는 No API Keys 글 아래에 Generate API Key 단추가 있다](../../../src/assets/langflow-series/nvidia-api-keys.png)

10. **Key Name**에 알아볼 이름을 적고, **Expiration**에서 키를 쓸 기간을 고르고, **Generate Key**를 누릅니다. 기간이 지나면 키를 쓸 수 없으니 그때 새로 만들어 바꿔 넣어야 합니다.

![Generate API Key 창. Key Name에 langflow-agent, Expiration에 7 days가 있고, 아래에 Cancel과 Generate Key 단추가 있다](../../../src/assets/langflow-series/nvidia-generate-key.png)

11. `nvapi-`로 시작하는 키가 나오면 **Copy Key**를 눌러 복사합니다. 창을 닫으면 목록에는 키의 일부만 보이니, **닫기 전에 복사해서 Langflow에 넣으세요.** 넣는 방법은 2절에 있습니다.

창을 닫으면 만든 키가 목록에 나옵니다. **Expiration**이 이 키를 쓸 수 있는 마지막 날짜입니다.

![API Keys 목록. langflow-agent 키의 Expiration이 01/09/2027이고 Active 칸에 ACTIVE라고 적혀 있다. Key ID와 키 값은 가렸다](../../../src/assets/langflow-series/nvidia-key-list.png)

API 키는 비밀번호와 같습니다. 다른 사람에게 보내거나 AI와의 대화창에 붙여 넣지 말고, 바로 다음 단계에서 Langflow에 넣으세요.

## 2. Langflow에 주소와 키를 넣습니다

Langflow에서 오른쪽 위의 프로필 그림을 누르고 **Settings**, **Model Providers**로 들어갑니다. 목록에서 **OpenAI Compatible**을 고릅니다. NVIDIA는 목록에 따로 없지만, OpenAI와 같은 방식으로 부를 수 있어서 이것으로 연결합니다.

<div class="only-light">

![OpenAI Compatible 설정 화면. 1번은 Base URL, 2번은 API Key, 3번은 저장 단추 자리, 4번은 모델 검색 칸, 5번은 Language Models 아래 nvidia/nemotron-3.5-super-vl-120b-a12b의 켜진 스위치이다](../../../src/assets/langflow-series/nvidia-langflow-light.png)

</div>
<div class="only-dark">

![OpenAI Compatible 설정 화면. 1번은 Base URL, 2번은 API Key, 3번은 저장 단추 자리, 4번은 모델 검색 칸, 5번은 Language Models 아래 nvidia/nemotron-3.5-super-vl-120b-a12b의 켜진 스위치이다](../../../src/assets/langflow-series/nvidia-langflow-dark.png)

</div>

| 번호 | 칸 | 할 일 |
|---|---|---|
| 1 | **Base URL** | `https://integrate.api.nvidia.com/v1`을 적습니다 |
| 2 | **API Key** | 복사한 키를 붙여 넣습니다. 저장한 뒤에는 점으로 가려져 보입니다 |
| 3 | **Save** | 누르면 저장됩니다. 저장한 뒤에는 그림처럼 **Disconnect**와 **Replace**로 바뀝니다 |
| 4 | **Search models** | 저장하면 나타납니다. `super-vl`을 적습니다 |
| 5 | 스위치 | **Language Models** 아래의 `nvidia/nemotron-3.5-super-vl-120b-a12b`를 켭니다 |

## 3. 쓸 모델을 켭니다

저장하면 모델이 30여 개 나오는데, 처음에는 몇 개만 켜져 있습니다. **켜지 않은 모델은 작업 화면의 목록에 나오지 않습니다.** 그래서 위 표의 4번과 5번을 꼭 해야 합니다.

같은 이름이 **Embedding Models** 아래에도 한 번 더 나옵니다. 대화와 답변에 쓰는 것은 위쪽 **Language Models**에 있는 것이니, 아래쪽은 끈 채로 둡니다.

**NVIDIA 사이트에서 본 모델이 검색되지 않을 수도 있습니다.** Langflow는 NVIDIA가 API로 알려 주는 목록만 보여 줍니다. 2027년 1월 2일에는 33개였습니다. 사이트에는 내려받아서 직접 돌려야 하는 모델이나, 영상과 과학 계산처럼 다른 방식으로 부르는 모델도 함께 나와 있습니다. 목록은 수시로 바뀝니다.

**무료로 쓸 수 있는 모델도 바뀝니다.** 모델 페이지의 **Free Endpoint**가 **Available**이면 무료입니다. Super VL이 나중에 안 되면 아래 모델을 켜서 쓰세요. 2027년 1월 2일에 모두 무료로 표시돼 있었고, 2편의 상담 AI에서 질문에 맞게 답했습니다.

- `z-ai/glm-5.3-flash`
- `thinkingmachines/inkling-2-mini`
- `nvidia/nemotron-3.5-lightning-30b-a3b`

무료 모델은 여럿이 함께 쓰기 때문에 같은 모델도 시간에 따라 안 될 수 있습니다. 시험한 날에도 어떤 모델은 잘 되다가 잠시 뒤에 서버가 바쁘다는 오류를 냈습니다.

`qwen/qwen4-35b-a3b`도 그날 무료 키로 답이 왔지만, 모델 페이지에는 **Free Endpoint**가 **Not available**로 적혀 있어서 언제 막힐지 모릅니다.

[3편](/blog/langflow-series/03-remember-and-answer/)까지 따라 할 계획이면 임베딩 모델도 필요합니다. 그런데 2027년 1월 2일에는 NVIDIA 목록에 있는 임베딩 모델이 모두 오류를 냈습니다. 임베딩은 내 컴퓨터에서 돌리는 `bge-m3`나 Google의 무료 모델을 쓰세요. 고르는 방법은 [3편의 2절](/blog/langflow-series/03-remember-and-answer/#2-저장소를-만듭니다)에 있습니다.

## 4. 작업 화면에서 모델을 고릅니다

작업 화면에서 **Agent**나 **Language Model** Component의 **Language Model** 칸을 누르고 `nvidia/nemotron-3.5-super-vl-120b-a12b`를 고릅니다. 이름이 길어서 화면에는 뒷부분이 잘려 보입니다.

<div class="only-light">

![Agent의 Language Model 칸을 누른 화면. OpenAI Compatible 아래의 목록에서 nvidia/nemotron-3.5-super-vl-120b-a12b가 선택돼 있다](../../../src/assets/langflow-series/pick-model-light.png)

</div>
<div class="only-dark">

![Agent의 Language Model 칸을 누른 화면. OpenAI Compatible 아래의 목록에서 nvidia/nemotron-3.5-super-vl-120b-a12b가 선택돼 있다](../../../src/assets/langflow-series/pick-model-dark.png)

</div>

**Playground**를 열고 "안녕하세요"라고 보내 봅니다. 답이 오면 연결이 끝난 것입니다.

**모델 목록이 나왔다고 키가 맞는 것은 아닙니다.** NVIDIA의 모델 목록은 키가 없어도 나오고, 답을 만들 때에만 키를 확인합니다. 그래서 답이 오는지까지 꼭 확인해야 합니다.

## 5. 잘 안 될 때

| 증상 | 확인할 것 |
|---|---|
| 목록은 나오는데 실행하면 `401`이나 `Unauthorized`가 나온다 | API 키가 비었거나 틀렸거나, 정해 둔 기간이 지났습니다. 키를 다시 복사해 넣고 **Replace**를 누릅니다 |
| 모델이 하나도 나오지 않는다 | Base URL이 `/v1`로 끝나는지 봅니다 |
| **Language Model** 목록에 모델이 없다 | 3절의 스위치를 켰는지 봅니다. 켰는데도 없으면 목록 아래의 **Refresh List**를 누릅니다 |
| 오래 기다리다가 `No streaming chunk received for 120.0s`가 나온다 | 그 모델이 2분 동안 답을 보내지 않은 것입니다. 나중에 다시 하거나 3절의 다른 모델로 바꿉니다 |
| `529`나 `Service temporarily overloaded`가 나온다 | 그 모델의 서버가 바쁜 것입니다. 잠시 뒤에 다시 하거나 다른 모델로 바꿉니다 |
| 잘 되다가 `429`가 나온다 | 1분에 부를 수 있는 횟수를 넘은 것입니다. 잠시 기다렸다가 다시 합니다 |

키를 다른 사람이 봤다면 NVIDIA의 API 키 페이지에서 그 키를 지우고 새로 만드세요.

---

2027년 1월 2일에 계정을 새로 만들면서 화면을 찍었고, 개인정보는 가렸습니다. 가입 화면은 바뀔 수 있습니다. 발급받은 키를 Langflow 1.14.1에 넣고, 2편의 상담 AI와 4편의 문의 분류가 Nemotron 3.5 Super VL로 실행되는 것을 확인했습니다. 키 없이 불러 보니 모델 목록은 나왔고, 답 만들기와 임베딩은 `401`로 거절됐습니다. 임베딩 모델 일곱 개는 키를 넣고 두 번씩 불렀는데 모두 오류가 났습니다. `429`에 대한 설명은 직접 겪은 것이 아닙니다.

## 참고 문헌

- NVIDIA, 「API Quickstart」. <https://docs.api.nvidia.com/nim/docs/api-quickstart>
- NVIDIA, 「Nemotron 3.5 Super VL」 모델 페이지. <https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b>
- NVIDIA, 「GLM 5.3 Flash」 모델 페이지. <https://build.nvidia.com/z-ai/glm-5-3-flash>
- NVIDIA, 「Qwen4 35B A3B」 모델 페이지. <https://build.nvidia.com/qwen/qwen4-35b-a3b>
- NVIDIA, 「NVIDIA API Trial Terms of Service」. <https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- **1편 부록 1 (지금):** NVIDIA 무료 모델 연결하기
- 1편 부록 2: [AI 모델 연결하기](/blog/langflow-series/01c-connect-models/)
- **다음 편:** [2편: 찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
