---
title: "들어가며 — 같은 장비에서 로컬 LLM을 두 배 빠르게, 성능도 유지하면서"
date: 2027-01-01
tags: [LLM, 로컬LLM, 온프레미스, 튜닝, 추론엔진, 양자화, 시리즈개요]
canonical_url: https://daehyoung.github.io/blog/local-llm-speed/00-overview/
license: CC BY-NC 4.0
series: "로컬 LLM을 더 빠르게 — 속도를 2배로: 튜닝 가이드"
description: "로컬 LLM이 느릴 때 장비부터 바꿔야 할까. 엔진, 초안, 설정, 양자화를 차례로 바꿔 가며 속도를 재고, 빨라진 뒤에도 답이 나빠지지 않았는지 확인하는 방법까지 네 편으로 정리했다."
---

> 시리즈 「로컬 LLM을 더 빠르게 — 속도를 2배로: 튜닝 가이드」의 들어가는 글입니다. 아래 차례에서 궁금한 편으로 바로 가면 됩니다.

로컬 LLM을 설치해서 쓰다 보면 느리다고 느낄 때가 많습니다. 그럴 때 먼저 떠오르는 방법은 더 좋은 그래픽 카드를 사거나 더 작은 모델로 바꾸는 것입니다. 그런데 16GB 그래픽 카드 한 장에서 같은 모델(Qwen4 35B-A3B)을 돌려 보니, 엔진과 설정, 양자화 파일에 따라 초당 43토큰이 나오기도 하고 243토큰이 나오기도 했습니다.

이 시리즈는 장비와 모델을 정한 다음에 **무엇을 바꾸면 얼마나 빨라지는지**, 그리고 **빨라진 뒤에도 답이 그대로인지 어떻게 확인하는지**를 정리한 것입니다.

## 속도 튜닝과 품질 테스트

튜닝은 크게 두 가지 일로 나뉩니다.

| | 속도 튜닝 (1\~3편) | 품질 테스트 (4편) |
|---|---|---|
| 묻는 것 | 얼마나 빨라졌나 | 답이 나빠지지 않았나 |
| 다루는 것 | 엔진, 초안, 설정, 장비, 양자화 | 양자화와 긴 컨텍스트가 답에 미치는 영향 |
| 재는 것 | 생성 속도, 입력을 읽는 속도, 긴 컨텍스트에서의 속도 | 어려운 과제의 정답률, 긴 컨텍스트에서 생기는 문제 |

둘을 나눈 까닭은 속도를 올리는 방법 가운데 답을 바꾸는 것이 있기 때문입니다. 양자화 비트를 줄이면 빨라질 수 있지만 가중치의 값도 달라집니다. 속도만 재면 답이 나빠진 것을 모르고 지나갑니다.

## 차례

### 속도 튜닝

**[1편 · 같은 장비, 같은 모델인데 엔진만 바꿔도 두 배](/blog/local-llm-speed/01-inference-engines-best-combo/)** — llama.cpp, Strata, Basalt, Splash를 장비 넷에서 써 보고 고른 조합

- [지금 쓰는 조합](/blog/local-llm-speed/01-inference-engines-best-combo/#먼저-결론--지금-쓰는-조합)
- [네 엔진은 무엇을 노리고 만들었나](/blog/local-llm-speed/01-inference-engines-best-combo/#네-엔진은-무엇을-노리고-만들었나)
- [엔진별 장단점](/blog/local-llm-speed/01-inference-engines-best-combo/#엔진별-장단점)
- [고르는 순서](/blog/local-llm-speed/01-inference-engines-best-combo/#고르는-순서)

**[2편 · 다음 토큰을 미리 짐작하고 한꺼번에 검산한다](/blog/local-llm-speed/02-draft-token-speedup/)** — n-gram, MTP, DFlash가 속도를 올리는 원리

- [병목은 어디인가](/blog/local-llm-speed/02-draft-token-speedup/#1-병목은-어디인가--토큰-하나가-나오기까지)
- [한 번 읽을 때 여러 칸을 같이 계산한다](/blog/local-llm-speed/02-draft-token-speedup/#2-한-번-읽을-때-여러-칸을-같이-계산한다)
- [초안을 누가 내느냐](/blog/local-llm-speed/02-draft-token-speedup/#초안을-누가-내느냐)

**[3편 · 설정, 장비, 양자화 — 무엇을 바꾸면 얼마나 빨라지나](/blog/local-llm-speed/03-speed-tuning/)** — 16GB 그래픽 카드에서 설정을 정하는 순서와, RAM과 양자화 비트를 바꾼 효과

- [설정 맞추기](/blog/local-llm-speed/03-speed-tuning/#2-설정-맞추기)
- [장비 바꾸기](/blog/local-llm-speed/03-speed-tuning/#3-장비-바꾸기--ram의-효과가-가장-컸다)
- [양자화 비트 줄이기](/blog/local-llm-speed/03-speed-tuning/#4-양자화-비트-줄이기--장비에-따라-효과가-다르다)
- [무엇부터 바꿀까](/blog/local-llm-speed/03-speed-tuning/#6-정리--무엇부터-바꿀까)

### 품질 테스트

**[4편 · 빨라진 뒤에도 답은 그대로인가](/blog/local-llm-speed/04-quality-testing/)** — 양자화와 긴 컨텍스트의 품질을 재는 법

- [모델을 의심하기 전에 시험 도구부터](/blog/local-llm-speed/04-quality-testing/#2-모델을-의심하기-전에-시험-도구부터)
- [양자화와 품질](/blog/local-llm-speed/04-quality-testing/#3-양자화와-품질)
- [긴 컨텍스트에서 생기는 문제의 종류](/blog/local-llm-speed/04-quality-testing/#5-긴-컨텍스트에서-생기는-문제의-종류)
- [재는 법](/blog/local-llm-speed/04-quality-testing/#6-재는-법--길이만-바꾼다)

## 어디부터 읽을까

| 지금 상황 | 읽을 곳 |
|---|---|
| 어떤 엔진을 쓸지 정하지 못했다 | [1편](/blog/local-llm-speed/01-inference-engines-best-combo/) |
| MTP, DFlash가 무엇인지 모르겠다 | [2편](/blog/local-llm-speed/02-draft-token-speedup/) |
| 엔진은 정했는데 느리다 | [3편 2절](/blog/local-llm-speed/03-speed-tuning/#2-설정-맞추기) |
| 더 낮은 비트의 파일로 바꿔도 될지 모르겠다 | [3편 4절](/blog/local-llm-speed/03-speed-tuning/#4-양자화-비트-줄이기--장비에-따라-효과가-다르다), [4편 3절](/blog/local-llm-speed/04-quality-testing/#3-양자화와-품질) |
| 긴 문서를 넣으면 답이 이상해진다 | [4편 5절](/blog/local-llm-speed/04-quality-testing/#5-긴-컨텍스트에서-생기는-문제의-종류) |

어떤 모델을 쓸지부터 정해야 한다면 시리즈 [「로컬 LLM은 지금 어디까지 왔나」](/blog/local-llm-csat/00-overview/)를 먼저 읽는 것이 좋습니다.

---

#### 시리즈 내비게이션

- **들어가는 글 (지금):** 같은 장비에서 로컬 LLM을 두 배 빠르게, 성능도 유지하면서
- **첫 편:** [1편 · 같은 장비, 같은 모델인데 엔진만 바꿔도 두 배](/blog/local-llm-speed/01-inference-engines-best-combo/)
