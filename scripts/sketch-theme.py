#!/usr/bin/env python3
"""손그림 SVG 한 장에서 라이트용과 다크용 두 장을 만든다.

왜 두 장인가: 이 사이트의 테마는 OS 설정이 아니라 <html data-theme> 수동 토글이고,
<img>로 불린 SVG는 그 값을 볼 수 없다(CLAUDE.md 4절 이미지). 그래서 그림을 두 장 만들고
글에서 둘 다 넣은 뒤, 사이트 CSS(.only-light / .only-dark, Layout.astro)가 테마에 맞는 쪽만 보인다.

하는 일:
  - 흰 바탕 사각형을 지운다(페이지 바탕이 비쳐 보이게).
  - 다크용은 아래 COLOR_MAP 대로 색을 바꾼다. 라이트용은 색을 그대로 둔다.
  - 표에 없는 색이 나오면 알리고 멈춘다(모르는 색을 그대로 두면 다크에서 안 보일 수 있다).

사용:
    python3 scripts/sketch-theme.py <입력.svg> <출력 폴더> <이름>
    # -> <출력 폴더>/<이름>-light.svg, <이름>-dark.svg

글에 넣는 법(마크다운 안의 HTML):
    <img class="only-light" src="/blog/<슬러그>/<이름>-light.svg" alt="...">
    <img class="only-dark" src="/blog/<슬러그>/<이름>-dark.svg" alt="...">
"""
import re
import sys
from pathlib import Path

# 손그림 생성기(pi-work/sketch)의 팔레트 -> 다크 바탕(#0f1217)에서 읽히는 색.
# 대비는 다크 바탕 기준 잉크 약 14:1, 회색 약 6.7:1, 주황 약 6.6:1.
COLOR_MAP = {
    "#2B2622": "#E6E0D8",  # 잉크(선, 제목 글자)
    "#7A716A": "#A39A92",  # 회색(작은 글씨, 보조선)
    "#B4522F": "#E58A5F",  # 주황(강조)
    "#EF9F27": "#EF9F27",  # 앰버(빗금 칸). 다크 바탕에서도 대비가 충분해 그대로 둔다
    "#B4B2A9": "#B4B2A9",  # 스톤(빗금 칸). 다크 바탕에서도 잘 보여 그대로 둔다
    "#FFFFFF": "#0F1217",  # 빗금 칸 위 글자의 흰 바탕 -> 다크 페이지 바탕색(페이지 흰 바탕은 위에서 먼저 지운다)
    "#F4F1EE": "#161A21",  # 칩, 칸 바탕(CARD) -> 사이트 다크 카드색(Layout.astro --card)
}
BACKGROUND = re.compile(r'<rect width="\d+" height="\d+" fill="#FFFFFF"\s*/>', re.I)
COLOR = re.compile(r'#[0-9A-Fa-f]{6}\b')


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    src, outdir, name = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    svg = src.read_text(encoding="utf-8")

    svg, n = BACKGROUND.subn("", svg, count=1)
    if n != 1:
        sys.exit("흰 바탕 사각형을 찾지 못했다 -- 생성기 출력 형식이 바뀌었는지 볼 것")

    unknown = {c.upper() for c in COLOR.findall(svg)} - set(COLOR_MAP)
    if unknown:
        sys.exit(f"COLOR_MAP에 없는 색: {sorted(unknown)} -- 다크용 색을 정해 표에 넣을 것")

    dark = COLOR.sub(lambda m: COLOR_MAP[m.group(0).upper()], svg)

    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"{name}-light.svg").write_text(svg, encoding="utf-8")
    (outdir / f"{name}-dark.svg").write_text(dark, encoding="utf-8")
    print(f"{outdir}/{name}-light.svg, {name}-dark.svg")


if __name__ == "__main__":
    main()
