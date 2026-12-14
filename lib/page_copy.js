// Shared wording for place-page titles, share text, descriptions and OG-card banners.
// In-force (and in-force temporary) titles keep the original "Can I …? Source states …" shape.
// Other lifecycle states get an accurate lead-in. Grammar: plural labels use "are".
'use strict';
const core = require('./core.js');

const SHORT = { camera_glasses: 'smart glasses', recording: 'recording', ai_capture: 'AI capture', robots: 'robots', drones: 'drones', ai_agents: 'AI agents' };
const VERB = { camera_glasses: 'wear Meta glasses or other camera glasses', recording: 'record or take photos', ai_capture: 'use AI camera capture', robots: 'run a robot', drones: 'fly a drone', ai_agents: 'send an AI agent' };
const IN_KINDS = new Set(['jurisdiction', 'airspace', 'park', 'street', 'local_government', 'heritage', 'theme_park']);
const RANK = { unspecified: 0, allowed: 1, restricted: 2, prohibited: 3 };
const ACTS = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones', 'ai_agents'];
// Labels that are grammatically plural in "Source states <label> <is|are> …".
const PLURAL = new Set(['smart glasses', 'robots', 'drones', 'AI agents']);

function ruleOf(e, a) {
  return (e.rules && e.rules[a]) || 'unspecified';
}

function sourceLabel(key) {
  return key === 'recording' ? 'photography' : (SHORT[key] || key);
}

function be(label) {
  return PLURAL.has(label) ? 'are' : 'is';
}

function sourceStates(key, value) {
  const label = sourceLabel(key);
  const raw = String(value || '').trim();
  if (!raw || raw === 'unspecified') return 'not stated';
  const m = raw.match(/^(allowed|restricted|prohibited)\b(.*)$/i);
  if (!m) return 'Source states: ' + raw;
  const verb = { allowed: 'permitted', restricted: 'restricted', prohibited: 'not permitted' }[m[1].toLowerCase()];
  const head = 'Source states ' + label + ' ' + be(label) + ' ' + verb;
  const rest = m[2].trim();
  return rest ? head + ' ' + rest : head;
}

function headlineActs(e) {
  const set = ACTS.filter((a) => e.rules && e.rules[a]);
  set.sort((x, y) => RANK[String(ruleOf(e, y)).split(/\s/)[0].toLowerCase()] - RANK[String(ruleOf(e, x)).split(/\s/)[0].toLowerCase()] || ACTS.indexOf(x) - ACTS.indexOf(y));
  return set;
}

function question(e) {
  const top = headlineActs(e)[0];
  if (!top) return `${e.name}: place rules`;
  return `Can I ${VERB[top]} ${IN_KINDS.has(e.kind) ? 'in' : 'at'} ${e.name}?`;
}

function answer(e) {
  const top = headlineActs(e)[0];
  return top ? sourceStates(top, ruleOf(e, top)) : 'No rule recorded';
}

function cap(s) {
  return s ? s[0].toUpperCase() + s.slice(1) : s;
}

// Lead-in for a non-in-force entry, or '' when the ordinary title should be used unchanged (aside from grammar).
function statusLead(e, today) {
  const status = e.status || '';
  if (status === 'under_review' || status === 'under-review') return 'Under review';
  if (status === 'unverifiable') return 'Unverifiable';
  const life = core.lifecycle(e, today);
  if (life === 'proposed') return 'Proposed restriction';
  if (life === 'not_yet_in_force') {
    return e.effective_from ? 'Restriction starts ' + e.effective_from : 'Restriction starts soon';
  }
  if (life === 'expired') return e.expires ? 'Restriction ended ' + e.expires : 'Expired restriction';
  if (life === 'stale') return 'Source stale';
  if (life === 'in_force' || life === 'temporary') return '';
  if (life) return life.replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase());
  return '';
}

function titleBody(e) {
  return `${question(e)} ${cap(answer(e))}`;
}

function pageTitle(e, today) {
  const lead = statusLead(e, today);
  return (lead ? lead + ': ' + titleBody(e) : titleBody(e)) + ' · OpenPlaceRules';
}

function shareText(e, today) {
  const lead = statusLead(e, today);
  const body = `${question(e)} ${answer(e)}.`;
  return lead ? lead + ': ' + body : body;
}

function pageDescription(e, today) {
  const cname = (cc) => ({
    TH: 'Thailand', JP: 'Japan', US: 'the United States', GB: 'the United Kingdom', SG: 'Singapore', KR: 'South Korea', NO: 'Norway',
    NL: 'the Netherlands', AU: 'Australia', PK: 'Pakistan', HK: 'Hong Kong', KH: 'Cambodia', FR: 'France', DE: 'Germany', IT: 'Italy', ES: 'Spain',
    CA: 'Canada', VA: 'Vatican City', PE: 'Peru', IE: 'Ireland', NZ: 'New Zealand', IN: 'India', AE: 'the United Arab Emirates', CN: 'China', TW: 'Taiwan', MY: 'Malaysia', VN: 'Vietnam',
    ID: 'Indonesia', PH: 'the Philippines', SE: 'Sweden', DK: 'Denmark', FI: 'Finland', BE: 'Belgium', CH: 'Switzerland', AT: 'Austria', EU: 'the European Union',
    MX: 'Mexico', ZA: 'South Africa', QA: 'Qatar', PL: 'Poland', GR: 'Greece', BR: 'Brazil', PT: 'Portugal', TR: 'Turkey', EG: 'Egypt', AR: 'Argentina',
    CL: 'Chile', KE: 'Kenya', SA: 'Saudi Arabia', JO: 'Jordan', CZ: 'Czechia', HU: 'Hungary', CO: 'Colombia', NG: 'Nigeria', IL: 'Israel', MA: 'Morocco', MO: 'Macao',
  }[cc] || cc);
  const acts = headlineActs(e);
  const body = `${e.summary} Rules for ${acts.map((a) => SHORT[a]).join(', ') || 'devices'} at ${e.name}${e.region ? ', ' + e.region : ''}, ${cname(e.country)}. Source-linked, open data.`;
  const lead = statusLead(e, today);
  if (!lead) return body.slice(0, 300);
  const prefix = ({
    'Proposed restriction': 'Proposed, not in force. ',
    'Restriction starts soon': 'Starts soon. ',
    'Source stale': 'Source stale. ',
    'Under review': 'Under review. ',
    'Unverifiable': 'Unverifiable. ',
    'Expired restriction': 'Expired. ',
  }[lead]) || (lead.startsWith('Restriction starts ') ? lead.replace('Restriction starts ', 'Starts ') + '. '
    : lead.startsWith('Restriction ended ') ? lead.replace('Restriction ended ', 'Ended ') + '. '
    : lead + '. ');
  if (body.toLowerCase().startsWith(prefix.toLowerCase().trim())) return body;
  return (prefix + body).slice(0, 300);
}

// Line drawn on the OG card between the venue name and the rule tiles.
function ogBanner(e, today) {
  const own = e.applies_at === 'own_sites' ? ' · applies only at its own sites' : '';
  const lead = statusLead(e, today);
  if (!lead) return { text: 'What the source says' + own, warn: false };
  if (lead === 'Proposed restriction') return { text: 'Proposed, not in force · what the proposal says', warn: true };
  if (lead.startsWith('Restriction starts ')) return { text: lead.replace('Restriction starts ', 'Starts ') + ' · not yet in force', warn: true };
  if (lead === 'Restriction starts soon') return { text: 'Starts soon · not yet in force', warn: true };
  if (lead.startsWith('Restriction ended ')) return { text: lead.replace('Restriction ended ', 'Ended ') + ' · no longer in force', warn: true };
  if (lead === 'Expired restriction') return { text: 'Expired · no longer in force', warn: true };
  if (lead === 'Source stale') return { text: 'Source stale · check before relying on this', warn: true };
  if (lead === 'Under review') return { text: 'Under review · check before relying on this', warn: true };
  if (lead === 'Unverifiable') return { text: 'Unverifiable · the official source could not be confirmed', warn: true };
  return { text: lead, warn: true };
}

module.exports = {
  SHORT, VERB, IN_KINDS, RANK, ACTS, PLURAL, ruleOf, sourceLabel, be, sourceStates,
  headlineActs, question, answer, statusLead, titleBody, pageTitle, shareText, pageDescription, ogBanner,
};
