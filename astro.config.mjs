// @ts-check
import { defineConfig } from 'astro/config';
import mermaid from 'astro-mermaid';

// https://astro.build/config
export default defineConfig({
  // GitHub Pages 프로젝트 페이지: https://daehyoung.github.io/blog/
  site: 'https://daehyoung.github.io',
  base: '/blog',
  // 옛 주소 -> 새 주소. 「로컬 모델 테스트」 두 편(2026-12-07 발행)을 같은 날 시리즈 둘로 나눴다
  redirects: {
    '/local-models/01-csat-math': '/blog/local-llm-csat/00-overview/',
    '/local-models/02-coding-and-agent': '/blog/local-llm-agent/00-overview/',
    // 단독 글로 2026-12-31 에 냈다가 같은 날 시리즈 「로컬 LLM을 더 빠르게」로 옮겼고, 이어서 두 편의 순서를 바꿨다
    '/draft-token-speedup': '/blog/local-llm-speed/02-draft-token-speedup/',
    '/local-llm-speed/01-draft-token-speedup': '/blog/local-llm-speed/02-draft-token-speedup/',
    '/local-llm-speed/02-inference-engines-best-combo': '/blog/local-llm-speed/01-inference-engines-best-combo/',
  },
  // ```mermaid 코드블록을 다이어그램으로 렌더 (다크모드 data-theme 자동 연동)
  integrations: [mermaid({ theme: 'default', autoTheme: true })],
  // 코드블록: 라이트/다크 듀얼 테마 (CSS의 data-theme로 전환)
  markdown: {
    shikiConfig: {
      themes: { light: 'github-light', dark: 'github-dark' },
      defaultColor: false,
      wrap: true,
    },
  },
});
