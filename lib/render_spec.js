'use strict';
// Renders SPEC.md to HTML for spec.html at build time, using the vendored marked
// (lib/vendor/marked.esm.js, MIT, see licenses/marked-MIT.txt). The spec wording is not changed:
// only markup (headings, tables, code, lists) is produced, and each heading gets an id anchor.
const { marked } = require('./vendor/marked.esm.js');

const decode = (s) => s.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const escapeHtml = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

// GitHub-style heading slug: lower case, punctuation dropped (periods, parentheses, commas,
// backticks...), spaces to hyphens, underscores kept. "3.1 \`ai_agents\` (optional, self-declared)"
// becomes "31-ai_agents-optional-self-declared".
function slug(text) {
  return decode(text.replace(/<[^>]+>/g, '')).trim().toLowerCase()
    .replace(/[^\p{L}\p{N}\s_-]/gu, '').replace(/\s/g, '-');
}

function renderSpec(md) {
  let html = marked.parse(md, { gfm: true, breaks: false });
  const seen = new Map(), toc = [];
  html = html.replace(/<h([1-6])>([\s\S]*?)<\/h\1>/g, (_, level, inner) => {
    let id = slug(inner) || 'section';
    const n = seen.get(id) || 0; seen.set(id, n + 1);
    if (n) id = id + '-' + n;
    if (level === '2' || level === '3') toc.push({ level: Number(level), id, text: inner });
    return '<h' + level + ' id="' + escapeHtml(id) + '"><a class="anchor" href="#' + escapeHtml(id) + '" aria-label="Link to this section">#</a>' + inner + '</h' + level + '>';
  });
  html = html.replace(/<table>/g, '<div class="table-wrap"><table>').replace(/<\/table>/g, '</table></div>');
  const tocHtml = toc.length ? '<nav class="spec-toc" aria-label="Contents"><p>Contents</p><ul>' + toc.map((t) =>
    '<li class="lvl' + t.level + '"><a href="#' + escapeHtml(t.id) + '">' + t.text + '</a></li>').join('') + '</ul></nav>' : '';
  return { html, tocHtml, toc };
}

module.exports = { renderSpec, slug };
