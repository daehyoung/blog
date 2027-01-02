---
title: "문서 변환 다루기 — 스캔 문서와 PDF 변환부터 워드, 엑셀까지"
date: 2027-01-02
tags: [Langflow, 업무자동화, Docling, PDF변환, OCR, 입문]
canonical_url: https://daehyoung.github.io/blog/langflow-series/06-beyond-templates/
license: CC BY-NC 4.0
series: "업무 자동화 — Langflow로 따라 만들기"
series_order: 6
description: "템플릿 세 개로 어려운 일을 정리하고, 그중 가장 먼저 만나는 스캔 문서와 PDF를 Docling으로 바꿔 봅니다. 한글 스캔본은 언어를 정해 주지 않으면 글자가 사라졌습니다."
---

> 시리즈 [「업무 자동화 — Langflow로 따라 만들기」](/blog/langflow-series/00-overview/)의 **6편**입니다.

4편에서는 고객 문의를 CSV 파일로 준비해서 AI에게 맡겼습니다. 그런데 회사에 있는 자료는 대개 그런 모양이 아닙니다. 종이를 스캔한 파일, 사진으로 찍은 서류, 표가 많은 PDF입니다. 이런 파일은 **AI에게 맡기기 전에 글로 바꿔야 합니다.**

---

## 1. 템플릿만으로 어려운 일

세 패턴을 만들어 보면 아래와 같은 일에서 막힙니다.

| 막히는 일 | 필요한 것 |
|---|---|
| **스캔 문서, 이미지, PDF를 읽어야 한다** | 글로 바꾸는 단계를 앞에 넣는다 (이 글) |
| 틀린 것만 골라 다시 시켜야 한다 | 결과를 검사하고 되돌려 보내는 단계 |
| 수천 건을 처리하다가 끊긴 자리부터 이어 가야 한다 | 어디까지 했는지 저장하는 곳 |
| 담당자의 승인을 며칠 기다려야 한다 | 멈췄다가 다시 시작하는 기능 |
| 비용의 상한을 정확히 지켜야 한다 | 실행할 때마다 비용을 세고 멈추는 코드 |

첫 번째는 준비 단계만 더하면 지금까지 만든 작업을 그대로 쓸 수 있습니다. 나머지 넷은 작업의 구조를 바꿔야 해서 9편부터 다룹니다. 그 전에 7편에서 메일, 메신저, [DB](/blog/glossary/#db), [API](/blog/glossary/#api)를 연결하고, 8편에서 에이전트 패턴을 정리합니다.

## 2. 파일을 먼저 글로 바꿉니다

순서는 이렇습니다.

```mermaid
flowchart TD
    A["스캔 문서, 이미지, PDF"] --> B["글로 바꾸기"]
    B --> C{"원본과 비교해 확인<br/>(사람 또는 프론티어 모델)"}
    C -- "빠지거나 틀림" --> D["설정을 바꿔 다시"]
    D --> B
    C -- "맞음" --> E["Langflow에 넣기"]
    E --> F["번역, 요약, 분류"]
```

바꾼 결과는 [**Markdown**](/blog/glossary/#markdown)(`.md`)으로 저장합니다. 사람도 읽을 수 있고 AI도 잘 읽는 형식입니다.

먼저 내 PDF가 어느 쪽인지 확인하세요. PDF를 열어 글자를 마우스로 끌어 봅니다.

- **글자가 선택되면** 글자가 들어 있는 PDF입니다. 그대로 꺼내면 됩니다.
- **선택되지 않으면** 종이를 찍은 그림입니다. 그림에서 글자를 읽어 내는 [**OCR**](/blog/glossary/#ocr)이 필요합니다.

**엑셀과 워드 문서도 [Docling](/blog/glossary/#docling)으로 바꾸면 됩니다.** 글자가 이미 들어 있는 파일이라 OCR이나 [VLM](/blog/glossary/#vlm)이 필요 없습니다. 한글이 든 워드와 엑셀 파일을 하나씩 바꿔 봤더니 글자와 표가 그대로 나왔습니다. 다만 세 가지를 확인하세요.

- **엑셀의 수식**: 수식을 다시 계산하지 않고 파일에 저장된 결과를 가져옵니다. 프로그램이 만든 엑셀 파일에서는 합계 칸이 비어 나왔습니다. 그런 파일은 엑셀에서 열어 한 번 저장한 다음 바꿉니다.
- **엑셀의 시트 이름**: 시트마다 표는 나왔지만 시트 이름은 빠졌습니다. 이름이 중요하면 표 안에 적어 둡니다.
- **파일 형식**: 한글(`.hwp`)과 옛날 워드(`.doc`) 파일은 6절에서 쓸 Langflow의 Component가 받지 않습니다. `.docx`나 PDF로 저장해서 넣습니다.

## 3. 몇 장뿐이라면 이미지를 읽는 모델에게 바로 맡깁니다

Langflow의 기본 템플릿에는 스캔한 PDF를 글로 바꿔 주는 것이 없습니다. 대신 이미지를 AI에게 보여 주는 템플릿이 있어서, **지시만 바꾸면 스캔 이미지를 글로 옮기는 작업**이 됩니다.

1. **New Flow**, **Browse more**를 차례로 누르고 **Image Sentiment Analysis**를 엽니다. 원래는 사진의 분위기를 판단하는 템플릿입니다.
2. **Language Model**에서 이미지를 읽을 수 있는 모델을 고릅니다. 이 시리즈에서 쓴 Qwen4 35B도 이미지를 읽습니다.
3. **System Message**를 아래 글로 바꿉니다.
4. **Playground**에서 스캔 이미지를 첨부하고 "이 문서를 옮겨 줘"라고 적습니다.

```text
이미지에 있는 글을 빠짐없이 Markdown으로 옮깁니다.
표는 Markdown 표로 만듭니다.
읽을 수 없는 글자는 [읽을 수 없음]이라고 적습니다.
이미지에 없는 내용은 쓰지 않습니다.
```

같은 지시와 스캔 이미지 한 장을 Qwen4 35B에 두 번 보냈더니, 두 번 모두 3초 만에 제목, 문장, 표, 목록을 틀린 글자 없이 옮겼습니다.

다만 한 장씩 첨부해야 하고, PDF는 먼저 쪽마다 이미지로 저장해야 합니다. 또 AI가 흐린 글자를 그럴듯하게 지어낼 수 있어서 원본과 대조해야 합니다. 쪽수가 많거나 여러 종류의 파일을 바꾼다면 다음의 전용 도구가 편합니다.

## 4. 여러 쪽이라면 전용 도구로 바꿉니다

| 도구 | 무엇인가 | 이럴 때 |
|---|---|---|
| **[Docling](https://github.com/docling-project/docling)** | PDF, 이미지, 워드, 엑셀, 파워포인트를 Markdown 등으로 바꾸는 무료 프로그램 | **먼저 써 볼 것.** 여러 종류의 파일을 바꿀 때 |
| **[Granite Docling V2](https://huggingface.co/ibm-granite/granite-docling-v2-2b)** | IBM의 문서 변환 모델. 5억 개와 22억 개짜리가 있다 | Docling의 기본 설정으로 표나 수식이 잘 안 될 때 |
| **[Nemotron 3.5 Parse](https://huggingface.co/nvidia/Nemotron-3.5-Parse)** | NVIDIA의 문서 변환 모델. 6.3억 개짜리 | 위와 같고, **한글 문서**이거나 쪽수가 많을 때 |

Docling은 파일을 받아 결과를 저장하는 일까지 해 주는 프로그램이고, 아래 둘은 쪽 이미지 한 장을 글로 바꾸는 모델입니다. 모델 크기는 파라미터 수로 적었습니다. 셋 다 내 컴퓨터에서 돌릴 수 있어서 **자료를 밖으로 보내지 않아도 됩니다.** 라이선스는 Docling이 MIT, Granite Docling V2가 Apache 2.0, Nemotron 3.5 Parse가 OpenMDW 1.1이고, 셋 다 회사 업무에 쓸 수 있습니다.

아래 두 모델처럼 이미지를 보고 글을 쓰는 모델을 **VLM**이라고 합니다. 제가 써 보니 `easyocr` 같은 OCR 프로그램보다 **VLM이 더 정확했고, 대신 속도는 좀 느렸습니다.** 정확해야 하는 문서라면 VLM을, 쪽수가 많아 빨리 끝내야 한다면 OCR을 먼저 시험해 보세요.

두 모델의 성능은 IBM이 20,502쪽으로 비교했습니다. 쪽의 글자를 얼마나 맞게 옮겼는지를 100점 만점으로 잰 값입니다.

| 모델 | 점수 | 1초에 처리한 쪽 |
|---|---|---|
| Granite Docling V2 2B | 95.8 | 10.1 |
| Granite Docling V2 500M | 94.0 | 18.5 |
| Nemotron 3.5 Parse | 91.6 | 20.4 |

IBM이 자기 모델을 포함해서 비교한 것이고, 속도는 서버용 그래픽카드에서 잰 값입니다. 전체 점수는 Granite Docling V2 2B가 높지만, 제가 두 모델을 비교해 봤을 때 **한글 처리는 Nemotron 3.5 Parse가 약간 더 나았습니다.** 점수로 잰 것은 아니고 써 본 느낌입니다. 문서마다 다를 수 있으니 **내 문서 몇 쪽으로 직접 비교해 보고 고르세요.**

## 5. Docling으로 바꿔 봅니다

Docling은 [터미널](/blog/glossary/#터미널)에 명령을 적어 실행합니다. 어렵다면 아래 (7)처럼 설치와 연동을 Claude Code에게 시켜도 됩니다.

### (1) 설치합니다

파이썬 프로그램을 설치해 주는 [uv](https://docs.astral.sh/uv/getting-started/installation/)를 먼저 설치하고, 이렇게 적습니다.

```bash
uv tool install docling
```

처음 실행할 때 필요한 모델 파일을 내려받으므로 시간이 걸립니다.

### (2) 글자가 들어 있는 PDF

OCR을 끄고 바꿉니다.

```bash
docling 설명서.pdf --to md --no-ocr
```

같은 폴더에 `설명서.md`가 생깁니다.

### (3) 스캔한 PDF와 이미지

**한글 문서라면 언어를 꼭 정해 줍니다.** Mac에서는 이렇게 합니다.

```bash
docling 스캔.pdf --to md --ocr-engine ocrmac --ocr-lang ko-KR,en-US
```

`ocrmac`은 Mac에 들어 있는 글자 인식 기능을 씁니다. PNG나 JPG 이미지도 파일 이름만 바꿔 똑같이 하면 됩니다. Windows와 Linux에서는 `easyocr`을 설치하고 `--ocr-engine easyocr --ocr-lang ko,en`으로 바꿉니다.

### (4) 언어를 정하지 않으면

설명서 한 쪽을 만들어 스캔한 것처럼 바꾼 다음, 설정만 바꿔 가며 시험했습니다. 제목 세 개, 문장 두 개, 네 줄짜리 표, 목록 두 줄이 있는 문서입니다.

| 설정 | 결과 |
|---|---|
| OCR 끔 | **아무 글도 나오지 않음** |
| OCR 켬, 언어는 기본값 | **한글이 모두 사라짐.** 표의 영어와 숫자만 남고, 가격의 "원"은 다른 나라의 화폐 기호로 바뀜 |
| OCR 켬, 한국어로 정함 | 제목, 문장, 표, 목록이 모두 나옴. 띄어쓰기 한 곳과 목록 기호 한 곳만 틀림 |

세 번 모두 오류 메시지 없이 끝났습니다. 그래서 **실행이 끝났다고 믿지 말고 결과 파일을 열어 봐야 합니다.**

글자가 들어 있는 PDF를 OCR 없이 바꿨을 때도 표는 정확했지만, "처음켜기전에받침대와"처럼 **띄어쓰기가 거의 사라졌습니다.** `--force-ocr`을 더해 글자가 든 PDF도 그림처럼 읽게 했더니 띄어쓰기는 돌아왔습니다. 하지만 이번에는 목록 두 줄이 "보장이면 더스이알에시중합니다"라는 뜻 모를 한 줄로 바뀌었습니다. 어느 설정도 완벽하지 않으니 결과를 보고 고르세요.

### (5) 더 정확하게: VLM을 연동합니다

Granite Docling V2 2B는 문서 변환 전용 VLM이라서, **Docling에 연동해서 쓰면 됩니다.** 쪽을 이미지로 바꾸고 결과를 합치는 일은 Docling이 합니다. VLM에 필요한 것까지 함께 설치합니다.

```bash
uv tool install --force "docling[vlm]"
```

그다음 모델 이름을 적어 실행합니다.

```bash
docling 스캔.pdf --to md --vlm-model granite_docling_v2_2b
```

Nemotron 3.5 Parse도 모델 이름만 `nemotron_parse_v3_5`로 바꾸면 됩니다. 그래서 같은 문서로 두 모델을 비교하기 쉽습니다.

VLM은 이미지를 보고 바로 글을 쓰기 때문에 `--ocr-engine`과 `--ocr-lang`을 적지 않습니다. 처음 실행할 때 모델 파일을 내려받는데, Granite Docling V2 2B는 5.4GB입니다.

**두 모델을 내 컴퓨터에서 빠르게 돌리려면 [GPU](/blog/glossary/#gpu)가 있어야 합니다.** CPU로 처리하면 속도가 5분의 1에서 10분의 1로 떨어집니다.

### (6) 이미 돌고 있는 모델이 있다면 주소만 적습니다

회사 서버에 Docling과 모델이 이미 돌고 있다면 내 컴퓨터에 아무것도 내려받지 않아도 됩니다. 서버용 Docling인 [Docling Serve](https://github.com/docling-project/docling-serve)에 변환을 요청하면서 **쓸 모델의 주소와 이름을 함께 보냅니다.** 요청할 때마다 다른 모델로 바꿀 수도 있습니다.

```json
{
  "pipeline": "vlm",
  "to_formats": ["md"],
  "vlm_pipeline_custom_config": {
    "model_spec": {
      "name": "qwen4",
      "default_repo_id": "모델 이름",
      "prompt": "이미지에 있는 글을 빠짐없이 Markdown으로 옮깁니다.",
      "response_format": "markdown"
    },
    "engine_options": {
      "engine_type": "api",
      "url": "http://모델-서버-주소/v1/chat/completions",
      "params": { "model": "모델 이름" }
    }
  }
}
```

모델을 바꿀 때는 `url`, 모델 이름 두 곳, `prompt`와 `response_format`을 그 모델에 맞게 고칩니다. 서버를 켤 때 `DOCLING_SERVE_ENABLE_REMOTE_SERVICES`와 `DOCLING_SERVE_ALLOW_CUSTOM_VLM_CONFIG`를 `true`로 정해 두어야 이런 요청을 받습니다.

같은 스캔본을 Docling Serve에 보내면서 모델만 바꿔 봤습니다.

| 모델 | 결과 |
|---|---|
| Qwen4 35B | 글자와 표가 모두 맞음. 제목 표시와 번호 일부가 빠지거나 바뀜. 4\~6초 |
| 첫 번째 Granite Docling(258M) | **성공했다고 나왔지만 결과가 비어 있음.** 영어용 모델이라 한글을 읽지 못함 |

Granite Docling V2와 Nemotron 3.5 Parse는 결과를 적는 형식이 따로 있어서, Docling Serve도 그 형식을 읽을 수 있는 최신 버전이어야 합니다. 시험에 쓴 1.14.3은 두 형식을 지원하지 않았습니다.

여기서도 성공이라는 말만 믿지 말고 결과를 열어 봐야 합니다.

### (7) 설치와 연동은 Claude Code에게 시킵니다

명령어가 어려우면 Claude Code에게 부탁합니다. 이때 **파일을 직접 변환해 달라고 하지 말고, Docling과 VLM을 설치해서 연동해 달라고 합니다.** 변환은 내 컴퓨터의 Docling이 하게 합니다.

```text
내 컴퓨터에 Docling을 설치하고 VLM(granite_docling_v2_2b)을 연동해 줘.
GPU를 쓸 수 있는지 먼저 확인하고, 쓸 수 있으면 GPU로 돌게 해 줘.
폴더를 정해 주면 그 안의 PDF와 스캔 이미지를 Docling이 Markdown으로
바꿔서 저장하는 스크립트를 만들어 줘.
글자가 들어 있는 PDF는 OCR 없이, 스캔본은 VLM으로 바꾸게 해 줘.
시험은 네가 만든 예시 문서로 하고, 내 문서는 열지 마.
다 되면 내가 실행할 명령을 알려 줘.
```

한 번 만들어 두면 다음부터는 알려 준 명령만 실행하면 됩니다. Claude Code가 문서를 직접 읽으면 쪽마다 사용량이 들고 내용이 Anthropic의 서버로 가지만, 이렇게 하면 문서가 내 컴퓨터 안에서만 처리됩니다.

## 6. Langflow에서 자동으로 변환되게 연결합니다

파일이 생길 때마다 명령을 실행하고 결과를 올리는 것은 번거롭습니다. Langflow에는 5절 (6)의 Docling Serve를 부르는 Component가 있어서, **파일을 넣으면 변환해서 저장하는 일까지 자동으로** 하게 만들 수 있습니다. 이 작업은 변환만 합니다. 요약이나 번역은 결과를 확인한 다음에 다른 작업에서 합니다.

### (1) Component 네 개를 잇습니다

완성하면 이런 모양입니다.

<div class="only-light">

![문서 변환 작업. Docling Serve의 Files가 Export DoclingDocument로, 그 Table 출력이 Parser로, Parser의 Parsed Text가 Write File로 이어진다](../../../src/assets/langflow-series/docling-canvas-light.png)

</div>
<div class="only-dark">

![문서 변환 작업. Docling Serve의 Files가 Export DoclingDocument로, 그 Table 출력이 Parser로, Parser의 Parsed Text가 Write File로 이어진다](../../../src/assets/langflow-series/docling-canvas-dark.png)

</div>

**먼저 Component를 꺼냅니다.** 왼쪽 [아이콘 메뉴](/blog/langflow-series/01-three-patterns/#4-화면을-둘러봅니다)의 맨 위에 있는 **Components**를 누르면 패널이 열립니다. 맨 위 **Search**에 `docling`을 적고, 나온 것 가운데 **Docling Serve**와 **Export DoclingDocument**를 가운데 화면으로 하나씩 끌어다 놓습니다.

<div class="only-light">

![왼쪽 패널의 Search에 docling을 적은 화면. Docling 묶음 아래에 Chunk DoclingDocument, Docling, Docling Serve, Export DoclingDocument가 나온다](../../../src/assets/langflow-series/search-docling-light.png)

</div>
<div class="only-dark">

![왼쪽 패널의 Search에 docling을 적은 화면. Docling 묶음 아래에 Chunk DoclingDocument, Docling, Docling Serve, Export DoclingDocument가 나온다](../../../src/assets/langflow-series/search-docling-dark.png)

</div>

나머지 둘도 이름으로 찾거나 아래 묶음을 눌러 찾습니다.

| Component | 찾는 곳 | 정할 것 |
|---|---|---|
| **Docling Serve** | **Bundles**의 **Docling** | **Server address**에 Docling Serve의 주소를 적습니다 |
| **Export DoclingDocument** | **Bundles**의 **Docling** | **Export format**을 `Markdown`으로 둡니다. 아래쪽 출력은 **Table**로 바꿔 Parser에 잇습니다 |
| **Parser** | **Components**의 **Processing** | **Template**을 `{text}`로 바꿉니다 |
| **Write File** | **Components**의 **Files & Knowledge** | **File Name**에 저장할 이름을 적고, **File Format**은 `txt`로 고릅니다. `markdown`을 고르면 맨 위에 `**Message:**`라는 줄이 붙습니다 |

**다음으로 변환 설정을 넣습니다.** 설정을 적는 **Docling options** 칸은 처음에는 보이지 않습니다. Docling Serve를 누르고 위쪽 툴바의 **Parameters**를 누른 다음, 목록 맨 아래의 **Docling options** 옆 **Add**를 누르면 나옵니다.

<div class="only-light">

![Docling Serve의 Component Parameters 목록. 맨 아래에 Docling options가 있고 오른쪽에 Add 단추가 있다](../../../src/assets/langflow-series/docling-parameters-light.png)

</div>
<div class="only-dark">

![Docling Serve의 Component Parameters 목록. 맨 아래에 Docling options가 있고 오른쪽에 Add 단추가 있다](../../../src/assets/langflow-series/docling-parameters-dark.png)

</div>

이 칸에는 5절 (6)의 설정을 넣되 `to_formats` 줄은 뺍니다. Docling Serve Component는 Docling의 결과를 [JSON](/blog/glossary/#json)으로 받아야 하는데, 그 줄이 있으면 받지 못합니다. 모델 서버에 열쇠가 필요하면 `engine_options` 안에 `headers`로 적습니다.

Docling Serve가 회사 안의 주소에 있다면 Langflow를 켤 때 [환경변수](/blog/glossary/#환경변수) `LANGFLOW_SSRF_ALLOWED_HOSTS`에 그 주소를 적어야 합니다. Langflow가 내부 주소로 보내는 요청을 기본으로 막기 때문입니다.

5절의 스캔본을 이 작업에 넣었더니 글자와 표가 모두 맞게 파일로 저장됐습니다. 저장한 파일은 Langflow의 파일 목록에서 볼 수 있습니다.

### (2) 새 파일이 생기면 저절로 실행되게 합니다

Langflow의 작업은 화면을 열지 않고 **API**로도 실행할 수 있습니다. 폴더를 살펴보다가 새 파일이 생기면 이 작업을 실행하는 프로그램을 붙이면 됩니다. Claude Code에게 이렇게 부탁합니다.

```text
Langflow에 Docling Serve, Export DoclingDocument, Parser, Write File을
이어서 문서를 Markdown으로 바꿔 저장하는 작업을 만들어 줘.
변환만 하고 요약이나 번역은 하지 마.
정해 준 폴더에 새 PDF, 이미지, 워드, 엑셀 파일이 생기면
Langflow API로 이 작업을 실행하고,
원본과 같은 이름으로 결과를 저장하게 해 줘.
이미 바꾼 파일은 건너뛰고, 실패하거나 결과가 비어 있으면 목록에 남겨 줘.
시험은 네가 만든 예시 문서로 하고, 내 문서는 열지 마.
```

### (3) 저장한 글을 다음 작업에서 씁니다

저장한 글은 **Read File**로 불러옵니다.

- **문서에 대해 묻고 답하기**: Read File의 글을 Language Model의 지시에 함께 넣습니다.
- **긴 문서를 번역하거나 정리하기**: 글을 나눠 [4편의 Loop](/blog/langflow-series/04-process-many/)로 한 부분씩 처리합니다.

### (4) 다른 템플릿과 Component는

PDF를 다루는 템플릿도 템플릿 모음에 있습니다. 둘 다 파일을 가져와서 씁니다.

| 템플릿 | 하는 일 |
|---|---|
| **[PDF Extraction](https://github.com/langflow-ai/langflow-templates/tree/main/business_funcions/data_and_analytics_augmentation/automating_data_extraction_from_pdfs)** | 계약서나 청구서에서 금액, 날짜처럼 정해 준 항목만 뽑는다 |
| **[Document Formatter & Cleaner](https://github.com/langflow-ai/langflow-templates/tree/main/business_funcions/productivity_%26_automation)** | 스캔본에서 뽑은 지저분한 글을 나눠서 다듬고 하나로 합친다 |

두 템플릿 모두 **Read File**로 파일을 읽습니다. 글자가 들어 있는 PDF라면 그대로 쓸 수 있지만, 스캔본을 읽는 **Advanced Parser**는 꺼져 있습니다. 켜더라도 Docling을 더 설치해야 하고, OCR의 **언어를 고르는 칸이 없습니다.** 이름이 비슷한 **Docling** Component도 마찬가지입니다. 이 Component의 **Pipeline**에서 `vlm`을 고를 수는 있지만, V2가 아니라 영어용으로 나온 첫 번째 Granite Docling(258M)을 씁니다. 그래서 한글 스캔본에는 설정을 직접 적을 수 있는 **Docling Serve** Component를 씁니다.

## 7. 바꾼 다음 확인할 것

1. **쪽수**: 중간에 비어 있는 쪽이 없는지 봅니다.
2. **숫자**: 금액, 날짜, 전화번호를 원본과 대조합니다. 한 글자만 틀려도 뜻이 달라집니다.
3. **표**: 칸이 밀리거나 합쳐지지 않았는지 봅니다.
4. **수식과 차트**: 가장 틀리기 쉽습니다. 원본 이미지를 함께 남겨 둡니다.

여기서 틀린 것은 뒤에서 고쳐지지 않습니다. AI는 잘못 읽은 숫자도 그대로 번역하고 요약합니다.

이 확인은 사람이 해도 되지만, Claude나 GPT, Gemini의 상위 모델 같은 **프론티어 모델에 맡겨도 잘하는 편입니다.** 원본 이미지와 바꾼 글을 함께 주고 이렇게 부탁합니다.

```text
원본 이미지와 변환한 글을 비교해 줘.
빠진 내용, 틀린 글자와 숫자, 칸이 밀린 표를 찾아서
원본의 내용과 변환한 내용을 나란히 적어 줘.
확실하지 않은 것은 고치지 말고 따로 알려 줘.
```

다만 **먼저 테스트해 보고 사용하세요.** 사람이 이미 확인한 몇 쪽에서 숫자나 글자를 일부러 몇 군데 틀리게 바꾼 다음, 모델이 모두 찾아내는지 봅니다. 잘 찾으면 나머지를 맡기고, 금액처럼 틀리면 안 되는 것은 사람이 한 번 더 봅니다. API로 맡기면 문서가 그 회사의 서버로 가니, 회사 자료라면 보내도 되는지도 먼저 확인합니다.

### 정확도를 더 높이려면 여러 번 읽힙니다

이미지를 읽는 모델에게 같은 쪽을 여러 번 읽혀 결과를 비교하면 가장 정확할 것 같습니다. 문제는 비용입니다. 모든 쪽을 프론티어 모델에 여러 번 보내면 그만큼 요금이 늘어나므로, 이렇게 나눠 맡깁니다.

1. **글자가 들어 있는 PDF**는 모델 없이 Docling으로 꺼냅니다.
2. **스캔한 쪽**은 로컬 모델로 두 번 읽힙니다. API 요금은 없고 시간이 듭니다. 한 쪽에 5초가 걸린다면 300쪽을 두 번 읽히는 데 50분입니다.
3. **두 결과의 내용이 다른 쪽만** 원본 이미지와 함께 프론티어 모델에 맡깁니다.

두 번 모두 똑같이 틀린 곳은 이 방법으로 찾지 못합니다. 그래서 두 결과가 같더라도 금액, 날짜, 전화번호는 원본과 대조합니다.

---

## 정리

1. 스캔 문서와 PDF는 **글로 바꾸고, 확인한 다음** AI에게 맡깁니다.
2. 몇 장이면 **이미지를 읽는 모델**에게 바로 맡기고, 여러 쪽이면 **Docling**을 씁니다. 더 정확해야 하면 Docling에 Granite Docling V2 2B나 Nemotron 3.5 Parse를 연동합니다.
3. Docling의 OCR로 바꿀 때 한글 스캔본은 **OCR 언어를 한국어로 정합니다.**
4. 자주 하는 일이면 Langflow의 **Docling Serve** Component로 변환과 저장을 자동으로 하게 만듭니다.

---

Docling 2.75.0을 Mac에서, Docling Serve 1.14.3을 서버에서 시험했습니다. 시험 문서는 지어낸 설명서 한 쪽이고, 실제로 스캔하지 않고 이미지를 조금 기울이고 흐리게 만든 것입니다. 실제 스캔본은 이보다 읽기 어려울 수 있습니다. 3절의 시험은 Langflow 화면이 아니라 모델에 직접 보내서 했습니다. 설치 명령, Docling에서 `easyocr`과 VLM을 쓰는 명령(Docling 2.159.2의 문서와 코드에서 확인), Claude Code 부탁 문장, 6절 (4)의 템플릿과 Docling Component는 직접 실행해 보지 않았습니다. 6절 (1)의 작업은 Langflow 1.14.1에서 API로 만들고 실행했으며 모델은 Qwen4 35B를 썼습니다. 2절의 워드와 엑셀 파일도 지어낸 내용으로 만들어 이 작업으로 바꿨습니다. 폴더를 살펴보는 프로그램은 만들어 보지 않았고, Component의 칸은 Langflow 1.14.1의 코드에서 확인했습니다. 7절의 여러 번 읽혀 비교하는 방법도 아직 시험하지 않은 제안입니다. Granite Docling V2와 Nemotron 3.5 Parse의 점수와 속도는 공개된 자료에서 옮겼고, 한글 처리에 대한 평가, `easyocr`과 VLM의 비교, GPU와 CPU의 속도 차이는 전에 써 본 경험입니다.

## 참고 문헌

- Docling. <https://github.com/docling-project/docling>
- IBM, 「Granite Docling V2 2B」 모델 카드(비교 점수와 속도). <https://huggingface.co/ibm-granite/granite-docling-v2-2b>
- IBM, 「Granite Docling V2: Technical Report」. <https://arxiv.org/abs/2611.37727>
- NVIDIA, 「Nemotron 3.5 Parse」 모델 카드. <https://huggingface.co/nvidia/Nemotron-3.5-Parse>

#### 시리즈 내비게이션

- **들어가는 글:** [코딩을 몰라도 AI에게 업무를 맡기는 법](/blog/langflow-series/00-overview/)
- 1편: [내 업무 패턴은 무엇일까](/blog/langflow-series/01-three-patterns/)
- 2편: [찾아보고 답하는 AI 만들기](/blog/langflow-series/02-search-and-answer/)
- 3편: [지난 대화를 기억하는 AI 만들기](/blog/langflow-series/03-remember-and-answer/)
- 4편: [여러 건을 한꺼번에 처리하기](/blog/langflow-series/04-process-many/)
- 5편: [잘 안 될 때 단계별로 확인하기](/blog/langflow-series/05-debug-flows/)
- **6편 (지금):** 문서 변환 다루기
- 7편: [메일, 메신저, DB, API 연결하기](/blog/langflow-series/07-connect-services/)
- 8편: [에이전트 패턴 여섯 가지](/blog/langflow-series/08-agent-patterns/)