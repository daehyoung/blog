# CLAUDE.md — 작업 프로토콜

> 이 파일은 설명서가 아니라 **행동 규칙**이다. 작업 전 반드시 따른다.
> (배경 철학: [코딩 에이전트와 장기 협업하는 문서화 시스템](content/posts/ai-coding-series/01-doc-system-for-llm-collaboration.md))

## 0. 작업 시작 전

1. **`current_tasks.md`를 먼저 읽어** 직전 작업 상태·다음 할 일·주의사항을 파악한다. 이어서 작업 등록부 `docs/tasks.md` 를 읽는다. 작업 파일은 그 작업을 할 때 열고, `docs/worklog.md`(작업 로그)는 진입할 때 읽지 않는다.
2. 이 파일(`CLAUDE.md`)의 규약을 확인한다.
3. **새 작업 요청을 받으면 기록할 작업 파일부터 정한다**(사용자 2026-12-10 「새로 작업 요청하면 기존 작업연장선상에 있는것이면 해당 task 파일에 기록하고, 이전 작업과 전혀 상관없어 새로 분리해야할 작업이면 새로운 task 파일 만들어서 거기에 작업 내용 기록하도록해」).
   - 기존 작업의 연장이고 작업 파일이 있으면 그 파일에 기록한다.
   - 기존 작업의 연장인데 작업 파일이 아직 없으면(등록부에 정본 위치만 적힌 옛 작업) 그때 작업 파일을 만들고 작업 로그의 그 항목과 정본을 가리켜 둔다. ID 는 등록부의 것을 그대로 쓴다.
   - 이전 작업과 전혀 상관없으면 등록부에 새 ID(`T-NNN`)를 따고 `docs/tasks/T-NNN-<슬러그>.md` 를 만든다. 연장인지 애매하면 연장으로 본다.
   - 작업 파일에는 요청(사용자 말과 날짜), 한 것, 결정(사용자 결정과 내가 정한 것을 갈라서), 미해결, 다음 한 수를 적는다. 상태는 등록부에만 적는다. 글 하나에 대한 결정과 근거는 지금처럼 그 글의 `_map.md` 나 초안 맨 위 주석에 두고, 작업 파일은 그곳을 가리킨다.

## 1. 프로젝트 개요

Astro 정적 블로그. LLM·AI 에이전트·온프레미스·AI 코딩 주제의 한국어 기술 글.
GitHub Pages 배포: **https://daehyoung.github.io/blog/** (프로젝트 페이지, base `/blog`).

## 2. 구조

```
content/drafts/                  # 작성 중 초안. 빌드 제외 + git 추적 안 함(.gitignore)
content/posts/
  2026-06-28-llm-agents.md      # 원본(pillar)
  llm-agents-series/            # 시리즈: LLM 발전과 에이전트 (이론)
  ai-coding-series/             # 시리즈: AI 코딩 실전
  <series>/_map.md             # 시리즈별 원본↔분할 추적 (빌드 제외, git 추적 안 함)
src/
  layouts/Layout.astro          # 디자인·다크모드·이메일 난독화·byline
  pages/index.astro             # 홈 (series별 그룹, series_order 정렬)
  pages/[...slug].astro         # 글 페이지 (byline 자동 출력)
  pages/tags/                   # 태그 목록 + 태그별 필터
  content.config.ts             # 컬렉션 스키마 (frontmatter)
public/                         # 그대로 서빙되는 파일. URL = /blog/<경로>
  <슬러그>/*.svg                #   글에 넣는 도해
  <슬러그>/*.md                 #   글에서 링크하는 첨부 원문
scripts/                        # 도해 생성기 등 (빌드에 안 들어감)
social/                         # 배포 초안(LinkedIn 등). 빌드 안 됨
docs/glossary.md                # 용어집(커밋한다)
                                # 아래 작업 기록 넷과 current_tasks.md 는 git 추적 안 함(.gitignore) -- 공개 저장소라 작업 로그를 올리지 않는다(사용자 2026-12-10)
docs/tasks.md                   # 작업 등록부: 모든 작업의 ID와 상태
docs/tasks/T-NNN-<슬러그>.md    # 작업 파일: 요청, 한 것, 결정, 미해결, 다음 한 수
docs/worklog.md                 # 작업 로그: 2026-12-10 이전 옛 기록. 진입 때 읽지 않는다
work/                           # 블로그 밖 작업(문서 번역 실행 등). git 추적 안 함(.gitignore)
                                #   세션 작업 폴더 안이라 자동 모드에서 파일 쓰기가 분류기를 거치지 않는다
```

## 3. 글 추가 규칙

### 0) 글의 세 가지 상태 — 어디에 두느냐로 정해진다

| 상태 | 위치 | 사이트 | git |
|---|---|---|---|
| **작성 중** | `content/drafts/` | 안 뜸(컬렉션 밖) | **추적 안 함**(.gitignore) |
| **완성·보류** | `content/posts/` + `draft: true` | 안 뜸(게이트) | 커밋함 |
| **예약 발행** | `content/posts/` + 미래 `date` | 그날 cron이 공개 | 커밋함 |

- **새 글은 `content/drafts/`에서 시작한다.** 완성·검토가 끝나면 `content/posts/`로 옮긴다(그때 발행이다).
- `content/drafts/`는 컬렉션 `base` 밖이라 **어떤 실수로도 사이트에 뜨지 않는다.** 게다가 git이 추적하지 않으므로 **공개 리포 소스에도 노출되지 않는다**(이 리포는 public이다).
- `draft: true`는 *완성됐지만 지금은 안 내보내는* 글에 쓴다(예: 근거 논문 대기). 미완성 초안을 posts에 두고 플래그로 막는 방식은 **쓰지 않는다.**
- ⚠️ **`git add -A content/posts` 금지.** 경로를 명시해 add한다. 과거에 이 명령으로 미검토 에세이가 커밋돼 예약 공개 직전까지 간 적이 있다.


1. `content/posts/<series>/NN-slug.md`로 작성. frontmatter 필수:
   ```yaml
   ---
   title: "..."
   date: 2026-06-29
   tags: [..]
   canonical_url: https://daehyoung.github.io/blog/<series>/<slug>/
   license: CC BY-NC 4.0
   series: "시리즈명"        # 홈 그룹 키
   series_order: N
   ---
   ```
   - `source_sections`에 `7.6` 같은 **소수점 값은 따옴표로** 감싼다(YAML이 숫자로 파싱).
2. 작성 후 해당 시리즈 **`_map.md` 상태표를 갱신**한다. `_map.md` 는 작업 기록이라 .gitignore 에 있고 로컬에만 있다 -- 공개 저장소에 올리지 않는다(사용자 2026-12-10).
3. 시리즈 글은 끝에 **내비게이션**(이전/현재/다음 + 원본 링크)을 단다. **다음 편이 실제로 생기면 `(예정)`을 링크로 바꾼다.**
4. **문체 원칙: 문제(고통) → 해결 서사.**
5. **교차링크는 의무가 아니다.** "가능하면 걸어라"는 옛 규약(초기 pillar 분할 시절)이며 **폐기**한다. 링크는 독자가 실제로 얻을 게 있을 때만 건다.
   - 걸기 전 **대상 글 본문을 열어 그 내용을 정말 다루는지 확인**한다. *URL이 살아 있는 것 ≠ 내용이 맞는 것* — 빌드 통과는 이걸 못 잡는다.
   - 긴 글(20k자 이상)은 **절 단위로** 가리킨다. 가리킬 절이 없으면 링크하지 않는다.
   - `draft: true` 글로는 링크 금지(프로덕션 404).
6. 본문에 H1(`# 제목`)을 넣지 않는다 — 제목은 frontmatter→템플릿이 렌더(중복 방지).

## 4. 핵심 규약 (실측·하드 제약)

- **base `/blog`**: 내부 링크는 `/blog/...` 절대경로. 템플릿에선 `import.meta.env.BASE_URL.replace(/\/$/, '')`로 슬래시 정규화.
- **slug**: 파일명에서 경로 세그먼트별로 `^\d{4}-\d{2}-\d{2}-` 접두사 제거.
- **`_` 접두사 파일은 빌드 제외**(`_map.md` 등). 스키마: `glob({ pattern: ['**/*.md', '!**/_*.md'] })`.
- **코드블록**: shiki 듀얼 테마(`defaultColor:false`) + CSS `data-theme`로 라이트/다크 전환.
- ⚠️ **강조가 닫히지 않는 함정 (한국어 글의 상시 위험)**: `**명세(유스케이스)**를` 처럼 **강조 안쪽이 구두점으로 끝나고 바로 조사가 붙으면 볼드가 닫히지 않고 별표가 그대로 노출된다.** CommonMark의 right-flanking 규칙(닫는 구분자 앞이 구두점이면 뒤가 공백·구두점이어야 함) 때문이고, 한국어는 괄호·인용부호 뒤에 조사가 바로 붙어 늘 걸린다. **조사 자체는 문제가 아니다** — `**직교**한다`는 정상이다.
  - **빌드가 못 잡는다.** 문법 오류가 아니라 그냥 리터럴 텍스트다. 실제로 34개 파일 90여 곳이 별표를 노출한 채 배포돼 있었다.
  - 새 글·수정 후 `python3 scripts/check-emphasis.py` 로 검사한다(강조 + 물결표 둘 다 본다).
  - 고치는 순서: ① 감싼 기호를 밖으로(`**"A"**이다` → `"**A**"이다`) ② 뒤 괄호를 밖으로(`**전문가(expert)**로` → `**전문가**(expert)로`) ③ 뜻이 바뀌면 `<strong>`·`<em>` 태그. **띄어쓰기로 우회하지 말 것**(맞춤법이 틀어진다).
  - 모델 출력을 그대로 인용한 자리는 **고치지 않는다** — 기록이다(예: `river-crossing-experiment`).
- ⚠️ **물결표는 반드시 `\~` 로 이스케이프**: GFM은 **물결표 하나로도 취소선**을 만든다. `2~3주 → 1~2일` 이 `2<del>3주 → 1</del>2일` 로 깨진 적이 있다(에필로그). 범위(`2\~3주`)·근사(`\~10×`) 표기에 특히 주의.
- **다이어그램**: ` ```mermaid ` 블록은 `astro-mermaid`가 렌더(다크모드 자동 연동).
  - ⚠️ **빌드는 mermaid 문법 오류를 못 잡는다** — 블록을 그대로 통과시켜 브라우저에서만 깨진다. 새 블록을 넣으면 반드시 `node scripts/check-mermaid.mjs <파일>` 로 검증한다.
  - 이 검사기는 **flowchart 문법 단계까지만** 본다(그다음 sanitize는 DOM이 필요해 건너뛴다). *실패 = 확실히 깨짐*으로 쓰고, 통과했다고 렌더를 보장하진 않는다 — 배포 후 눈으로 한 번 확인.
- **이미지**: 도해(SVG)와 첨부 파일은 **`public/<슬러그>/`** 에 둔다. 참조는 `/blog/<슬러그>/x.svg`.
  - SVG를 `public/`에 두는 이유: 벡터라 Astro 이미지 최적화가 의미 없고, `<img>`로 자체 문서로 로드돼야 SVG 안의 CSS가 동작한다.
  - ⚠️ **`prefers-color-scheme`으로 다크모드를 처리하지 말 것.** 이 사이트의 테마는 OS 설정이 아니라 **`<html data-theme>` 수동 토글**(localStorage, `Layout.astro`)이다. `<img>`로 불린 SVG는 별개 문서라 그 `data-theme`을 볼 수 없고 OS 설정만 안다 → *"OS는 다크인데 사이트는 라이트"* 에서 **도해만 뒤집힌다.** 선 그림은 티가 덜 나지만 **면이 큰 도해는 검은 박스**가 된다(실제로 겪었다).
  - 대신 **중립 팔레트**로 그린다: 면은 전부 **반투명**(`fill-opacity`)이라 배경이 비쳐 보이게 하고, 글자·선은 양쪽 배경에서 대비 3:1 이상인 중간 톤(`#6b7280`·`#8a99ad`)과 강조색(`#3b82f6`·`#dc5a47`)만 쓴다. 예: `scripts/gen-llm-agents-svg.py`.
  - `marker`의 `fill="currentColor"`는 `color`가 없으면 **검정으로 떨어진다** — 색을 명시할 것.
  - **중립 팔레트로 안 되는 그림**(손그림 스케치처럼 진한 잉크 선이 핵심인 것)은 **라이트용과 다크용 두 장**을 만들어 둘 다 넣는다: `<img class="only-light" …>` + `<img class="only-dark" …>`. `Layout.astro`의 CSS가 `data-theme`에 맞는 쪽만 보인다. 손그림은 `python3 scripts/sketch-theme.py <입력.svg> <출력 폴더> <이름>`이 흰 바탕을 지우고 다크용 색을 바꿔 두 장을 만든다(모르는 색이 나오면 멈춘다 — 표에 다크용 색을 넣을 것).
  - 사진·스크린샷 같은 **래스터**를 넣게 되면 그때는 `src/assets/`에 두고 마크다운에서 상대경로로 참조한다(Astro가 최적화·해시 처리). 루트 `assets/`는 쓰지 않는다(빈 스캐폴드였고 제거했다).
  - 곡선처럼 **계산으로 그린 도해는 생성 스크립트를 `scripts/`에 남긴다** — 점 좌표가 수백 개라 손으로 못 고친다. 예: `scripts/gen-distillation-svg.py`.
- **이메일**: `luxsoft.kr@gmail.com`. 템플릿에서 `data-user`/`data-domain`로 난독화 → 생주소를 정적 HTML에 박지 말 것.
- **byline**: 작성일·작성자(조대형, 클로드)는 `[...slug].astro`가 자동 출력. 본문에 따로 적지 않는다.
- **예약 발행**: 모든 콘텐츠 쿼리는 `getPublishedPosts()`(`src/lib/posts.ts`)를 쓴다 — KST 기준 `date ≤ 오늘`만 공개. 새 글 `date`를 미래로 적고 푸시하면 일일 cron이 그날 자동 공개. **새 페이지 쿼리도 `getCollection` 직접 말고 이 헬퍼를 쓸 것.**

## 5. 작업 완료 시 (동기화)

1. **`npm run build`로 빌드 통과를 반드시 확인**(스키마/링크 오류 자주 발생).
2. 관련 문서 갱신: 해당 `_map.md`, 시리즈 내비, (필요 시) 이 `CLAUDE.md`.
3. 커밋에 문서 변경 포함. 커밋 메시지 끝에:
   `Co-Authored-By: Claude <모델명> (1M context) <noreply@anthropic.com>`
   - `<모델명>`은 **자리표시자다.** 작업한 세션의 실제 모델명으로 반드시 치환한다 (예: `Opus 5`).
   - 치환하지 않은 채로 커밋하지 않는다.
4. **작업 파일과 작업 등록부를 갱신하고, `current_tasks.md` 를 색인으로 맞춘다.** `current_tasks.md` 에는 현재 세션과 바로 이전 세션에 다룬 작업만 한 줄씩(ID, 작업 파일)과 다음 한 수, 주의를 둔다 -- 그보다 오래된 줄은 지운다. 작업의 내용은 작업 파일에, 상태는 등록부에 있다(사용자 2026-12-10).

## 6. 배포

- `main`에 push → GitHub Actions가 자동 빌드·배포.
- **push는 SSH**(`git@github.com:daehyoung/blog.git`). 샌드박스 환경에선 네트워크 때문에 `dangerouslyDisableSandbox`로 실행.
- Pages Source는 **GitHub Actions**여야 함(Settings → Pages).
- ⚠️ **저장소에 60일 넘게 커밋이 없으면 GitHub가 배포 워크플로를 끈다**(`disabled_inactivity`). 그러면 push 해도 배포가 돌지 않고 예약 발행 cron 도 멈춘다 -- 2026-12-07 에 겪었다(8/2 뒤로 커밋이 없어 10/1 이 마지막 cron 이었고, 새 글을 push 했는데 404). push 뒤에 `gh api 'repos/daehyoung/blog/actions/workflows' --jq '.workflows[]|[.name,.state]|@tsv'` 로 상태를 보고, 꺼져 있으면 `gh workflow enable deploy.yml -R daehyoung/blog` 다음 `gh workflow run deploy.yml -R daehyoung/blog`. 배포가 끝나면 글 주소가 200 인지 `curl` 로 확인한다.

## 7. 세션 종료 시

`current_tasks.md`에 완료/진행 중/다음 할 일/주의사항을 기록한다. 남기는 범위와 옮기는 곳은 5절 4항과 같다. 드리프트가 느껴지면 망설이지 말고 새 세션으로 전환(비용은 `current_tasks.md`가 흡수).
