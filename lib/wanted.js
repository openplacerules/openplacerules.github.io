// Most-wanted places (/wanted/). Only honest signals: open "Add a place"
// request issues (label "report", from .github/ISSUE_TEMPLATE/report.md) and
// threads in the Discussions "Add a place" category. Real 👍 counts from GitHub
// are shown when present; nothing is estimated or invented.
'use strict';

const REQUEST_LABEL = 'report';
const DISCUSSION_CATEGORY = 'add-a-place';

const cleanTitle = (t) => String(t || '').replace(/^\s*(report|request|add)\s*:\s*/i, '').trim() || '(untitled request)';

function fromIssue(i) {
  return { source: 'issue', title: cleanTitle(i.title), date: String(i.created_at || '').slice(0, 10), url: i.html_url, thumbs: (i.reactions && i.reactions['+1']) || 0, comments: i.comments || 0 };
}
function fromDiscussion(d) {
  return { source: 'discussion', title: cleanTitle(d.title), date: String(d.createdAt || '').slice(0, 10), url: d.url, thumbs: d.upvoteCount || 0, comments: (d.comments && d.comments.totalCount) || 0 };
}

// Most 👍 first, then newest. Ties are stable by URL.
function rank(items) {
  return [...items].sort((a, b) => b.thumbs - a.thumbs || b.date.localeCompare(a.date) || a.url.localeCompare(b.url));
}

// Normalise the raw API answers into the file the build reads.
function build({ issues = [], discussions = [], issuesOk = false, discussionsOk = false, fetchedAt = new Date().toISOString(), notes = [] }) {
  const items = rank([
    ...issues.filter((i) => !i.pull_request && i.state !== 'closed').map(fromIssue),
    ...discussions.filter((d) => !d.closed && (!d.category || d.category.slug === DISCUSSION_CATEGORY)).map(fromDiscussion),
  ]);
  return { fetched_at: fetchedAt, sources: { issues: issuesOk, discussions: discussionsOk }, notes, count: items.length, items };
}

module.exports = { REQUEST_LABEL, DISCUSSION_CATEGORY, cleanTitle, fromIssue, fromDiscussion, rank, build };
