---
paths:
  - "src/**"
  - "astro.config.mjs"
---

# 사이트 코드 규칙

> CLAUDE.md 에서 옮겼다(2026-12-10, 사용자 「CLAUDE.md 의 내용을 간략하게 하고 필요할때 참고하도록」). 위 paths 의 파일을 Read, Edit, Write 로 다룰 때 자동으로 읽힌다.

- **base `/blog`**: 내부 링크는 `/blog/...` 절대경로. 템플릿에선 `import.meta.env.BASE_URL.replace(/\/$/, '')`로 슬래시 정규화.
- **slug**: 파일명에서 경로 세그먼트별로 `^\d{4}-\d{2}-\d{2}-` 접두사 제거.
- **`_` 접두사 파일은 빌드 제외**(`_map.md` 등). 스키마: `glob({ pattern: ['**/*.md', '!**/_*.md'] })`.
- **코드블록**: shiki 듀얼 테마(`defaultColor:false`) + CSS `data-theme`로 라이트/다크 전환.
- **이메일**: `luxsoft.kr@gmail.com`. 템플릿에서 `data-user`/`data-domain`로 난독화 → 생주소를 정적 HTML에 박지 말 것.
- **예약 발행**: 모든 콘텐츠 쿼리는 `getPublishedPosts()`(`src/lib/posts.ts`)를 쓴다 — KST 기준 `date ≤ 오늘`만 공개. 새 글 `date`를 미래로 적고 푸시하면 일일 cron이 그날 자동 공개. **새 페이지 쿼리도 `getCollection` 직접 말고 이 헬퍼를 쓸 것.**
