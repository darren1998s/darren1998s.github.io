---
name: publish-portfolio-post
description: >-
  Use this skill when the user wants to add, convert, or publish a new analysis,
  Reddit post analysis, Jupyter notebook, or project write-up onto this GitHub Pages
  portfolio site (darren1998s.github.io), or update navigation and images for a post.
---

# Publish a New Portfolio Post

Follow this workflow whenever adding a new data analysis or project (such as a Reddit post analysis or notebook export) to this Jekyll GitHub Pages repository.

## Repository Location

The Git repo root is `darren1998s.github.io` (contains `_config.yml`, `_data/navigation.yml`, and `.git`).

## Steps

1. **Choose or create the target section**:
   - Place **finance / market analysis** posts in `DS_finance/<slug>.md` (so they appear under the **Data Science · Finance** section).
   - Place **scientific / bio / general data science** posts in `DS_files/<slug>.md`.
   - Use underscores or hyphens without spaces for clean URLs (e.g. `DS_finance/my_analysis.md`) and **never reuse an existing filename** like `reddit_analysis.md`.
   - Keep each page **short and focused (~2–3 min read, 1–3 charts)**: if an analysis has multiple major modules, split it into Part 1 / Part 2.

2. **Prepare the Markdown & Frontmatter**:
   - Add YAML frontmatter at the top of the file:
     ```yaml
     ---
     title: "Concise Portfolio Title"
     sort: 6
     collapse_code: true
     ---
     ```
   - Setting `collapse_code: true` collapses all fenced code blocks by default behind a **"Show code"** toggle (plus a top **"Show all code"** button) so readers see insights, numbers, and charts first, and can click to inspect the code behind the numbers.
   - For selective collapsing on specific snippets only, wrap a block in `<details><summary>Show calculation</summary>...</details>` instead of `collapse_code: true`.
   - Use double dollar signs `$$...$$` for **both** inline and display LaTeX math (Kramdown does not parse single `$...$` math), and ```` ```mermaid ```` for flowcharts.
   - Avoid em-dashes (`—`) and prose dashes (reserve dashes for numeric ranges like `11% - 12%`), and prefer concise paragraphs over bulleted lists where natural.

3. **Save and link images locally**:
   - Save plots/screenshots under `assets/images/<project_slug>/` (avoid spaces in filenames).
   - Reference them in Markdown using root-relative paths:
     `![Chart description](/assets/images/<project_slug>/figure.png)`
   - Never link images via `raw.githubusercontent.com` or `github.com/.../blob/...`.
   - If the analysis uses a dataset (`.csv`), optionally store it in `assets/data/<project_slug>/` or the repo root if meant to be downloadable.

4. **Register the page in navigation & homepage**:
   - Add the new page entry (with `title`, `url`, and `summary`) to `_data/navigation.yml` under the appropriate section. Note: `.md` files resolve to `.html` URLs (e.g., `DS_files/reddit_analysis.md` → `/DS_files/reddit_analysis.html`).
   - If it is a flagship project, optionally add or update a card in `index.md` under **Featured Projects & Guides**.

5. **Verify before finishing**:
   - Confirm every image path in the new `.md` file exists on disk under `assets/images/`.
   - Confirm the `url` added to `_data/navigation.yml` matches the `.md` filename (`.md` → `.html`).
   - Confirm YAML frontmatter is valid and Liquid tags are balanced.
