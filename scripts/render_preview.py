#!/usr/bin/env python3
"""Render a ReadMe-flavoured Markdown draft to a standalone HTML preview page.

Usage:
  python3 scripts/render_preview.py <draft.md> <out.html> --issue <n> [--base <live.md>]

--base  The live article (fetch_kb.py output or its .md). When given, text the
        draft adds or changes is highlighted, so a reviewer sees the change in context.

Components handled: frontmatter title, At a glance, Callout (by theme), Tabs/Tab,
Accordion, Image (placeholder with alt text and caption), Anchor (KB-relative links
made absolute). Markdown is rendered in the browser with marked.js from a CDN.
Adapted from the preview renderer written for Parts 2 and 3 of the assignment.
"""
import argparse
import difflib
import html
import json
import re

KB = "https://support.appsflyer.com"
REPO = "https://github.com/Sharayaa/docs-factory-prototype"


def body_of(text: str) -> tuple[str, str]:
    """Return (title, body) with frontmatter, H1 and export-only parts removed."""
    title = ""
    m = re.match(r"\A(?:SOURCE:.*\n)?(?:UPDATED AT:.*\n)?(?:-+\n)?---\n(.*?)\n---\n", text, flags=re.S)
    if m:
        t = re.search(r"^title:\s*(.+)$", m.group(1), flags=re.M)
        title = t.group(1).strip() if t else ""
        text = text[m.end():]
    h1 = re.search(r"^# (?!Sibling pages)(.+)$", text, flags=re.M)
    if h1:
        title = title or h1.group(1).strip()
        text = text[:h1.start()] + text[h1.end():]
    text = re.split(r"^# Sibling pages", text, flags=re.M)[0]
    return title, text


def strip_tags(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"^[a-zA-Z/]*>|<[a-zA-Z/]*$", " ", s)  # partial tags at the edges
    s = re.sub(r"[*_`|\\]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def changed_snippets(base: str, draft: str) -> list[str]:
    """Plain-text fragments that the draft adds or changes compared with the base."""
    snippets = []
    b_lines, d_lines = base.splitlines(), draft.splitlines()
    sm = difflib.SequenceMatcher(None, b_lines, d_lines, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        old, new = "\n".join(b_lines[i1:i2]), "\n".join(d_lines[j1:j2])
        inner = difflib.SequenceMatcher(None, old, new, autojunk=False)
        for op2, _, _, k1, k2 in inner.get_opcodes():
            if op2 in ("insert", "replace"):
                frag = new[k1:k2]
                # Widen to whole list items or sentences so the highlight is readable.
                start = max(new.rfind("<li>", 0, k1 + 4), new.rfind("\n", 0, k1) + 1, 0)
                end_li = new.find("</li>", k2)
                end = end_li if end_li != -1 else k2
                text = strip_tags(new[start:end] if len(frag) < 200 else frag)
                if len(text) >= 12:
                    snippets.append(text[:80])
    return list(dict.fromkeys(snippets))


def to_html_source(text: str) -> str:
    text = re.sub(r"\{/\*.*?\*/\}", "", text, flags=re.S)
    text = re.sub(r'<Callout[^>]*theme="([^"]*)"[^>]*>\n?', r'<div class="callout \1">\n\n', text)
    text = re.sub(r"<Callout[^>]*>\n?", '<div class="callout">\n\n', text)
    text = text.replace("</Callout>", "\n</div>")
    text = re.sub(r'<Accordion title="([^"]*)"[^>]*>\n?', r'<details class="acc"><summary>\1</summary>\n\n', text)
    text = text.replace("</Accordion>", "\n</details>")
    text = text.replace("<Tabs>", '<div class="tabs">').replace("</Tabs>", "</div>")
    text = re.sub(r'<Tab title="([^"]*)">', r'<div class="tab" data-title="\1">', text)
    text = text.replace("</Tab>", "</div>")

    def anchor(m):
        attrs, label = m.group(1), m.group(2)
        href = re.search(r'href="([^"]*)"', attrs)
        url = href.group(1) if href else "#"
        if url.startswith("/"):
            url = KB + url
        return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'

    text = re.sub(r"<Anchor([^>]*)>(.*?)</Anchor>", anchor, text, flags=re.S)

    def image(m):
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(0)))
        cap = attrs.get("caption", "")
        return ('<figure class="img-ph"><div class="img-box">Image<br><small>Alt text: '
                + html.escape(attrs.get("alt", "(missing)")) + "</small></div>"
                + (f"<figcaption>{html.escape(cap)}</figcaption>" if cap else "") + "</figure>")

    return re.sub(r"<Image\b[^>]*/>", image, text)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("out")
    ap.add_argument("--issue", required=True)
    ap.add_argument("--base")
    args = ap.parse_args()

    title, draft_body = body_of(open(args.draft, encoding="utf-8").read())
    snippets = []
    if args.base:
        _, base_body = body_of(open(args.base, encoding="utf-8").read())
        snippets = changed_snippets(base_body, draft_body)
    mode = "Change to an existing article" if args.base else "New article"

    src = to_html_source(f"# {title}\n\n{draft_body}")
    payload = json.dumps(src).replace("</", "<\\/")
    marks = json.dumps(snippets).replace("</", "<\\/")
    n = html.escape(args.issue)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>Draft preview #{n}: {html.escape(title)}</title>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
         color: #1f2328; max-width: 860px; margin: 0 auto 60px; padding: 0 24px; line-height: 1.6; }}
  .banner {{ background: #fff8c5; border: 1px solid #d4a72c; border-radius: 6px; padding: 10px 14px;
             margin: 24px 0; font-size: 14px; }}
  .banner b {{ font-weight: 600; }}
  h2 {{ border-bottom: 1px solid #e1e4e8; padding-bottom: 6px; margin-top: 32px; }}
  code {{ font-family: SFMono-Regular, Menlo, Consolas, monospace; font-size: 13px; background: #f2f3f5;
          padding: 1px 5px; border-radius: 4px; }}
  table {{ border-collapse: collapse; margin: 12px 0; font-size: 14px; }}
  th, td {{ border: 1px solid #d0d7de; padding: 6px 10px; text-align: left; vertical-align: top; }}
  th {{ background: #f6f8fa; }}
  blockquote {{ background: #f3f4f6; border-left: 4px solid #9ca3af; margin: 16px 0; padding: 8px 16px;
               border-radius: 4px; }}
  blockquote p {{ margin: 4px 0; }}
  .callout {{ border-left: 4px solid #9ca3af; background: #f3f4f6; padding: 4px 16px; margin: 20px 0; border-radius: 4px; }}
  .callout.error {{ border-color: #cf222e; background: #ffebe9; }}
  .callout.warn {{ border-color: #d4a72c; background: #fff8c5; }}
  .callout.info {{ border-color: #0969da; background: #ddf4ff; }}
  .callout.okay {{ border-color: #1a7f37; background: #dafbe1; }}
  .callout h3 {{ margin: 10px 0 4px; font-size: 15px; }}
  .tabs {{ border: 1px solid #e1e4e8; border-radius: 6px; margin: 16px 0; }}
  .tabbar {{ display: flex; border-bottom: 1px solid #e1e4e8; background: #fafbfc; }}
  .tabbar button {{ border: none; background: none; padding: 8px 16px; cursor: pointer; font-size: 14px; }}
  .tabbar button.active {{ font-weight: 600; border-bottom: 2px solid #1f2328; }}
  .tab {{ padding: 0 14px; }}
  .img-box {{ border: 2px dashed #c4c9d0; background: #fafbfc; color: #57606a; padding: 30px 16px;
              border-radius: 6px; text-align: center; }}
  details.acc {{ border: 1px solid #e1e4e8; border-radius: 6px; padding: 8px 14px; margin: 10px 0; }}
  .changed {{ background: #dafbe1; outline: 2px solid #1a7f37; border-radius: 3px; }}
  .flag {{ background: #fff1e5; color: #9a6700; font-weight: 600; font-size: 12px; padding: 1px 5px; border-radius: 4px; }}
  a {{ color: #0969da; }}
</style>
</head>
<body>
<div class="banner"><b>Draft preview, not published.</b> {mode} for
<a href="{REPO}/issues/{n}">ticket #{n}</a> · branch <code>issue-{n}</code>
<span id="legend"></span><br><small>Demo with invented tickets. Not affiliated with AppsFlyer.</small></div>
<div id="content"></div>
<script>
  const src = {payload};
  const marks = {marks};
  const root = document.getElementById("content");
  root.innerHTML = marked.parse(src);
  root.innerHTML = root.innerHTML.replace(/\\[(NEEDS VERIFICATION|TO CONFIRM[^\\]]*)\\]/g,
    (m) => '<span class="flag">' + m.slice(1, -1) + '</span>');
  let hits = 0;
  const norm = (s) => s.replace(/\\s+/g, " ").trim();
  marks.forEach((m) => {{
    const key = norm(m).slice(0, 40);
    const els = Array.from(root.querySelectorAll("li, p, td, h1, h2, h3, h4, th"))
      .filter((el) => norm(el.textContent).includes(key));
    const leaf = els.filter((el) => !els.some((o) => o !== el && el.contains(o)));
    leaf.forEach((el) => {{ el.classList.add("changed"); hits++; }});
  }});
  if (marks.length) document.getElementById("legend").innerHTML =
    ' · <span class="changed">&nbsp;changed text&nbsp;</span> (' + hits + ')';
  document.querySelectorAll(".tabs").forEach((tabs) => {{
    const panes = Array.from(tabs.querySelectorAll(":scope > .tab"));
    const bar = document.createElement("div");
    bar.className = "tabbar";
    panes.forEach((pane, i) => {{
      const b = document.createElement("button");
      b.textContent = pane.dataset.title;
      b.onclick = () => {{
        panes.forEach((p, j) => (p.style.display = j === i ? "" : "none"));
        bar.querySelectorAll("button").forEach((x, j) => x.classList.toggle("active", j === i));
      }};
      bar.appendChild(b);
    }});
    tabs.prepend(bar);
    if (panes.length) bar.querySelector("button").click();
  }});
</script>
</body>
</html>
"""
    open(args.out, "w", encoding="utf-8").write(page)
    print(f"wrote {args.out} ({len(snippets)} changed fragment(s) to highlight)")


if __name__ == "__main__":
    main()
