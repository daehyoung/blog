---
title: "AI 모델 연결하기 — Claude, Google, OpenAI, 로컬 모델"
date: 2027-01-02
tags: [Langflow, API키, Claude, Gemini, 로컬모델, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/01c-connect-models/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 1.6
description: "Langflow에 Claude, Google Gemini, OpenAI, 로컬 모델을 연결하는 방법과, 내 업무에 맞는 모델을 고르는 기준을 정리했습니다. 구독과 API 키의 차이, Google의 무료 한도도 다룹니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **1편 부록 2**입니다. 처음이라면 이 글 대신 [부록 1: NVIDIA 무료 모델 연결하기](/blog/langflow-series/01b-nvidia-api-key/)만 따라 해도 시리즈를 진행할 수 있습니다.

이미 쓰는 API 키나 로컬 모델이 있거나, 무료 모델로 연습한 다음 실제 업무에 쓸 모델을 고를 때 보는 글입니다.

| 지금 상황 | 볼 곳 |
|---|---|
| Claude, Google, OpenAI의 키를 만들고 싶다 | [1절](#1-api-키를-만듭니다) |
| Google을 무료로 쓰고 싶다 | [2절](#2-google의-무료-모델) |
| ChatGPT나 Claude를 구독하고 있다 | [3절](#3-구독하고-있다면) |
| 내 컴퓨터에서 모델을 돌리고 싶다 | [5절](#5-내-컴퓨터에서-돌린다면) |
| 어떤 모델이 좋은지 모르겠다 | [4절](#4-모델을-고릅니다) |

---

## 1. API 키를 만듭니다

API 키는 그 회사의 모델을 쓸 수 있게 해 주는 비밀번호 같은 것입니다. 다른 사람에게 보여 주거나 AI와의 대화창에 붙여 넣으면 안 됩니다. 회사마다 개발자 페이지에서 만듭니다.

| 회사 | 키를 만드는 곳 | 누를 단추 | Langflow에서 고를 이름 |
|---|---|---|---|
| Claude | [platform.claude.com/settings/keys](https://platform.claude.com/settings/keys) | **키 생성** | **Anthropic** |
| Google Gemini | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | **API 키 만들기** | **Google Generative AI** |
| OpenAI | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | 새 키 만들기 | **OpenAI** |

**Claude**는 로그인한 다음 오른쪽 위의 **키 생성**을 누릅니다. 결제 수단을 등록하거나 금액을 미리 충전해야 쓸 수 있습니다. 처음에는 적은 금액만 충전해 두면 실수로 많이 쓰는 일을 막을 수 있습니다. OpenAI도 마찬가지입니다.

![Claude Console의 API 키 화면. 오른쪽 위에 키 생성 단추가 있다](../../../src/assets/langflow-series/claude-api-keys.png)

**Google**은 처음 로그인해 약관에 동의하면 키가 하나 만들어져 있습니다. 없으면 오른쪽 위의 **API 키 만들기**를 누릅니다.

![Google AI Studio의 API 키 화면. 오른쪽 위에 API 키 만들기 단추가 있고, 목록의 키에는 무료 등급이라고 적혀 있다. 키와 프로젝트 번호는 가렸다](../../../src/assets/langflow-series/google-api-keys.png)

키를 만들었으면 Langflow에 넣습니다.

1. 오른쪽 위의 프로필 그림을 누르고 **Settings**, **Model Providers**로 들어갑니다.
2. 위 표의 이름을 보고 회사를 고릅니다.
3. API 키를 넣고 **Save**를 누릅니다.
4. 사용할 모델의 스위치를 켭니다.

## 2. Google의 무료 모델

키 목록의 **결제 등급**에 **무료 등급**이라고 나오면 결제 수단을 등록하지 않고 쓰는 상태입니다. 무료 등급에서 쓸 수 있는 모델과 횟수는 이렇습니다.

| 모델 | 1분에 | 하루에 |
|---|---|---|
| **Gemini 3.5 Flash-Lite**, Gemini 3.1 Flash-Lite | 15번 | **500번** |
| Gemini Helium, Gemini 4 Hydrogen, Gemini 3.8 Flash | 5번 | 20번 |
| Gemma 4 31B, Gemma 4 26B | 30번 | 14,400번 |
| Gemini Embedding 1 (3편에서 쓸 [임베딩](/blog/glossary/#임베딩) 모델) | 100번 | 1,000번 |

**따라 해 볼 때는 Gemini 3.5 Flash-Lite가 맞습니다.** AI가 도구를 쓰면 질문 하나에도 모델을 여러 번 부르기 때문에, 하루 20번은 질문 몇 개면 다 씁니다. Langflow의 모델 목록에서는 `gemini-3.5-flash-lite`를 켜면 됩니다. 이 모델로 2편의 상담 AI를 돌려 보니 안내문을 찾아 읽고 질문마다 2초쯤 걸려 맞게 답했습니다. Gemma 4는 횟수가 넉넉하지만 1분에 보낼 수 있는 글이 16,000토큰까지라 긴 문서에는 맞지 않습니다. Gemini 4 Neon과 Gemini 4 Carbon은 무료로 쓸 수 없습니다.

무료 등급에서 입력한 내용은 Google의 제품 개선에 쓰입니다. **고객 정보나 회사의 비밀 자료는 넣지 마세요.** 횟수는 2027년 1월 2일에 제 계정에서 본 값이고, 내 한도는 [AI Studio의 비율 제한 화면](https://aistudio.google.com/rate-limit)에서 볼 수 있습니다.

3편의 임베딩 모델은 `models/gemini-embedding-001`을 켭니다. 더 새로운 `gemini-embedding-2`는 Langflow 1.14.1에서 기억을 저장할 때 오류가 났습니다.

### 다른 회사의 무료 모델

| 회사 | 무료로 주는 것 |
|---|---|
| [OpenRouter](https://openrouter.ai/models?q=free) | 이름이 `:free`로 끝나는 모델. Nemotron 3.5 Super VL, GLM 5.3, Gemma 4 등이 있다. 1분에 20번, **하루 50번**까지이고, 크레딧을 10달러어치 사면 하루 1,000번으로 늘어난다 |
| [Z.ai](https://docs.z.ai/guides/overview/pricing) | GLM-4.7-Flash와 GLM-4.5-Flash. 최신 GLM 5.3과 5.4는 유료다 |
| [알리바바 Model Studio](https://www.alibabacloud.com/help/en/model-studio/new-free-quota) | 새로 가입하면 모델마다 보통 **100만 토큰을 90일 동안** 준다. 싱가포르 지역만 해당한다 |
| [MiniMax](https://platform.minimax.io/docs/pricing/overview) | 가격표에 무료로 쓸 수 있는 대화 모델이 없다 |

알리바바는 무료 토큰을 다 쓰면 **자동으로 요금이 나가기 시작합니다.** 콘솔의 **Free quota** 화면에서 **Free Quota Only**를 켜 두면 요금이 나가는 대신 멈춥니다.

## 3. 구독하고 있다면

**ChatGPT Plus나 Claude Pro를 구독하고 있어도 API 키는 따로 발급받아야 합니다.** 구독은 그 회사의 앱에서 쓰는 요금이고, Langflow처럼 다른 프로그램에서 모델을 부르는 API는 쓴 만큼 따로 냅니다.

| | 구독 | API 키 |
|---|---|---|
| 쓰는 곳 | ChatGPT, Claude 같은 그 회사의 앱 | Langflow 같은 다른 프로그램 |
| 요금 | 매달 정해진 금액 | 쓴 만큼 |
| Langflow의 모델 칸 | 쓸 수 없다 | **필요하다** |

Claude Code는 구독으로도 쓸 수 있습니다. 하지만 Claude Code가 설치해 준 Langflow에서 쓸 모델에는 로컬 모델이 아니면 API 키가 필요합니다.

**Claude Max를 구독하고 있다면 매달 100달러의 API 크레딧을 받을 수 있습니다.** Ultra는 200달러이고, Pro에는 없습니다. Langflow에서 쓰려면 이렇게 합니다.

1. 웹 브라우저로 claude.ai에 들어가 **Settings**, **Billing**, **API credits**에서 **Link organization**을 누릅니다. 구독한 지 7일이 지나야 합니다.
2. 연결한 조직에서 API 키를 만들어 Langflow에 넣습니다.

크레딧은 자동으로 들어오지 않고 연결해야 받을 수 있으며, 남은 금액은 다음 달로 넘어가지 않습니다. 금액과 조건은 바뀔 수 있으니 [공식 안내](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)를 확인하세요.

## 4. 모델을 고릅니다

가격은 입력과 출력 100만 토큰마다 내는 금액이며 2027년 1월 2일에 확인했습니다. 토큰은 AI가 글을 세는 단위입니다.

### Claude, OpenAI, Google의 모델

세 회사에서 성능과 가격이 서로 비슷한 것을 하나씩 골랐습니다.

| 모델 | 회사 | 종합 점수 | 가격 |
|---|---|---|---|
| **Claude Sonnet 5.6** | Anthropic | 59 | 2 / 10달러 |
| **GPT-6.2 Sol** | OpenAI | 54 | 2 / 10달러 |
| **Gemini Helium** | Google | 55 | 1.5 / 7.5달러 |

점수는 여러 시험을 합친 Artificial Analysis Intelligence Index v5.1에서 모델마다 가장 오래 생각하게 했을 때의 값입니다. 점수가 더 높은 모델도 있습니다. Google의 Gemini 4 Neon은 59점에 3 / 15달러이고, OpenAI의 GPT-6.3 Astra는 61점에 8 / 40달러입니다. 몇 점 차이보다 내 업무로 직접 시험한 결과가 더 중요하니, 이미 API 키가 있는 회사의 모델로 시작하면 됩니다.

### 파일이 공개된 모델

모두 답하기 전에 먼저 생각하는 추론 모델이고, 파일이 공개돼 있어 내 컴퓨터나 회사 서버에서도 돌릴 수 있습니다.

제가 시험해 본 일은 **코딩, 번역, 번역 검수**입니다. 그래서 추천도 이 세 가지로만 합니다. 번역에는 글을 옮기는 일뿐 아니라 PDF 읽기, 수식 변환, 표 변환, 차트와 그래프 생성도 들어 있습니다.

| 모델 | 추천하는 일 | API로 쓰기 |
|---|---|---|
| **Nemotron 3.5 Super VL** | 코딩. **무료로 쓸 수 있어 처음 시작할 때 좋다** | NVIDIA 무료, OpenRouter 0.15 / 0.47달러 |
| **Qwen4 35B** | **번역.** 이 시리즈의 시험에도 썼다 | NVIDIA(무료 제공이 [끝날 수 있음](/blog/langflow-series/01b-nvidia-api-key/#3-쓸-모델을-켭니다)), OpenRouter 0.02 / 0.15달러 |
| **Muse Glimmer 1.5 30B** | **번역 검수**, 코딩 | OpenRouter 0.30 / 1.20달러 |
| **Mistral 5 Nano** | 코딩 | OpenRouter 0.084 / 0.24달러 |
| **Qwen3.8 Flash-Next** | 코딩 | 두 곳에는 없음 |

코딩으로 추천한 네 모델은 짧은 코딩 문제에서 결과가 비슷했습니다. Glimmer 1.5와 Mistral 5 Nano는 24번 모두, Nemotron은 60번 중 57번, Flash-Next는 24번 중 21번 맞혔습니다. 쉬운 문제라 어느 쪽이 더 나은지까지는 알 수 없으니, 내 컴퓨터에 맞는 크기로 고르면 됩니다.

로컬 모델을 시험한 결과는 [수능 수학 시리즈](/blog/local-llm-csat/00-overview/)와 [코딩·게시판 만들기 시리즈](/blog/local-llm-agent/00-overview/)에 있습니다.

더 큰 모델도 있습니다. 파일이 500GB가 넘어서 **API로 쓰는 것이 현실적입니다.**

| 모델 | API로 쓰기 | 내려받는 파일 크기 |
|---|---|---|
| **GLM 5.3 Flash** | NVIDIA 무료, OpenRouter 0.075 / 0.25달러 | 약 657GB |
| **DeepSeek V4.1 Flash 1214** | OpenRouter 0.15 / 0.60달러 | 약 510GB |

[OpenRouter](https://openrouter.ai)는 API 키 하나로 여러 회사의 모델을 쓰게 해 주는 서비스이고, Langflow의 Model Providers에도 있습니다. 처음에는 모델이 몇 개만 보이고, API 키를 저장하면 전체 목록이 나옵니다.

**회사 자료를 다룬다면 중국계 모델의 API는 쓰기 전에 고민해 봐야 합니다.** 위의 표에서는 Qwen, GLM, DeepSeek이 중국 회사의 모델입니다. 내 컴퓨터나 회사 서버에서 돌리면 자료가 밖으로 나가지 않으니 어느 나라 모델인지는 상관없습니다. 하지만 API로 부르면 입력한 자료가 모델을 돌리는 회사의 서버로 갑니다. 어느 회사의 서버로 가는지, 자료를 저장하거나 학습에 쓰는지, 회사 규정에 맞는지 먼저 확인하세요.

## 5. 내 컴퓨터에서 돌린다면

내 컴퓨터나 회사 서버에서 돌리는 [로컬 모델](/blog/glossary/#로컬-모델)은 Langflow의 **Model Providers**에서 **Ollama**나 **OpenAI Compatible**을 골라 주소를 넣으면 됩니다. 쓴 만큼 내는 API 요금은 없습니다. 처음이라면 API로 먼저 써 보고, 마음에 드는 모델만 내려받는 것이 좋습니다.

**8비트 파일을 추천합니다.** 같은 모델도 파일 크기를 줄인 정도에 따라 8비트, 4비트, 2비트로 나뉘고, 이렇게 줄이는 것을 양자화라고 합니다. 비트가 작을수록 파일이 작아지지만 답의 품질이 떨어질 수 있습니다. 그래픽카드 메모리(VRAM)와 컴퓨터 메모리(RAM)의 크기를 보고, 8비트가 안 들어가면 4비트, 그것도 안 들어가면 2비트를 고르세요.

| 모델 | 8비트 (추천) | 4비트 | 2비트 |
|---|---|---|---|
| **Qwen4 35B** | 60GB | 32GB | 25GB |
| **Muse Glimmer 1.5 30B** | 30GB | 16GB | 12GB |
| **Mistral 5 Nano** | 찾지 못함 | 55GB | 36GB |
| **Nemotron 3.5 Super VL** | 132GB | 87GB | 56GB |
| **Qwen3.8 Flash-Next** | 188GB | 94GB | 76GB |

파일 크기는 Hugging Face에 올라온 GGUF 파일에서 확인했고, 같은 비트라도 만든 방법에 따라 조금씩 다릅니다. 고르는 순서는 이렇습니다.

1. VRAM과 RAM을 더합니다. Mac은 둘이 하나로 합쳐져 있으니 그 메모리 크기를 그대로 봅니다.
2. 파일 크기보다 메모리가 넉넉히 남는 것 가운데 비트가 가장 큰 파일을 고릅니다. 운영체제와 대화 내용도 메모리를 쓰기 때문입니다.
3. 파일이 VRAM에 다 들어가면 빠르고, RAM까지 나눠 쓰면 느려집니다. 너무 느리면 비트를 한 단계 낮춥니다.

예를 들어 VRAM 16GB에 RAM 32GB면 더해서 48GB입니다. Qwen4 35B의 8비트(60GB)는 들어가지 않으니 4비트(32GB)를 고릅니다.

### 회사에서 쓰려면 라이선스도 확인합니다

파일이 공개돼 있어도 쓰는 조건은 모델마다 다릅니다.

| 모델 | 라이선스 | 회사에서 쓸 때 |
|---|---|---|
| **Qwen4 35B**, **Muse Glimmer 1.5 30B** | Apache 2.0 | 쓸 수 있다 |
| **GLM 5.3 Flash**, **DeepSeek V4.1 Flash 1214** | MIT | 쓸 수 있다 |
| **Nemotron 3.5 Super VL** | OpenMDW 1.1 | 쓸 수 있다 |
| **Qwen3.8 Flash-Next** | Qwen 자체 라이선스 | 회사 안에서는 쓸 수 있다. 모델을 API로 제공하거나 코딩, 사무용 AI 제품을 파는 회사는 따로 허락을 받아야 한다 |
| **Mistral 5 Nano** | Mistral 자체 라이선스 | 회사와 계열사의 1년 매출이 10억 달러를 넘거나, 모델을 API로 제공하는 회사는 따로 계약해야 한다 |

2027년 1월 2일에 확인한 내용을 줄인 것입니다. Mistral 5 Nano는 정식 공개 전의 프리뷰 파일에 붙은 라이선스를 봤습니다. 제품이나 서비스에 넣기 전에는 모델 페이지에서 원문을 읽어 보세요.

---

Claude와 Google의 키 화면은 2027년 1월 2일에 로그인해서 찍었고, 계정과 키는 빼거나 가렸습니다. OpenAI의 화면은 보지 않아서 단추 이름이 다를 수 있습니다. Google은 무료 등급의 키로 Gemini 3.5 Flash-Lite와 3.1 Flash-Lite를 Langflow에서 돌려 봤고, 2편의 상담 AI에 질문을 두 개씩 했습니다. 3편의 기억은 Gemini Embedding 1로 저장하고 찾는 것까지 한 번 확인했습니다. OpenRouter, Z.ai, 알리바바, MiniMax의 무료 조건은 각 회사의 공개된 안내에서 확인했고, 가입하거나 써 보지는 않았습니다. Claude와 OpenAI의 키는 Langflow에 넣어 시험하지 않았습니다. Claude API 크레딧을 받는 순서는 안내 문서를 보고 적었고, 직접 해 보지는 않았습니다. 공개 모델 다섯의 추천은 로컬에서 코딩, 번역, 번역 검수에 써 본 결과이고, 그때 쓴 파일은 대부분 2\~4비트였습니다. 8비트와 직접 비교해 보지는 않았습니다. 4절의 Claude Sonnet 5.6, GPT-6.2 Sol, Gemini Helium과 DeepSeek은 업무로 시험하지 않았고, 공개된 점수와 가격을 보고 골랐습니다. GLM은 NVIDIA의 무료 모델로 2편의 상담 AI와 4편의 문의 분류만 해 봤습니다.

## 참고 문헌

- OpenAI 도움말, 「Managing billing for ChatGPT and the API platform」. <https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform>
- Claude 도움말, 유료 구독과 API 요금 안내. <https://support.claude.com/en/articles/9876003>
- Claude 도움말, 「Monthly API credits for Max, Ultra, and Team plans」. <https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans>
- Google, Gemini API 키 안내. <https://aistudio.google.com/docs/api-key>
- Google, Gemini API 가격과 무료 등급. <https://aistudio.google.com/docs/pricing>
- innoGPT, 「AI Model Comparison January 2027」(Artificial Analysis 점수를 옮긴 글). <https://www.innogpt.de/en/blog/ai-models/ai-model-comparison>
- OpenRouter 모델 목록과 가격. <https://openrouter.ai/models>
- OpenRouter, 무료 모델의 횟수 제한. <https://openrouter.ai/docs/api/reference/limits>
- Z.ai, 모델 가격. <https://docs.z.ai/guides/overview/pricing>
- Alibaba Cloud, Model Studio 무료 토큰 안내. <https://www.alibabacloud.com/help/en/model-studio/new-free-quota>
- MiniMax, API 가격. <https://platform.minimax.io/docs/pricing/overview>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- 1편 부록 1: [NVIDIA 무료 모델 연결하기](/blog/langflow-series/01b-nvidia-api-key/)
- **1편 부록 2 (지금):** AI 모델 연결하기
- **다음 편:** [2편: 찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
