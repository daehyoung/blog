---
paths:
  - "public/**"
  - "scripts/**"
  - "content/drafts/**/*.svg"
---

# 그림 규칙

> CLAUDE.md 에서 옮겼다(2026-12-10, 사용자 「CLAUDE.md 의 내용을 간략하게 하고 필요할때 참고하도록」). 위 paths 의 파일을 Read, Edit, Write 로 다룰 때 자동으로 읽힌다.

- **이미지**: 도해(SVG)와 첨부 파일은 **`public/<슬러그>/`** 에 둔다. 참조는 `/blog/<슬러그>/x.svg`.
  - SVG를 `public/`에 두는 이유: 벡터라 Astro 이미지 최적화가 의미 없고, `<img>`로 자체 문서로 로드돼야 SVG 안의 CSS가 동작한다.
  - ⚠️ **`prefers-color-scheme`으로 다크모드를 처리하지 말 것.** 이 사이트의 테마는 OS 설정이 아니라 **`<html data-theme>` 수동 토글**(localStorage, `Layout.astro`)이다. `<img>`로 불린 SVG는 별개 문서라 그 `data-theme`을 볼 수 없고 OS 설정만 안다 → *"OS는 다크인데 사이트는 라이트"* 에서 **도해만 뒤집힌다.** 선 그림은 티가 덜 나지만 **면이 큰 도해는 검은 박스**가 된다(실제로 겪었다).
  - 대신 **중립 팔레트**로 그린다: 면은 전부 **반투명**(`fill-opacity`)이라 배경이 비쳐 보이게 하고, 글자·선은 양쪽 배경에서 대비 3:1 이상인 중간 톤(`#6b7280`·`#8a99ad`)과 강조색(`#3b82f6`·`#dc5a47`)만 쓴다. 예: `scripts/gen-llm-agents-svg.py`.
  - `marker`의 `fill="currentColor"`는 `color`가 없으면 **검정으로 떨어진다** — 색을 명시할 것.
  - **중립 팔레트로 안 되는 그림**(손그림 스케치처럼 진한 잉크 선이 핵심인 것)은 **라이트용과 다크용 두 장**을 만들어 둘 다 넣는다: `<img class="only-light" …>` + `<img class="only-dark" …>`. `Layout.astro`의 CSS가 `data-theme`에 맞는 쪽만 보인다. 손그림은 `python3 scripts/sketch-theme.py <입력.svg> <출력 폴더> <이름>`이 흰 바탕을 지우고 다크용 색을 바꿔 두 장을 만든다(모르는 색이 나오면 멈춘다 — 표에 다크용 색을 넣을 것).
  - 사진·스크린샷 같은 **래스터**를 넣게 되면 그때는 `src/assets/`에 두고 마크다운에서 상대경로로 참조한다(Astro가 최적화·해시 처리). 루트 `assets/`는 쓰지 않는다(빈 스캐폴드였고 제거했다).
  - 곡선처럼 **계산으로 그린 도해는 생성 스크립트를 `scripts/`에 남긴다** — 점 좌표가 수백 개라 손으로 못 고친다. 예: `scripts/gen-distillation-svg.py`.
