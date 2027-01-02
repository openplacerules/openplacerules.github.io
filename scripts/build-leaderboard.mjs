#!/usr/bin/env node
// Builds the public contributor leaderboard from public GitHub data.
// Local:  node scripts/build-leaderboard.mjs   (uses the signed-in gh CLI)
// Actions: GITHUB_TOKEN or GH_TOKEN is set by the workflow.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const readJSON = (p) => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));
export const RULES = readJSON('lib/leaderboard-rules.json');
export const CONFIRMATION_DAILY_CAP = 3;
export const CONFIRMATION_REPEAT_DAYS = 30;
export const REVIEW_DAILY_CAP = 3;

const REPO = process.env.GITHUB_REPOSITORY || 'openplacerules/openplacerules.github.io';
const TOKEN = process.env.GITHUB_TOKEN || process.env.GH_TOKEN || '';
const WEB = 'https://github.com/' + REPO;

async function request(endpoint, { method = 'GET', body, raw = false, optional = false } = {}) {
  let last;
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      if (TOKEN) {
        const r = await fetch('https://api.github.com/' + endpoint.replace(/^\//, ''), {
          method,
          headers: {
            accept: raw ? 'application/vnd.github.raw+json' : 'application/vnd.github+json',
            authorization: 'Bearer ' + TOKEN,
            'user-agent': 'openplacerules-leaderboard',
            'x-github-api-version': '2022-11-28',
            ...(body ? { 'content-type': 'application/json' } : {}),
          },
          body: body ? JSON.stringify(body) : undefined,
          signal: AbortSignal.timeout(30000),
        });
        if (!r.ok) {
          const e = new Error(method + ' ' + endpoint + ': HTTP ' + r.status);
          e.status = r.status;
          throw e;
        }
        const text = await r.text();
        return raw ? text : JSON.parse(text);
      }
      const args = ['api', '-X', method, endpoint, '-H', 'Accept: ' + (raw ? 'application/vnd.github.raw+json' : 'application/vnd.github+json')];
      if (body) args.push('--input', '-');
      let text;
      try {
        text = execFileSync('gh', args, {
          input: body ? JSON.stringify(body) : undefined,
          encoding: 'utf8', maxBuffer: 100 * 1024 * 1024,
          stdio: ['pipe', 'pipe', 'pipe'],
        });
      } catch (err) {
        const m = String(err.stderr || '').match(/HTTP (\d{3})/);
        let detail = '';
        try {
          const parsed = JSON.parse(String(err.stdout || '{}'));
          detail = (parsed.errors || []).map((x) => x.message).join('; ') || parsed.message || '';
        } catch {}
        const e = new Error(method + ' ' + endpoint + ': ' + (m ? 'HTTP ' + m[1] : 'gh request failed') + (detail ? ' (' + detail + ')' : ''));
        e.status = m ? Number(m[1]) : 0;
        throw e;
      }
      return raw ? text : JSON.parse(text);
    } catch (e) {
      if (optional && e.status === 404) return null;
      last = e;
      if (e.status && e.status < 500) break;
      if (attempt < 2) await new Promise((r) => setTimeout(r, 1000 * (attempt + 1)));
    }
  }
  throw last;
}

async function all(endpoint) {
  const result = [];
  for (let page = 1; ; page++) {
    const sep = endpoint.includes('?') ? '&' : '?';
    const rows = await request(endpoint + sep + 'per_page=100&page=' + page);
    if (!Array.isArray(rows)) throw new Error('Unexpected response for ' + endpoint);
    result.push(...rows);
    if (rows.length < 100) return result;
  }
}

async function graphql(query, variables = {}) {
  // Keep the generated connection queries balanced.
  const core = query.replace(/}+$/, '');
  const depth = [...core].reduce((n, c) => n + (c === '{' ? 1 : c === '}' ? -1 : 0), 0);
  query = core + '}'.repeat(depth);
  const d = await request('graphql', { method: 'POST', body: { query, variables } });
  if (d.errors && d.errors.length) throw new Error('GraphQL: ' + d.errors.map((e) => e.message).join('; '));
  return d.data;
}

const lower = (s) => String(s || '').toLowerCase();
const day = (s) => String(s || '').slice(0, 10);
const labelsOf = (x) => new Set((x.labels || []).map((l) => lower(typeof l === 'string' ? l : l.name)));
const validUrl = (s) => {
  try { const u = new URL(s); return u.protocol === 'https:' || u.protocol === 'http:'; }
  catch { return false; }
};
const isTranslationFile = (f) =>
  (/^spec\/i18n\//.test(f) && !/^spec\/i18n\/README\.md$/i.test(f)) ||
  /^translations\//.test(f) ||
  /(^|\/)(README|SPEC|CONTRIBUTING)\.[a-z]{2}([_-][A-Za-z]{2,4})?\.md$/.test(f);
const isRegistryFile = (f) => f === 'data/seed.json' || /^data\/owner\/.+\.json$/.test(f);
const isDocFile = (f) => /\.(md|mdx|txt)$/i.test(f) || /^docs\//.test(f);
const ignoredLabels = ['duplicate', 'invalid', 'wontfix', 'spam', 'contribution:ignored'];

export function entryIdOf(body) {
  const m = String(body || '').match(/^\s*(?:Entry id|Id)\s*:\s*[\x60]?([a-z0-9][a-z0-9-]*)[\x60]?\s*$/im);
  return m ? m[1].toLowerCase() : null;
}

export function checkKind(issue) {
  const labels = labelsOf(issue);
  const confirmed = labels.has('check:confirmed');
  const changed = labels.has('check:changed');
  if (confirmed && changed) return null;
  if (confirmed) return 'confirmed';
  if (changed) return 'changed';
  // GitHub may not apply labels submitted by people without write access.
  const m = String(issue.body || '').match(/^Check:\s*(confirmed|changed)\s*$/im);
  if (m) return lower(m[1]);
  if (labels.has('correction')) return 'changed';
  return null;
}

function normalizedEntry(e) {
  if (!e) return e;
  const copy = { ...e };
  delete copy.retrieved;
  delete copy.freshness;
  return copy;
}

export function diffEntries(before, after) {
  const a = new Map(before.map((e) => [e.id, e]));
  const b = new Map(after.map((e) => [e.id, e]));
  const added = [], changed = [];
  for (const [id, e] of b) {
    if (!id) continue;
    if (!a.has(id)) {
      if (validUrl(e.source && e.source.url)) added.push(id);
    } else if (JSON.stringify(normalizedEntry(a.get(id))) !== JSON.stringify(normalizedEntry(e))) {
      if (validUrl(e.source && e.source.url)) changed.push(id);
    }
  }
  return { added, changed };
}

function ownerEntries(doc) {
  if (!doc) return [];
  const d = doc.doc || doc;
  if (Array.isArray(d)) return d;
  if (Array.isArray(d.entries)) return d.entries;
  if (d.id) return [d];
  return [];
}

async function collect(config) {
  const repo = await request('repos/' + REPO);
  if (repo.private || (repo.visibility && repo.visibility !== 'public')) {
    throw new Error('The leaderboard only uses data from a public repository.');
  }
  const base = 'repos/' + REPO;
  const defaultBranch = repo.default_branch || 'main';
  const items = await all(base + '/issues?state=all&sort=created&direction=asc');
  const comments = await all(base + '/issues/comments?sort=created&direction=asc');
  const inline = await all(base + '/pulls/comments');

  const maintainers = new Set((config.maintainers || []).map(lower));
  if (repo.owner && repo.owner.type === 'User') maintainers.add(lower(repo.owner.login));
  for (const x of items.concat(comments, inline)) {
    if (x.user && ['OWNER', 'MEMBER', 'COLLABORATOR'].includes(x.author_association) && x.user.type !== 'Bot') {
      maintainers.add(lower(x.user.login));
    }
  }

  const byIssue = new Map();
  for (const c of comments) {
    const n = Number(String(c.issue_url || '').split('/').pop());
    if (!byIssue.has(n)) byIssue.set(n, []);
    byIssue.get(n).push(c);
  }

  const fileCache = new Map();
  async function fileAt(file, ref) {
    const key = ref + ':' + file;
    if (!fileCache.has(key)) {
      const encoded = file.split('/').map(encodeURIComponent).join('/');
      const text = await request(base + '/contents/' + encoded + '?ref=' + encodeURIComponent(ref), { raw: true, optional: true });
      fileCache.set(key, text === null ? null : JSON.parse(text));
    }
    return fileCache.get(key);
  }

  const prs = [];
  for (const item of items.filter((x) => x.pull_request)) {
    const user = item.user;
    if (!user) continue;
    const isBot = user.type === 'Bot' || /\[bot\]$/i.test(user.login);
    const merged = Boolean(item.pull_request.merged_at);
    const external = !isBot && !maintainers.has(lower(user.login));
    const pr = { item, files: [], diff: { added: [], changed: [] }, reviews: [], inline: [] };
    // Reviews by outside contributors can also occur on maintainers' pull requests.
    if (!isBot || merged) {
      pr.reviews = await all(base + '/pulls/' + item.number + '/reviews');
    }
    pr.inline = inline.filter((c) => Number(String(c.pull_request_url || '').split('/').pop()) === item.number);
    if (merged && external) {
      const detail = await request(base + '/pulls/' + item.number);
      if (detail.base && detail.base.ref !== defaultBranch) continue;
      pr.files = await all(base + '/pulls/' + item.number + '/files');
      const registryFiles = [...new Set(pr.files.flatMap((f) => [f.filename, f.previous_filename]).filter((f) => f && isRegistryFile(f)))];
      if (registryFiles.length) {
        const comparison = await request(base + '/compare/' + detail.base.sha + '...' + detail.head.sha + '?per_page=1');
        const beforeRef = comparison.merge_base_commit && comparison.merge_base_commit.sha;
        if (!beforeRef) throw new Error('Could not find the base of pull request #' + item.number);
        const before = [], after = [];
        for (const f of registryFiles) {
          const b = await fileAt(f, beforeRef);
          const a = await fileAt(f, detail.head.sha);
          before.push(...(f === 'data/seed.json' ? (b && b.entries) || [] : ownerEntries(b)));
          after.push(...(f === 'data/seed.json' ? (a && a.entries) || [] : ownerEntries(a)));
        }
        pr.diff = diffEntries(before, after);
      }
    }
    prs.push(pr);
  }

  for (const item of items) {
    const l = labelsOf(item);
    if (['check:accepted', 'check:fixed', 'contribution:new-rule', 'contribution:idea', 'review:accepted'].some((x) => l.has(x))) {
      item._events = await all(base + '/issues/' + item.number + '/events');
    }
  }

  const discussions = repo.has_discussions ? await collectDiscussions() : [];

  const historical = [];
  for (const h of config.historicalIdeas || []) {
    const encoded = h.file.split('/').map(encodeURIComponent).join('/');
    const text = await request(base + '/contents/' + encoded + '?ref=' + encodeURIComponent(defaultBranch), { raw: true, optional: true });
    if (text && text.includes(h.verify)) historical.push(h);
  }

  return { items, byIssue, prs, discussions, historical, maintainers: [...maintainers] };
}

async function collectDiscussions() {
  const [owner, name] = REPO.split('/');
  const author = 'author { __typename login } authorAssociation';
  const pi = 'pageInfo { hasNextPage endCursor }';

  async function connection(query, variables, pick) {
    const nodes = [];
    let cursor = null;
    do {
      const data = await graphql(query, { ...variables, cursor });
      const c = pick(data);
      if (!c) throw new Error('Could not read GitHub Discussions.');
      nodes.push(...c.nodes);
      cursor = c.pageInfo.hasNextPage ? c.pageInfo.endCursor : null;
    } while (cursor);
    return nodes;
  }

  const commentsQuery =
    'query($id:ID!,$cursor:String){node(id:$id){... on Discussion{comments(first:100,after:$cursor){' + pi +
    ' nodes{id url createdAt body ' + author + '}}}}}';
  const repliesQuery =
    'query($id:ID!,$cursor:String){node(id:$id){... on DiscussionComment{replies(first:100,after:$cursor){' + pi +
    ' nodes{url createdAt body ' + author + '}}}}}';

  const ds = await connection(
    'query($o:String!,$n:String!,$cursor:String){repository(owner:$o,name:$n){discussions(first:100,after:$cursor){' + pi +
    ' nodes{id number title url createdAt body ' + author + ' comments(first:1){totalCount} labels(first:100){nodes{name}}}}}}}',
    { o: owner, n: name }, (d) => d.repository.discussions);

  const user = (x) => x && x.author ? { login: x.author.login, type: x.author.__typename === 'Bot' ? 'Bot' : 'User' } : null;
  const result = [];
  for (const d of ds) {
    const labels = (d.labels && d.labels.nodes) || [];
    // Labels are needed only for recognized ideas or reviews. Comments are read
    // when a discussion carries a recognition label or when maintainers credit a comment.
    const comments = [];
    if (d.comments.totalCount > 0) {
      const cs = await connection(commentsQuery, { id: d.id }, (x) => x.node && x.node.comments);
      for (const c of cs) {
        comments.push({ user: user(c), author_association: c.authorAssociation, body: c.body, html_url: c.url, created_at: c.createdAt });
        const rs = await connection(repliesQuery, { id: c.id }, (x) => x.node && x.node.replies);
        for (const c2 of rs) comments.push({ user: user(c2), author_association: c2.authorAssociation, body: c2.body, html_url: c2.url, created_at: c2.createdAt });
      }
    }
    let events = [];
    if (labels.some((l) => ['contribution:idea', 'review:accepted', 'contribution:new-rule'].includes(lower(l.name)))) {
      const ev = await connection(
        'query($id:ID!,$cursor:String){node(id:$id){... on Discussion{timelineItems(first:100,after:$cursor,itemTypes:[LABELED_EVENT,UNLABELED_EVENT]){' + pi +
        ' nodes{__typename ... on LabeledEvent{createdAt actor{login __typename} label{name}} ... on UnlabeledEvent{createdAt actor{login __typename} label{name}}}}}}}',
        { id: d.id }, (x) => x.node && x.node.timelineItems);
      events = ev.map((e) => ({
        event: e.__typename === 'LabeledEvent' ? 'labeled' : 'unlabeled',
        actor: e.actor && { login: e.actor.login, type: e.actor.__typename === 'Bot' ? 'Bot' : 'User' },
        label: e.label,
        created_at: e.createdAt,
      }));
    }
    result.push({
      number: d.number, title: d.title, html_url: d.url, created_at: d.createdAt,
      body: d.body, user: user(d), author_association: d.authorAssociation,
      labels, _comments: comments, _events: events, _discussion: true,
    });
  }
  return result;
}

export function score(data, config) {
  const maintainers = new Set((data.maintainers || config.maintainers || []).map(lower));
  const hidden = new Set((config.hidden || []).map(lower));
  const people = new Map();
  for (const d of data.discussions || []) {
    for (const x of [d, ...(d._comments || [])]) {
      if (x.user && x.user.type !== 'Bot' && ['OWNER', 'MEMBER', 'COLLABORATOR'].includes(x.author_association)) maintainers.add(lower(x.user.login));
    }
  }

  const isBot = (u) => Boolean(u && (u.type === 'Bot' || /\[bot\]$/i.test(u.login || '')));
  function person(u, offlineName) {
    if (offlineName) {
      const key = 'name:' + lower(offlineName);
      if (hidden.has(lower(offlineName)) || hidden.has(key)) return null;
      if (!people.has(key)) people.set(key, { key, name: offlineName, login: null, url: null, role: 'community', points: 0, contributions: [] });
      return people.get(key);
    }
    if (!u || !u.login) return null;
    const login = lower(u.login);
    if (hidden.has(login)) return null;
    const key = 'github:' + login;
    if (!people.has(key)) {
      const role = isBot(u) ? 'bot' : maintainers.has(login) ? 'maintainer' : 'community';
      const url = isBot(u) ? null : 'https://github.com/' + encodeURIComponent(u.login);
      people.set(key, { key, name: u.login, login: u.login, url, role, points: 0, contributions: [] });
    }
    return people.get(key);
  }

  const candidates = [];
  function add(u, type, title, url, date, extra = {}) {
    if (!RULES[type]) return;
    candidates.push({ u, type, title, url, date, ...extra });
  }

  function approved(item, label) {
    if (!labelsOf(item).has(label)) return false;
    const events = (item._events || []).filter((e) =>
      (e.event === 'labeled' || e.event === 'unlabeled') && e.label && lower(e.label.name) === label);
    const last = events[events.length - 1];
    if (!last || last.event !== 'labeled' || !last.actor) return false;
    if (!maintainers.has(lower(last.actor.login))) return false;
    if (item.user && lower(item.user.login) === lower(last.actor.login)) {
      // Maintainers are never ranked. A community member cannot approve their own work.
      return false;
    }
    return true;
  }

  const knownUsers = new Map();
  const remember = (u) => { if (u && u.login) knownUsers.set(lower(u.login), u); };
  for (const x of data.items) remember(x.user);
  for (const cs of data.byIssue.values()) for (const c of cs) remember(c.user);
  for (const p of data.prs) for (const r of p.reviews) remember(r.user);
  for (const d of data.discussions || []) {
    remember(d.user);
    for (const c of d._comments || []) remember(c.user);
  }

  const prByNumber = new Map(data.prs.map((p) => [p.item.number, p]));
  const merged = data.prs.filter((p) => p.item.pull_request.merged_at)
    .sort((a, b) => a.item.pull_request.merged_at.localeCompare(b.item.pull_request.merged_at) || a.item.number - b.item.number);

  for (const p of data.prs) {
    const u = p.item.user;
    const personEntry = person(u);
    if (personEntry && personEntry.role !== 'community' && p.item.pull_request.merged_at) {
      add(u, 'code', p.item.title, p.item.html_url, p.item.pull_request.merged_at, { unranked: true, typeName: 'Merged pull request' });
    }
  }

  const creditedNew = new Set();
  for (const p of merged) {
    const x = p.item, u = x.user;
    if (!u || isBot(u) || maintainers.has(lower(u.login))) continue;
    const labels = labelsOf(x);
    if (labels.has('contribution:ignored') || labels.has('spam') || labels.has('invalid') || labels.has('duplicate')) continue;
    const date = x.pull_request.merged_at;
    const files = p.files || [];
    let counted = false;

    for (const id of (p.diff && p.diff.added) || []) {
      if (creditedNew.has(id)) continue;
      creditedNew.add(id);
      add(u, 'newRule', x.title, x.html_url, date, { entryId: id });
      counted = true;
    }
    for (const id of (p.diff && p.diff.changed) || []) {
      add(u, 'correction', x.title, x.html_url, date, { entryId: id });
      counted = true;
    }

    const names = files.map((f) => f.filename);
    const translation = labels.has('translation') || names.some(isTranslationFile);
    if (translation) {
      add(u, 'translation', x.title, x.html_url, date);
      counted = true;
    }
    const other = files.filter((f) => !isRegistryFile(f.filename) && !isTranslationFile(f.filename));
    const code = other.filter((f) => !isDocFile(f.filename));
    const changes = other.reduce((n, f) => n + (f.additions || 0) + (f.deletions || 0), 0);

    if (!counted) {
      if (code.length && other.reduce((n, f) => n + (f.changes ?? ((f.additions || 0) + (f.deletions || 0))), 0) > 0) {
        add(u, 'code', x.title, x.html_url, date);
      } else if (changes > 0 || files.some((f) => f.status === 'renamed')) {
        add(u, changes <= 10 ? 'smallDocs' : 'docs', x.title, x.html_url, date);
      }
    } else if (code.length && !files.some((f) => isRegistryFile(f.filename)) && !translation) {
      add(u, 'code', x.title, x.html_url, date);
    }
  }

  // Reviews: one credit per reviewer per merged pull request, never for one's own work.
  for (const p of data.prs) {
    const x = p.item;
    if (!x.pull_request.merged_at || labelsOf(x).has('contribution:ignored')) continue;
    const reviewed = new Set();
    for (const r of p.reviews || []) {
      const u = r.user;
      if (!u || (x.user && lower(u.login) === lower(x.user.login))) continue;
      if (!['APPROVED', 'CHANGES_REQUESTED', 'COMMENTED'].includes(r.state)) continue;
      const hasInline = (p.inline || []).some((c) => c.pull_request_review_id === r.id);
      if (r.state === 'COMMENTED' && !String(r.body || '').trim() && !hasInline) continue;
      if (reviewed.has(lower(u.login))) continue;
      reviewed.add(lower(u.login));
      add(u, 'review', 'Review: ' + x.title, r.html_url || x.html_url, r.submitted_at || x.pull_request.merged_at, { thread: 'pr:' + x.number });
    }
  }

  const threads = [
    ...data.items.map((x) => ({ x, comments: data.byIssue.get(x.number) || [] })),
    ...(data.discussions || []).map((x) => ({ x, comments: x._comments || [] })),
  ];

  for (const { x, comments } of threads) {
    const labels = labelsOf(x);
    if (ignoredLabels.some((l) => labels.has(l))) continue;
    const u = x.user;
    if (!x.pull_request) {
      const id = entryIdOf(x.body);
      const kind = checkKind(x);
      if (kind === 'confirmed' && id && approved(x, 'check:accepted')) {
        add(u, 'confirmation', x.title, x.html_url, x.created_at, { entryId: id });
      } else if (kind === 'changed' && approved(x, 'check:fixed')) {
        add(u, 'changed', x.title, x.html_url, x.created_at, { entryId: id });
      } else if (approved(x, 'contribution:new-rule')) {
        const urls = String(x.body || '').match(/https?:\/\/[^\s<>()\]]+/g) || [];
        const sourced = urls.some((s) => validUrl(s) && !s.startsWith('https://openplacerules.org/') && !s.startsWith(WEB));
        if (sourced && (!id || !creditedNew.has(id))) {
          if (id) creditedNew.add(id);
          add(u, 'newRule', x.title, x.html_url, x.created_at, { entryId: id });
        }
      }
    }
    if (approved(x, 'contribution:idea')) add(u, 'idea', x.title, x.html_url, x.created_at);
    if (approved(x, 'review:accepted')) add(u, 'review', x.title, x.html_url, x.created_at);

    // A maintainer can recognize a specific idea or review left in a comment:
    // /credit @username idea
    const manual = new Set();
    for (const c of comments) {
      if (!c.user || !maintainers.has(lower(c.user.login))) continue;
      for (const line of String(c.body || '').split(/\r?\n/)) {
        const m = line.trim().match(/^\/credit\s+@([A-Za-z0-9-]+)\s+(idea|review)$/i);
        if (!m) continue;
        const target = lower(m[1]), type = lower(m[2]);
        if (target === lower(c.user.login)) continue;
        const key = target + ':' + type;
        if (manual.has(key)) continue;
        const recipient = knownUsers.get(target);
        const participated = (u && lower(u.login) === target) || comments.some((z) => z.user && lower(z.user.login) === target);
        if (!recipient || !participated) continue;
        manual.add(key);
        add(recipient, type, x.title, x.html_url, c.created_at);
      }
    }
  }

  for (const h of data.historical || []) {
    if (h.entries && h.entries.length) {
      for (const entry of h.entries) {
        if (creditedNew.has(entry.id)) continue;
        creditedNew.add(entry.id);
        add(null, 'newRule', entry.name, WEB + '/blob/main/CREDITS.md', h.date,
            { offlineName: h.name, profileUrl: h.url, entryId: entry.id });
      }
    } else {
      add(null, 'idea', h.title, h.source, h.date, { offlineName: h.name });
    }
  }

  candidates.sort((a, b) => String(a.date).localeCompare(String(b.date)) || String(a.url).localeCompare(String(b.url)));

  const daily = new Map();
  const lastByEntry = new Map();
  const seenManual = new Set();
  for (const c of candidates) {
    const p = person(c.u, c.offlineName);
    if (!p) continue;
    if (c.offlineName && c.profileUrl) p.url = c.profileUrl;
    if (c.type === 'confirmation' || c.type === 'changed') {
      if (c.entryId) {
        const k = [p.key, c.type, c.entryId].join('|');
        const prev = lastByEntry.get(k);
        const window = c.type === 'confirmation' ? CONFIRMATION_REPEAT_DAYS : 7;
        if (prev && new Date(c.date) - new Date(prev) < window * 86400000) continue;
        if (c.type === 'confirmation') {
          const dk = p.key + '|confirmation|' + day(c.date);
          if ((daily.get(dk) || 0) >= CONFIRMATION_DAILY_CAP) continue;
          daily.set(dk, (daily.get(dk) || 0) + 1);
        }
        lastByEntry.set(k, c.date);
      } else if (c.type === 'confirmation') continue;
    }
    if (c.type === 'review') {
      const dk = p.key + '|review|' + day(c.date);
      if ((daily.get(dk) || 0) >= REVIEW_DAILY_CAP) continue;
      daily.set(dk, (daily.get(dk) || 0) + 1);
    }
    const dedupe = [p.key, c.type, c.url, c.entryId || ''].join('|');
    if (seenManual.has(dedupe)) continue;
    seenManual.add(dedupe);

    const points = c.unranked ? 0 : RULES[c.type].points;
    p.points += points;
    p.contributions.push({
      type: c.type,
      label: c.typeName || RULES[c.type].label,
      title: c.title,
      url: c.url,
      date: day(c.date),
      points,
      ...(c.entryId ? { entryId: c.entryId } : {}),
    });
  }

  // Open translations and other outside pull requests are acknowledged separately.
  const pending = [];
  for (const p of data.prs) {
    const x = p.item;
    if (x.state !== 'open' || x.pull_request.merged_at || x.draft) continue;
    const labels = labelsOf(x);
    if (ignoredLabels.some((l) => labels.has(l))) continue;
    const pp = person(x.user);
    if (!pp || pp.role !== 'community') continue;
    pending.push({ name: pp.name, url: pp.url, title: x.title, contributionUrl: x.html_url, date: day(x.created_at) });
  }

  for (const login of config.maintainers || []) {
    const p = person({ login, type: 'User' });
    if (p) p._configured = true;
  }
  const credited = [...people.values()].filter((p) => p.contributions.length || p._configured);
  for (const p of credited) p.contributions.reverse();
  const community = credited.filter((p) => p.role === 'community')
    .sort((a, b) => b.points - a.points || a.name.localeCompare(b.name, 'en'));
  community.forEach((p, i) => {
    p.rank = i > 0 && community[i - 1].points === p.points ? community[i - 1].rank : i + 1;
  });
  const clean = ({ key, _configured, ...p }) => p;
  return {
    version: 1,
    generatedAt: new Date().toISOString(),
    repository: WEB,
    leaderboard: community.map(clean),
    team: credited.filter((p) => p.role !== 'community').sort((a, b) => a.name.localeCompare(b.name, 'en')).map(clean),
    pending: pending.sort((a, b) => a.date.localeCompare(b.date)),
    rules: RULES,
    limits: {
      confirmationsPerDay: CONFIRMATION_DAILY_CAP,
      confirmationRepeatDays: CONFIRMATION_REPEAT_DAYS,
      reviewsPerDay: REVIEW_DAILY_CAP,
    },
  };
}

export async function main() {
  const config = readJSON('data/leaderboard-config.json');
  const output = path.resolve(process.argv[2] || path.join(root, 'data', 'leaderboard.json'));
  const data = await collect(config);
  const result = score(data, config);
  fs.mkdirSync(path.dirname(output), { recursive: true });
  const tmp = output + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(result, null, 2) + '\n');
  fs.renameSync(tmp, output);
  console.log('leaderboard: ' + result.leaderboard.length + ' community contributors, ' + result.pending.length + ' open pull requests -> ' + path.relative(root, output));
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().catch((e) => {
    console.error('leaderboard: ' + e.message);
    process.exitCode = 1;
  });
}
