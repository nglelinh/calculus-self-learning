# AGENTS.md

## Project

Jekyll 4.3 bilingual course **Giải tích 1 và 2 / Calculus I & II** (Vietnamese/English), built from `course-self-learning-template`.
Textbook-style layout ported from the Discrete Mathematics course: chapter/lesson headers, automatic section
numbering, definition/theorem/lemma/proof blocks, collapsible chapter menu ordered by `order`, "Minh hoạ"
interactives in iframes, vertical Manim reels. Deployed to GitHub Pages by GitHub Actions.

The course plan, if any, is in `PLAN.md`. Read it before writing lessons.

## Commands

```bash
bundle install
tools/fix_math.sh contents/*/chapterCC/_posts/*.md   # normalise math (run before every build)
bundle exec jekyll build -d /tmp/<repo>-site     # build check
bundle exec jekyll serve --port 4002             # preview; never use ports 4000/4001
```

After changing `_config.yml`, restart Jekyll.

## Layout

```
_config.yml                    title, baseurl, repository, UI strings t.vi / t.en
_data/course_parts.yml         optional: group chapters into parts in the sidebar
_includes/head.html            CSS, MathJax (config in public/js/mathjax-config.js)
_includes/sidebar.html         chapter menu; sidebar-chapter.html renders one chapter + its lessons
_includes/reel.html            {% include reel.html src="x.mp4" caption="..." %}
_includes/interactive-frame.html  {% include interactive-frame.html path="interactives/chapterCC/x.html" title="..." %}
_layouts/page.html             chapter landing page: header, summary, body, generated lesson list
_layouts/post.html             lesson: "Chương N" header, N.L title, section numbering, prev/next, back link
contents/{vi,en}/chapterCC/    index.html + _posts/YYYY-MM-DD-CC_LL_Name.md
interactives/chapterCC/        self-contained HTML interactives (Minh hoạ)
public/videos/reels/           compressed reel mp4 files (committed)
manim/reels/                   reel sources, common.py, fx_glow.py, vo/ voice-over pipeline (excluded from the site)
```

## Lessons

Front matter:

```yaml
---
layout: post
title: "Tên bài"
chapter: 'CC'          # two digits
order: LL              # order inside the chapter: menu, chapter TOC, prev/next
lang: vi               # or en
categories:
- chapterCC
lesson_type: required  # or optional
excerpt: "One sentence for the chapter TOC."
---
```

- The vi and en versions of a lesson share `chapter` and `order`; the language switch matches on them.
- Chapter pages: `contents/{lang}/chapterCC/index.html` with `layout: page`, `lang`, `title`, `chapter: "CC"`, optional `summary`.
- Structure of a lesson: objectives, short motivation, key ideas, definitions/theorems/proofs, worked examples with
  checked numbers, Minh hoạ, short video (if any), exercises with answers in `<details markdown="1">`, summary.
  `tools/fix_math.sh` also runs `fix_lists.py`, which adds `markdown="1"` to `<details>` (otherwise the
  answers are raw HTML and their lists collapse) and `{: start="N"}` after numbered lists that start
  above 1 (kramdown ignores the typed first number).
- See `contents/vi/chapter00/_posts/` for a lesson that uses every block.

## Conventions

- **Language**: natural, direct Vietnamese with correct mathematical terms. No flowery or promotional wording.
- **Math**: `$...$` inline, `$$...$$` display on its own lines with a blank line before and after
  (MathJax 3, `processEscapes`, write `\$` for a dollar sign). Inside HTML blocks use `$...$`.
  kramdown eats `\{`, `\}`, `\\` inside `$...$`, turns `'` (prime) into a curly quote there, and a `$$` block
  without blank lines renders inline:
  run `tools/fix_math.sh` on the lesson files you changed before every build (it fixes both;
  `fix_display_math.py` adds the blank lines, `fix_inline_math.py` rewrites `\{`→`\lbrace`, `\\`→`\\\\`, `'`→`\'`, `|`→`\vert` (a bare `|` turns the line into a table); both are idempotent).
  `_plugins/inline_math_escape.rb` then protects every `$...$` from kramdown at build time (`_` `*` `[` `]` `|` `'` and
  backslashes), so `\lim_{c}` after `\Big]_c` no longer turns into emphasis. It first undoes the old `fix_inline_math.py`
  escapes (`\\\\`→`\\`, `\'`→`'`), so both styles render the same. Check with `python3 tools/check_inline_math.py SITE_DIR`.
  In markdown tables avoid a bare `|`; use `\lvert`, `\rvert`, `\mid`.
- **Blocks**: `<div class="textbook-definition|textbook-theorem|textbook-lemma|textbook-proof" markdown="1">`,
  first line a bold label (`**Định nghĩa 2 (Tên).**`). Corollary/proposition use `textbook-theorem`.
  Proofs end with ∎ automatically; add `textbook-proof-marked` if the text already has one.
  Unproved statements (conjecture, open problem, e.g. `**Giả thuyết Riemann.**`, `**Bài toán mở.**`) use
  `textbook-statement` (same frame, purple). No bold label → auto label "Phát biểu"/"Statement";
  or set one with `data-title="Giả thuyết"`. Also use it for principles, rules and key takeaways
  (`**Nguyên lý ...**`, `**Quy tắc ...**`, `**Ghi nhớ:**`). Proved results go in `textbook-theorem`.
  Box every statement a student should remember or cite; keep narrative as prose around the box.
  Also: `textbook-objectives`, `textbook-example`, `textbook-equation` (+ `<span class="textbook-equation-number">`),
  `content-box insight-box|warning-box|summary-box|note-box textbook-block`.
- **Numbering**: `##` → 1., `###` → 1.1, `####` → 1.1.1, without the lesson prefix. Do not type numbers in headings.
- **Interactives** are called "Minh hoạ" (not "Explainer"). Self-contained HTML under `interactives/chapterCC/`;
  no `polyfill.io` or other unneeded third-party loaders.
- **Reels** (`manim/reels/README.md`): about 3 minutes, simulation/animation first, formulas only briefly at the end;
  glow-pen style from `fx_glow.py`; `Text` only (no MathTex: the render Mac has no LaTeX/dvisvgm);
  ship silent first, narration in `vo_scripts_<name>.py` (6–10 segments with timestamps);
  render only on the course author's Mac; the bloom filter must start with `format=gbrp,`.
- **Voice-over**: ElevenLabs while credits last, then Gemini TTS. The Gemini key lives in
  `~/.config/gemini/tts.env` on the render machine: never print it, never commit it.

## Safety

- Never commit student data (grades, attendance, student codes, class lists). Keep it in `2026/`-style year
  folders or `private/` (gitignored, excluded from Jekyll).
- Never commit `media/` or `manim/**/media/` (raw recordings and render output).
- Commit only the files of the change you made. `git pull --rebase --autostash` before push. Never force-push.
- Student project repos are read-only (pull only).

## Plugins

| Plugin | Purpose |
|---|---|
| `multilang.rb` | `{% t key %}` UI string for the page language; `{% language_switch %}`; `{% lang en %}` |
| `multilang_post_url.rb` | `{% multilang_post_url contents/chapterXX/post-name %}` |
| `redirect_generator.rb` | redirects legacy `/contents/chapterXX/...` URLs to `/contents/en/...` |

Custom plugins need the Actions-based deploy (`.github/workflows/jekyll.yml`), not the built-in Pages build.

## Course conventions

See `PLAN.md` and `.cursor/rules/lecture-notes-rule.mdc` (course-specific rule for this course).

## University Exams / Đề thi các trường

Xem `.cursor/rules/university-exams-rule.mdc`. Khi tìm thấy đề thi đại học phù hợp với môn học, thu thập ảnh đề gốc và đăng vào mục **Đề thi** (`Exam Problems`) của khóa học: ảnh đề gốc dạng lưới 2×2, bảng đáp án nhanh kèm bài học tham chiếu, lời giải ngắn gom theo chủ đề có link bài học, song ngữ Việt – Anh.
Nếu đề mới gặp khi duyệt Facebook, gửi giảng viên duyệt trước. Rà soát độ phủ bài học và đề xuất mục cần bổ sung; kiểm tra tính toán, LaTeX và link trước khi đăng.
