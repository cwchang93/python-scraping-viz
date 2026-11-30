"""Render Lesson 12–21 slide specs as a standalone HTML teaching deck."""

from __future__ import annotations

import argparse
import runpy
from html import escape
from pathlib import Path

from slides_kit import ROOT, Slide


def render_slide(slide: Slide) -> str:
    fields = {key: escape(value) for key, value in slide.texts.items()}
    if slide.src == "p1":
        return f'<h2>{fields["i4"]}</h2><p class="lead">{fields["i5"]}</p><p>{fields["i10"]}</p>'
    if slide.src == "p6":
        cards = "".join(
            f'<li><h3>{fields[title]}</h3><p>{fields[body]}</p></li>'
            for title, body in (("i10", "i11"), ("i15", "i16"), ("i20", "i21"))
        )
        return f'<h2>{fields["i3"]}</h2><ul class="cards">{cards}</ul>'
    if slide.src == "p21":
        return f'<h2>{fields["i3"]}</h2><pre><code>{fields["i9"]}</code></pre><p>{fields["i12"]}</p>'
    if slide.src == "p3":
        return f'<h2>{fields["i3"]}</h2><p class="lead">{fields["i9"]}</p><p>{fields["i10"]}</p>'
    if slide.src == "p24":
        return f'<h2>下課前檢查</h2><p class="lead">{fields["i9"]}</p><p>{fields["i10"]}</p>'
    raise ValueError(f"Unknown layout for the remaining lessons: {slide.src}")


HTML = """<!DOCTYPE html>
<html lang="zh-Hant">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Python 爬蟲與資料視覺化｜後半段簡報</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0; background: #eef3f6; color: #152f3d;
       font-family: system-ui, -apple-system, "Microsoft JhengHei", sans-serif; }
nav { position: sticky; top: 0; display: flex; align-items: center; gap: .65rem;
      flex-wrap: wrap; padding: .75rem 1.2rem; background: #153345; color: white; }
button, select { font: inherit; padding: .4rem .7rem; border-radius: .25rem;
                 border: 1px solid #b0c3cd; color: #152f3d; background: white; }
button:disabled { opacity: .55; }
main { max-width: 1120px; margin: 0 auto; padding: 1.2rem; }
section { background: white; padding: clamp(1.4rem, 5vw, 4.7rem); min-height: 70vh;
          border-top: .5rem solid #16837e; border-radius: .5rem; margin-bottom: 1.1rem; }
h2 { font-size: clamp(1.7rem, 4.8vw, 3.7rem); margin: .2em 0 .6em; }
h3 { font-size: clamp(1.2rem, 2.8vw, 2rem); margin-top: 0; }
p { font-size: clamp(1rem, 2.2vw, 1.6rem); white-space: pre-line; line-height: 1.55; }
.label { font-size: .95rem; margin: 0 0 1.2rem; color: #11635e; }
.lead { font-size: clamp(1.35rem, 3.4vw, 2.7rem); }
.cards { padding: 0; list-style: none; display: grid; gap: .9rem;
         grid-template-columns: repeat(auto-fit, minmax(min(100%, 13rem), 1fr)); }
.cards li { background: #e9f5f3; border-radius: .4rem; padding: 1.1rem; }
pre { background: #153345; color: white; padding: 1rem; border-radius: .4rem;
      overflow-x: auto; line-height: 1.65; font-size: clamp(.85rem, 1.9vw, 1.45rem); }
@media print {
    nav { display: none; }
    main { max-width: none; }
    section { display: block !important; break-after: page; border-color: #48636b; }
}
</style>
<nav aria-label="簡報控制">
  <label for="lesson">單元</label>
  <select id="lesson">__OPTIONS__</select>
  <button id="prev" type="button">上一頁</button>
  <button id="next" type="button">下一頁</button>
  <span id="position" aria-live="polite"></span>
</nav>
<main>__SLIDES__</main>
<script>
const pages = [...document.querySelectorAll('main section')];
const selector = document.querySelector('#lesson');
const prev = document.querySelector('#prev');
const next = document.querySelector('#next');
const position = document.querySelector('#position');
let current = -1;

function show(index) {
    const target = Math.max(0, Math.min(index, pages.length - 1));
    if (target === current) return;
    if (current >= 0) pages[current].hidden = true;
    else pages.forEach(page => { page.hidden = true; });
    current = target;
    const page = pages[current];
    page.hidden = false;
    selector.value = page.dataset.lesson;
    position.textContent = page.dataset.position;
    prev.disabled = current === 0;
    next.disabled = current === pages.length - 1;
    location.hash = page.id;
    window.scrollTo(0, 0);
}

function showFromHash() {
    show(pages.findIndex(page => page.id === location.hash.slice(1)));
}

selector.addEventListener('change', () => show(
    pages.findIndex(page => page.dataset.lesson === selector.value)
));
prev.addEventListener('click', () => show(current - 1));
next.addEventListener('click', () => show(current + 1));
document.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey ||
        event.target.closest('select, button, input, textarea')) return;
    if (event.key === 'ArrowRight' || event.key === 'ArrowLeft') {
        show(current + (event.key === 'ArrowRight' ? 1 : -1));
        event.preventDefault();
    }
});
window.addEventListener('hashchange', showFromHash);
showFromHash();
</script>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "output" / "lesson12-21-slides.html")
    args = parser.parse_args()
    options = []
    sections = []
    for number in range(12, 22):
        lesson = f"{number:02}"
        spec = runpy.run_path(str(ROOT / "slides" / f"lesson{lesson}.py"))
        slides = spec["SLIDES"]
        title = escape(slides[0].texts["i4"])
        options.append(f'<option value="{lesson}">Lesson {lesson}｜{title}</option>')
        for index, slide in enumerate(slides, 1):
            position = f"{index} / {len(slides)}"
            sections.append(
                f'<section id="lesson{lesson}-{index}" data-lesson="{lesson}" data-position="{position}">'
                f'<p class="label">Lesson {lesson} · {position}</p>{render_slide(slide)}</section>'
            )
    page = HTML.replace("__OPTIONS__", "\n".join(options)).replace("__SLIDES__", "\n".join(sections))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page, encoding="utf-8")
    print(args.out.resolve())


if __name__ == "__main__":
    main()
