---
title: "어떤 장비가 있어야 하나 — 양자화 파일과 장비 세 갈래"
date: 2026-12-07
tags: [LLM, 로컬모델, 온프레미스, 양자화, MoE, 벤치마크]
canonical_url: https://daehyoung.github.io/blog/local-llm-csat/02-hardware/
license: CC BY-NC 4.0
series: "로컬 LLM은 지금 어디까지 왔나"
series_order: 2
---

> 📚 시리즈 「로컬 LLM은 지금 어디까지 왔나」 2편입니다. 전체 차례는 [개요](/blog/local-llm-csat/00-overview/)에 있습니다.

## 쓴 양자화 파일

같은 모델이라도 어떤 양자화 파일을 쓰느냐에 따라 크기와 결과가 달라집니다. 파일 이름의 `Q8`, `Q6`, `Q4`, `IQ3`, `IQ2`의 숫자는 대략 가중치 하나에 쓰는 비트 수이고, `MXFP4`는 4비트 부동소수점 형식입니다. `UD`는 [Unsloth](https://unsloth.ai/docs/basics/unsloth-dynamic-2.0-ggufs)가 층마다 양자화 방식을 달리 정해 만든 파일이고, `GSQ-RCO`는 오스트리아 IST의 [ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)이 텐서마다 양자화 방식을 골라 정해진 전체 크기에 맞춘 파일입니다.

| 모델 | 쓴 파일 (만든 곳) | 크기 | 이미지 모듈 | MTP | 돌린 곳 |
|---|---|---|---|---|---|
| Qwen3.8 Flash-Next | UD-IQ3_XXS (Unsloth) | 82.0GB | F16 | 켬 (MTP 머리 Q8_0) | Mac Studio, llama.cpp |
| Qwen3.8 Flash-Next | GSQ-RCO IQ3_XXS (ISTA-DASLab) | 75.8GB | 있음 | 켬 | 데스크톱, Strata |
| Qwen3.8 Flash-Next | GSQ-RCO IQ2_XS (ISTA-DASLab) | 68.0GB | 있음 | 기록 없음 | 노트북, Strata |
| Qwen3.8 27B | UD-Q6_K_XL (Unsloth) | 25.3GB | 있음 | 켬 | Mac Studio, llama.cpp |
| Gemma 4 31B | UD-Q6_K_XL (Unsloth) | 27.5GB | 있음 | 켬 | Mac Studio, llama.cpp |
| Nemotron 3.5 Super VL | UD-Q4_K_XL (Unsloth) | 86.9GB | BF16, 1.7GB | 켬 (모델에 내장) | Mac Studio, llama.cpp |
| Mistral Small 4 | UD-Q4_K_XL (Unsloth) | 74.2GB | F16, 0.86GB | 안 씀 (설정에 없음) | Mac Studio, llama.cpp |
| Phi-4-reasoning | Q4_K_M (Ollama) | 11.1GB | 없음 | 기록 없음 | Mac Studio, llama.cpp |
| gpt-oss-120b | MXFP4 (원래 공개된 4비트 형식) | 63.4GB | 없음 | 안 씀 (설정에 없음) | Mac Studio, llama.cpp |
| Inkling 2 Mini | UD-Q8_K_XL (Unsloth) | 22.9GB | 안 씀 (글로만 줌) | 안 씀 | Mac Studio, llama.cpp |
| Muse Glimmer 30B | UD-Q6_K_XL (Unsloth) | 26.3GB | 없음 | 안 씀 (설정에 없음) | Mac Studio, llama.cpp |

Qwen3.8 27B와 Gemma 4 31B의 크기는 지금 저장소에 올라 있는 파일의 크기이고, 나머지는 측정에 쓴 파일의 크기입니다. MTP는 다음 토큰 몇 개를 미리 추측하고 모델이 그것을 확인하게 하는 장치라서, 답의 내용은 바꾸지 않고 속도만 올립니다. 서버 기록을 보면 미리 추측한 토큰이 받아들여진 비율이 Flash-Next는 요청에 따라 66\~100%, Nemotron은 67\~84%였습니다. MTP를 켠 모델과 안 켠 모델이 섞여 있어서, 아래 「이번에 쓴 장비」의 속도와 [3편](/blog/local-llm-csat/03-csat/)의 걸린 시간에는 이 차이도 들어 있습니다. Mistral Small 4는 MTP 대신 별도의 추측용 머리(Eagle)를 안내하는데, 이번에는 쓰지 않았습니다. Muse Glimmer 30B에는 별도의 추측용 모델(DFlash)이 있지만, 이번 서버 설정에는 넣지 않았습니다.

## 모델 크기로 나눈 세 갈래

모델 파일을 어디에 올려 두느냐에 따라 필요한 장비가 세 갈래로 나뉩니다.

| 갈래 | 필요한 장비 | 이번에 잰 모델 (쓴 양자화, 파일 크기) | 이번에 확인한 것 |
|---|---|---|---|
| 작은 모델 (30B 이하): GPU 한 장에 통째로 | 파일보다 큰 GPU 메모리(VRAM) | Phi-4-reasoning (4비트, 11.1GB), Inkling 2 Mini (8비트, 22.9GB), Qwen3.8 27B (6비트, 25.3GB), Muse Glimmer 30B (6비트, 26.3GB), Gemma 4 31B (6비트, 27.5GB) | Mac Studio에서만 돌렸고, GPU 한 장으로는 재지 않았습니다 |
| 큰 MoE를 나눠 싣기: 전문가를 RAM과 디스크에 두고 필요할 때 읽음 | GPU 메모리와 RAM을 합쳐 파일보다 작아도 됨(모자란 만큼 디스크에서 읽음). 대신 느림 | Qwen3.8 Flash-Next (3비트 75.8GB, 2비트 68.0GB) | GPU 16GB + RAM 32GB, GPU 8GB + RAM 64GB에서 공통 과목 만점. Mac Studio보다 두 배쯤 느림 |
| 큰 모델을 통째로: 큰 통합 메모리나 큰 VRAM | 파일보다 큰 메모리(이번에는 통합 메모리 96GB) | gpt-oss-120b (4비트 MXFP4, 63.4GB), Mistral Small 4 (4비트, 74.2GB), Qwen3.8 Flash-Next (3비트, 82.0GB), Nemotron 3.5 Super VL (4비트, 86.9GB) | 모두 Mac Studio에서 돌았고, Nemotron은 겨우 들어갔습니다 |

파일 크기는 모델 본체만 센 것입니다. 이미지 모듈과, 대화가 길어질수록 늘어나는 KV 캐시 메모리가 따로 듭니다.

## 4비트, 3비트로 줄이면 얼마나 되나

같은 모델도 양자화를 더 하면 파일이 작아지고, 그만큼 한 단계 작은 장비에 들어갑니다. 아래 표의 4비트, 3비트 크기는 Unsloth가 Hugging Face에 올린 파일(UD-Q4_K_XL, UD-Q3_K_XL)의 크기입니다(2026년 12월 4일 기준, 1GB는 10억 바이트). 이번 시험에서는 「쓴 파일」만 쟀고, 4비트, 3비트 파일의 점수는 재지 않았습니다.

| 모델 | 매개변수 | 쓴 파일 (양자화) | 쓴 파일 크기 | 4비트 | 3비트 |
|---|---|---|---|---|---|
| Phi-4-reasoning | 14B | Q4_K_M (4비트, Ollama) | 11.1GB | 8.9GB | 7.4GB |
| Inkling 2 Mini | 전체 26.4B, 토큰당 3.4B | UD-Q8_K_XL (8비트) | 22.9GB | 17.6GB | 13.6GB |
| Qwen3.8 27B | 27B | UD-Q6_K_XL (6비트) | 25.3GB | 17.7GB | 13.1GB |
| Muse Glimmer 30B | 약 29.6B | UD-Q6_K_XL (6비트) | 26.3GB | 15.9GB | 13.4GB |
| Gemma 4 31B | 31B | UD-Q6_K_XL (6비트) | 27.5GB | 18.8GB | 15.4GB |
| gpt-oss-120b | 전체 117B, 토큰당 5.1B | MXFP4 (4비트) | 63.4GB | 63.0GB | 62.6GB (Q3_K_M) |
| Mistral Small 4 | 전체 119B, 토큰당 6.5B | UD-Q4_K_XL (4비트) | 74.2GB | 74.2GB | 54.8GB |
| Qwen3.8 Flash-Next | 전체 125B, 토큰당 6B | UD-IQ3_XXS (3비트), GSQ-RCO IQ3_XXS (3비트), GSQ IQ2_XS (2비트) | 82.0GB, 75.8GB, 68.0GB | 111.3GB | 89.5GB |
| Nemotron 3.5 Super VL | 전체 120B, 토큰당 12B | UD-Q4_K_XL (4비트) | 86.9GB | 86.9GB | 65.8GB |

- 작은 모델은 4비트면 16\~19GB, 3비트면 13\~15GB입니다.
- Phi-4-reasoning은 쓴 파일도 4비트(Q4_K_M)인데 11.1GB라서, 4비트 열의 Unsloth 파일(8.9GB)보다 큽니다. 같은 4비트라도 만든 곳에 따라 크기가 다릅니다. 쓴 파일은 층마다 Q, K, V를 합쳐 둔 어텐션 가중치 40개를 16비트 그대로 두었고, 이것만 3.15GB입니다. 이 가중치까지 4비트로 줄였다면 약 8.9GB가 되어 Unsloth 파일과 크기가 같아집니다. Ollama가 왜 이 가중치를 줄이지 않았는지는 확인하지 않았습니다.
- Qwen3.8 Flash-Next는 4비트 파일이 111.3GB라 96GB 메모리에 통째로 올릴 수 없고, 3비트 파일(89.5GB)도 빠듯합니다. 나눠 싣는 방식이면 메모리보다 큰 파일도 돌릴 수 있지만(아래), 4비트 파일은 어느 방식으로도 재지 않았습니다.
- Mistral Small 4와 Nemotron은 3비트 파일이 4비트보다 약 20GB 작습니다.
- gpt-oss-120b는 원래 4비트(MXFP4)로 공개된 모델이라, 다른 양자화를 골라도 파일 크기가 거의 같습니다(2비트부터 8비트까지 62.6\~64.5GB).
- 양자화를 더 할수록 답의 질이 떨어질 수 있습니다. 조대형이 Inkling 2 Mini를 써 보니 양자화에 따른 성능 감소가 체감될 정도였고, 8비트 파일은 생각보다 좋았습니다.

**작은 모델**(30B 이하)은 파일 전체가 GPU 메모리에 들어가야 빠릅니다. 이번에 쓴 6비트, 8비트 파일은 23\~28GB라서, 이미지 모듈과 KV 캐시까지 생각하면 32GB급 GPU 한 장이 맞습니다. 4비트 파일(16\~19GB)이면 24GB GPU 한 장에 들어가고, 3비트 파일(13\~15GB)은 16GB GPU에도 들어가지만 이미지 모듈과 KV 캐시를 더하면 빠듯합니다. Phi-4-reasoning은 Unsloth의 4비트 파일(8.9GB)이면 12GB GPU에도 들어갈 크기입니다. 제작사도 비슷하게 적었습니다. Muse Glimmer 30B는 약 4비트로 줄여 24GB나 32GB 메모리 안에서 돌게 했고, Inkling 2 Mini는 VRAM 32GB 이상을 권합니다. 다만 이번에는 이 모델들을 GPU 한 장에서 재지 않았으므로, 이 단락은 파일 크기와 모델 카드로 어림한 것입니다.

**큰 MoE를 나눠 싣는 방식**은 MoE가 토큰마다 일부 전문가만 쓴다는 점을 이용합니다. 전문가 일부만 GPU 메모리에 두고, 나머지는 RAM이나 디스크에서 필요할 때 읽어 옵니다. Strata가 이렇게 돌고, llama.cpp에도 MoE 전문가 가중치를 CPU 쪽 메모리에 두는 옵션(`--cpu-moe`, `--n-cpu-moe`)이 있습니다. 이번에 이 방식으로 돌린 것은 Flash-Next뿐입니다. 데스크톱은 RAM(32GB)이 파일(75.8GB)보다 작아서 디스크에서도 읽어 와야 했는데, 속도 시험에서 전문가 파일을 더 빠른 디스크(PCIe 4.0)로 옮기자 한국어 답의 속도가 초당 46.0토큰에서 50.1토큰으로 올랐습니다(2비트 파일). 그러니 이 방식에서는 메모리 크기가 모델이 도느냐를 정하지 않고 얼마나 빠르냐를 정합니다. GPU 메모리와 RAM을 합쳐 48GB인 데스크톱에서 75.8GB 파일이 돌았고, 대신 통째로 올린 Mac Studio보다 느렸습니다(아래). RAM을 늘리면 얼마나 빨라지는지는 따로 재지 않았습니다. 다만 아무리 작아도 되는 것은 아닙니다. GPU 메모리가 8GB인 노트북에서는 이미지 모듈을 GPU에 올리자 전문가를 둘 자리가 모자라 엔진이 멈춰서, 이미지 모듈은 CPU에서 돌렸습니다. gpt-oss-120b, Mistral Small 4, Nemotron도 MoE라서 원리상 같은 방식으로 돌릴 수 있지만 이번에는 재지 않았습니다. Strata는 Inkling 2 Mini도 지원하는데, 「4GiB 카드로도 시작할 수 있다」고 적었습니다.

**큰 모델을 통째로 올리는 방식**은 파일 전체가 들어가는 메모리가 있어야 합니다. Mac Studio처럼 CPU와 GPU가 큰 메모리를 함께 쓰는 장비나, VRAM이 큰 GPU가 이 갈래입니다. gpt-oss-120b는 제작사가 80GB GPU 한 장에 들어간다고 적었습니다. 같은 Flash-Next가 Mac Studio에서는 초당 약 75\~78토큰, 나눠 실은 데스크톱에서는 약 40토큰이었으니 두 배쯤 빠릅니다(엔진도 서로 달랐습니다). 다만 96GB도 여유가 크지는 않아서, Nemotron은 겨우 들어갔습니다(아래).

## 이번에 쓴 장비

장비는 세 대를 썼습니다. 아홉 모델은 모두 Mac Studio에서 돌렸고, 이미지 시험에서 가장 좋은 점수를 낸 Qwen3.8 Flash-Next는 GPU 메모리가 작은 PC 두 대에서도 돌려 봤습니다.

| 장비 | 메모리 | 돌린 모델 | 엔진 | 공통 1\~22번 점수 | 답을 만드는 속도 |
|---|---|---|---|---|---|
| Mac Studio (M5 Ultra) | 통합 메모리 96GB | 아홉 모델 전부 | llama.cpp | 3편 표 | Flash-Next 초당 약 75\~78토큰 (MTP 켬) |
| 데스크톱 (Ryzen 7 8700F, RTX 5060 Ti) | GPU 16GB, RAM 32GB | Flash-Next 3비트 (75.8GB) | Strata | 74/74 | 초당 약 40토큰 (MTP 켬) |
| 노트북 (Ryzen 5 8645HS, RTX 4060 Laptop) | GPU 8GB, RAM 64GB | Flash-Next 2비트 (68.0GB) | Strata | 74/74 | 초당 약 33\~42토큰 (MTP 기록 없음) |

Mac Studio는 CPU와 GPU가 메모리 96GB를 함께 쓰기 때문에 80GB 안팎의 모델 파일을 통째로 올릴 수 있습니다. 다만 여유가 많지는 않습니다. 가장 큰 Nemotron 3.5 Super VL(모델 87GB와 이미지 모듈 1.7GB)은 다른 모델을 모두 내리고 이미지 토큰 수를 기본값으로 두어야 겨우 들어갔고, 도는 동안 스왑이 13GB까지 늘었습니다. 이미지 토큰 수를 올리자 메모리가 모자라서 시작하지 못했습니다.

GPU 메모리가 16GB, 8GB인 PC에서 70GB 안팎의 모델이 돈 것은 MoE라서 가능했습니다. Strata는 전문가 일부를 GPU 메모리에 캐시해 두고, 나머지는 필요할 때 RAM과 디스크에서 읽어 옵니다. 그래서 돌기는 돌지만 느립니다. 공통 22문항에 Mac Studio는 14\~21분이 걸렸고, 데스크톱은 115분, 노트북은 71분이 걸렸습니다. 데스크톱이 노트북보다 오래 걸린 것은 답을 만드는 속도가 비슷한데 모델이 쓴 토큰이 더 많았기 때문입니다(18만 5천 토큰과 13만 토큰). 걸리는 시간은 장비의 속도보다 모델이 얼마나 길게 생각하고 도구를 몇 번 돌리느냐에 더 크게 좌우됐습니다.


---

#### 📚 시리즈 내비게이션

- **개요:** [들어가며 · 2027학년도 수능 수학으로 본 아홉 모델](/blog/local-llm-csat/00-overview/)
- **이전 편:** [1편 · 어떤 모델이 있나 — 로컬 모델 아홉 개의 사양과 특징](/blog/local-llm-csat/01-models/)
- **2편 (지금):** 어떤 장비가 있어야 하나 — 양자화 파일과 장비 세 갈래 ← 현재 글
- **다음 편:** [3편 · 수능 수학으로 재 보기 — 점수보다 먼저 볼 것은 설정](/blog/local-llm-csat/03-csat/)
