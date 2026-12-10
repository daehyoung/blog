# CLAUDE.md — 작업 프로토콜

> 이 파일은 설명서가 아니라 **행동 규칙**이다. 작업 전 반드시 따른다.
> (배경 철학: [코딩 에이전트와 장기 협업하는 문서화 시스템](content/posts/ai-coding-series/01-doc-system-for-llm-collaboration.md))
> 일을 할 때만 필요한 규칙은 `.claude/rules/` 에 있다(3절).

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

## 3. 규칙 파일 -- 그 일을 할 때 자동으로 읽힌다

일을 할 때만 필요한 규칙은 `.claude/rules/` 에 있다. 각 파일 맨 위 `paths` 에 맞는 파일을 Read, Edit, Write 로 다루면(파일 하나를 읽는 cat, head 포함) 그때 읽힌다(사용자 2026-12-10). **그래서 글, 그림, 사이트 코드 파일은 python 이나 sed 로 쓰지 말고 이 도구들로 다룬다** -- 그래야 규칙이 들어온다.

| 파일 | 읽히는 때 | 담은 것 |
|---|---|---|
| `.claude/rules/writing.md` | `content/**/*.md`, `src/pages/**/*.md`(river-crossing-experiment 글) | 글의 세 가지 상태, 새 글 frontmatter, `_map.md`, 내비, 문체, 교차링크, H1 금지, 내부 링크, 강조와 물결표 함정, mermaid 검사, byline |
| `.claude/rules/figures.md` | `public/**`, `scripts/**`, `content/drafts/**/*.svg` | 도해 위치, 중립 팔레트, 테마별 그림, marker 색, 래스터 |
| `.claude/rules/site.md` | `src/**`, `astro.config.mjs` | base `/blog`, slug, `_` 파일 제외, 코드블록 테마, 이메일 난독화, 예약 발행 헬퍼 |

## 4. 항상 지킬 것 -- 빌드가 못 잡는다

- `git add -A content/posts` 금지. 경로를 적어 add 한다(미검토 글이 커밋돼 예약 공개 직전까지 간 적이 있다).
- 글을 고친 뒤 `python3 scripts/check-emphasis.py`(강조와 물결표). mermaid 를 넣었으면 `node scripts/check-mermaid.mjs <파일>`.
- 이메일 생주소를 글이나 정적 HTML 에 적지 않는다(난독화).
- 작업 기록(`current_tasks.md`, `docs/tasks.md`, `docs/tasks/`, `docs/worklog.md`, `_map.md`)과 `REPORT.md` 는 .gitignore 에 있다 -- 공개 저장소라 올리지 않는다.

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
