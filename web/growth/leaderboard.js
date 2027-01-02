(function () {
  'use strict';
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safe(u) {
    return typeof u === 'string' && (/^https:\/\/github\.com\//.test(u) || u === 'https://droneskycheck.it/') ? u : null;
  }
  function link(u, text) {
    return safe(u) ? '<a href="' + esc(u) + '">' + esc(text) + '</a>' : esc(text);
  }
  function plural(n) { return n + (n === 1 ? ' point' : ' points'); }
  function details(p) {
    return '<details class="lb-details"><summary>View contributions<span class="lb-sr"> by ' + esc(p.name) + '</span></summary><ul>' +
      p.contributions.map(function (c) {
        return '<li>' + link(c.url, c.title) + '<span class="lb-sub">' + esc(c.label) +
          (p.role === 'community' ? ' · ' + plural(c.points) : '') + ' · ' + esc(c.date) + '</span></li>';
      }).join('') + '</ul></details>';
  }
  function render(d, repo) {
    var rows = d.leaderboard || [];
    var h = '<section aria-labelledby="lb-ranking"><h2 id="lb-ranking">Community contributors</h2>';
    if (!rows.length) {
      h += '<div class="lb-card"><p>No community contributions have been counted yet. You can be the first.</p></div>';
    } else {
      h += '<div class="lb-card lb-list"><table><caption class="lb-sr">Community contributors ranked by points</caption><thead><tr><th scope="col">Rank</th><th scope="col">Contributor</th><th scope="col" class="lb-points">Points</th></tr></thead><tbody>';
      h += rows.map(function (p) {
        var initial = Array.from(String(p.name || '?').replace(/^@/, ''))[0] || '?';
        return '<tr><td class="lb-rank">' + esc(p.rank) + '</td><td><div class="lb-person"><span class="lb-avatar" aria-hidden="true">' + esc(initial.toUpperCase()) +
          '</span><strong>' + link(p.url, p.name) + '</strong></div>' + details(p) + '</td><td class="lb-points"><strong>' + esc(p.points) + '</strong><span class="lb-sr"> points</span></td></tr>';
      }).join('');
      h += '</tbody></table></div>';
    }
    h += '</section>';

    if (d.pending && d.pending.length) {
      h += '<section aria-labelledby="lb-pending"><h2 id="lb-pending">Thank you, under review</h2><p class="lb-sub">These contributions are waiting for review. They will earn points once merged.</p><div class="lb-card"><ul class="lb-pending">';
      h += d.pending.map(function (p) {
        return '<li><strong>' + link(p.url, p.name) + '</strong><br>' + link(p.contributionUrl, p.title) + '</li>';
      }).join('') + '</ul></div></section>';
    }

    h += '<section aria-labelledby="lb-rules"><h2 id="lb-rules">How points work</h2><p>More detailed work earns more points. Only contributions that have been merged or accepted count.</p><div class="lb-card lb-table"><table><thead><tr><th scope="col">Contribution</th><th scope="col" class="lb-points">Points</th></tr></thead><tbody>';
    Object.keys(d.rules || {}).forEach(function (k) {
      var r = d.rules[k];
      h += '<tr><th scope="row">' + esc(r.label) + '<span class="lb-sub">' + esc(r.description) + '</span></th><td class="lb-points"><strong>' + esc(r.points) + '</strong></td></tr>';
    });
    var lim = d.limits || {};
    h += '</tbody></table></div><ul class="lb-notes">' +
      '<li>A confirmation counts only after a maintainer adds the label <code>check:accepted</code>. Each person earns points for up to ' + esc(lim.confirmationsPerDay || 3) + ' confirmations per day (UTC), and once for the same place every ' + esc(lim.confirmationRepeatDays || 30) + ' days.</li>' +
      '<li>A change report counts after a maintainer adds <code>check:fixed</code>. The same person can earn this once per place every 7 days.</li>' +
      '<li>Reviews count up to ' + esc(lim.reviewsPerDay || 3) + ' per person per day. Reviewing your own work does not count.</li>' +
      '<li>Duplicate, invalid and spam submissions do not count. People with the same number of points share the same rank.</li>' +
      '<li>Points are public recognition for helping improve this free, open registry.</li>' +
      '</ul></section>';

    h += '<section aria-labelledby="lb-team"><h2 id="lb-team">Maintainers and automated accounts</h2><p class="lb-sub">These accounts maintain the project and are not included in the community ranking.</p><div class="lb-card"><ul class="lb-pending">';
    var team = d.team || [];
    h += team.map(function (p) {
      return '<li>' + link(p.url, p.name) + ' <span class="lb-inline">' + (p.role === 'bot' ? 'Automated account' : 'Maintainer') + '</span></li>';
    }).join('');
    if (!team.length) h += '<li>' + link(repo, 'OpenPlaceRules') + ' <span class="lb-inline">Maintainer</span></li>';
    h += '</ul></div></section>';

    var date = d.generatedAt ? new Date(d.generatedAt) : null;
    h += '<p class="lb-sub lb-updated">' + (date && !isNaN(date) ? 'Last updated <time datetime="' + esc(d.generatedAt) + '">' + esc(d.generatedAt.slice(0, 10)) + '</time> (UTC). ' : '') +
      'Updated daily from public <a href="' + esc(repo) + '">GitHub activity</a>.</p>';
    return h;
  }

  if (typeof module !== 'undefined' && module.exports) module.exports = { render: render };
  if (typeof document === 'undefined') return;
  var el = document.getElementById('leaderboard-content');
  if (!el) return;
  fetch('../data/leaderboard.json', { cache: 'no-cache' }).then(function (r) {
    if (!r.ok) throw new Error('HTTP ' + r.status);
    return r.json();
  }).then(function (d) {
    // Keep the static content if nothing changed, preserving any expanded details.
    var next = render(d, el.getAttribute('data-repo'));
    if (el.innerHTML !== next && el.getAttribute('data-generated') !== d.generatedAt) {
      el.innerHTML = next;
      el.setAttribute('data-generated', d.generatedAt);
    }
  }).catch(function () {
    if (!el.children.length) el.textContent = 'The contributor list could not be loaded. Please try again later.';
  });
})();
