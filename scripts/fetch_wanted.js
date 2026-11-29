#!/usr/bin/env node
// Fetches open place requests for /wanted/ at deploy time and writes them to a
// JSON file that build_growth.js reads (default .wanted/requests.json).
// Fails soft: any error is recorded in the file and the page shows an honest
// "could not load" state. Uses GITHUB_TOKEN when present (needed for the
// Discussions GraphQL API); issues fall back to the public REST API.
'use strict';
const fs = require('fs');
const path = require('path');
const W = require('../lib/wanted');

const REPO = process.env.GITHUB_REPOSITORY || 'openplacerules/openplacerules.github.io';
const [OWNER, NAME] = REPO.split('/');
const TOKEN = process.env.GITHUB_TOKEN || '';
const out = process.argv[2] || path.join(__dirname, '..', '.wanted', 'requests.json');
const H = { accept: 'application/vnd.github+json', 'user-agent': 'openplacerules-build', ...(TOKEN ? { authorization: `Bearer ${TOKEN}` } : {}) };

async function issues() {
  const all = [];
  for (let page = 1; page <= 5; page++) {
    const r = await fetch(`https://api.github.com/repos/${REPO}/issues?state=open&labels=${W.REQUEST_LABEL}&per_page=100&page=${page}`, { headers: H, signal: AbortSignal.timeout(15000) });
    if (!r.ok) throw new Error(`issues: HTTP ${r.status}`);
    const j = await r.json();
    all.push(...j);
    if (j.length < 100) break;
  }
  return all;
}

async function discussions() {
  if (!TOKEN) throw new Error('discussions: no token (the GraphQL API needs one)');
  const q = `query($o:String!,$n:String!){repository(owner:$o,name:$n){discussionCategories(first:50){nodes{id slug}}}}`;
  const gql = async (query, variables) => {
    const r = await fetch('https://api.github.com/graphql', { method: 'POST', headers: { ...H, 'content-type': 'application/json' }, body: JSON.stringify({ query, variables }), signal: AbortSignal.timeout(15000) });
    const j = await r.json();
    if (!r.ok || j.errors) throw new Error('discussions: ' + (j.errors ? j.errors[0].message : 'HTTP ' + r.status));
    return j.data;
  };
  const cats = (await gql(q, { o: OWNER, n: NAME })).repository.discussionCategories.nodes;
  const cat = cats.find((c) => c.slug === W.DISCUSSION_CATEGORY);
  if (!cat) return { list: [], note: 'No "Add a place" discussion category.' };
  const d = await gql(`query($o:String!,$n:String!,$c:ID!){repository(owner:$o,name:$n){discussions(first:100,categoryId:$c,orderBy:{field:CREATED_AT,direction:DESC}){nodes{title url createdAt upvoteCount closed category{slug} comments{totalCount}}}}}`, { o: OWNER, n: NAME, c: cat.id });
  return { list: d.repository.discussions.nodes };
}

(async () => {
  const notes = [];
  let is = [], ds = [], iOk = false, dOk = false;
  try { is = await issues(); iOk = true; } catch (e) { notes.push(String(e.message || e)); }
  try { const r = await discussions(); ds = r.list; dOk = true; if (r.note) notes.push(r.note); } catch (e) { notes.push(String(e.message || e)); }
  const data = W.build({ issues: is, discussions: ds, issuesOk: iOk, discussionsOk: dOk, notes });
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, JSON.stringify(data, null, 2) + '\n');
  console.log(`wanted: ${data.count} open requests (issues ${iOk ? 'ok' : 'unavailable'}, discussions ${dOk ? 'ok' : 'unavailable'})${notes.length ? ' · ' + notes.join(' · ') : ''} -> ${out}`);
})().catch((e) => { console.error('wanted: ' + e.message); }); // never fail the build
