'use strict';
// Source audit of 2026-12-07: the temporary rules added that day carry the dates their own source states,
// so the build-time status (publishedStatus) flips them to in force and then to expired on the right UTC days.
const test = require('node:test'), assert = require('node:assert');
const core = require('../lib/core.js');
const E = require('../data/seed.json').entries;
const get = (id) => { const e = E.find((x) => x.id === id); assert.ok(e, id); return e; };
const DAY = 86400000;
const shift = (d, n) => new Date(Date.parse(d + 'T00:00:00Z') + n * DAY).toISOString().slice(0, 10);

const EXPECT = {
  // id: [effective_from, expires or null]
  'superior-court-of-california-county-of-san-diego-image-capture-order': ['2026-10-30', '2026-12-31'],
  'tampa-florida-uas-public-gathering-faa-tfr-fdc-6-1430': ['2026-12-11', '2026-12-14'],   // 2200-0430 UTC windows, last one runs into 14 Dec UTC
  'kapolei-hawaii-faa-security-tfr-fdc-6-1219': ['2026-12-11', '2026-12-11'],               // 11 Dec 0300-0500 UTC = 10 Dec 1700-1900 HST
  'us-mexico-border-uas-prohibition-faa-tfr-fdc-6-1205': ['2026-12-04', '2027-11-13'],
  'us-mexico-border-uas-prohibition-faa-tfr-fdc-6-1206': ['2026-12-04', '2027-11-13'],
  'us-mexico-border-uas-prohibition-faa-tfr-fdc-6-1207': ['2026-12-04', '2027-11-13'],
  'australian-open-2027-melbourne-park-conditions-of-entry': ['2027-01-11', '2027-01-31'],
  'edinburghs-hogmanay-street-party-2026': ['2026-12-31', '2027-01-01'],                    // event ends 00:50 on 1 Jan
  'ces-2027-at-aria-show-rules': ['2027-01-06', '2027-01-08'],
  'ces-2027-at-mandalay-bay-media-days-show-rules': ['2027-01-04', '2027-01-05'],
  'ces-2027-at-the-venetian-exhibit-suites-show-rules': ['2027-01-06', '2027-01-09'],
  'ces-2027-at-the-fontainebleau-las-vegas-show-rules': ['2027-01-06', '2027-01-08'],
  'ces-2027-at-wynn-and-encore-hospitality-suites': ['2027-01-06', '2027-01-09'],
  'times-square-new-years-eve-viewing-areas-dec-2026': ['2026-12-31', '2027-01-01'],
  'nrf-2027-retails-big-show-javits-rules': ['2027-01-10', '2027-01-12'],
  'sundance-film-festival-2027-boulder-theatre-rules': ['2027-01-21', '2027-01-31'],
  'dakar-rally-2027-service-team-regulations': ['2027-01-09', '2027-01-23'],
  'miami-g20-summit-drone-restriction-faa-tfr-fdc-6-1301': ['2026-12-12', '2026-12-17'],   // FDC 6/1671 replaces 6/1301; ends 17 Dec 0459 UTC
  'taipei-new-year-city-2027-drone-prohibition': ['2026-12-30', '2026-12-31'],   // 31 Dec 0000 to 1 Jan 0500 Taiwan time = 30 Dec 1600 to 31 Dec 2100 UTC
  'edinburgh-torchlight-parade-hogmanay-2026-restriction-of-flying-si-2026-1223': ['2026-12-29', '2027-01-01'],   // UTC windows 29 Dec 1700 to 1 Jan 0200
  'bondi-beach-temporary-airspace-restriction-14-december-2026': ['2026-12-13', '2026-12-14'],   // 14 Dec in Sydney (UTC+11), times not yet published
  'east-rutherford-new-jersey-faa-security-tfr-fdc-6-1488': ['2026-12-09', '2026-12-11'],   // 1500 to 2000 UTC daily
  'honolulu-hawaii-faa-security-tfr-fdc-6-1448': ['2026-12-13', '2026-12-13'],   // 13 Dec 1300 to 1900 UTC
  'hushcon-2026-seattle': ['2026-12-11', '2026-12-13'],   // 11 and 12 Dec Seattle time
  'worldgaming-ice-igb-affiliate-barcelona-2027': ['2027-01-18', '2027-01-20'],   // ICE 18 to 20 Jan 2027
  'ces-2027-at-bellagio-hospitality-suites': ['2027-01-06', '2027-01-09'],
  'ces-2027-at-vdara-hospitality-suites': ['2027-01-06', '2027-01-09'],
  'ces-2027-attendee-guide-cameras-and-smart-glasses': ['2027-01-06', '2027-01-09'],
  'concord-california-faa-security-tfr-fdc-6-1677': ['2026-12-10', '2027-01-19'],   // 10 Dec 0801 UTC to 19 Jan 0759 UTC
  'naval-station-mayport-florida-faa-security-tfr-fdc-6-1371': ['2026-12-07', '2026-12-12'],   // ends 12 Dec 0700 UTC
  'mumbai-police-drone-and-aerial-device-ban-december-2026': ['2026-12-15', '2027-01-13'],   // order dates, IST
  'wef-2027-davos-airspace-restrictions': ['2027-01-15', null],                              // no end date is published
};

test('audit: temporary entries added on 2026-12-07 carry their source dates', () => {
  for (const [id, [from, to]] of Object.entries(EXPECT)) {
    const e = get(id);
    assert.strictEqual(e.effective_from, from, id + ' effective_from');
    assert.strictEqual(e.expires, to, id + ' expires');
    assert.strictEqual(e.temporary, true, id + ' temporary');
  }
});

test('audit: those entries flip to in force on the start date and to expired the day after the last day', () => {
  for (const [id, [from, to]] of Object.entries(EXPECT)) {
    const e = get(id);
    if (e.status === 'starts_soon') assert.strictEqual(core.publishedStatus(e, shift(from, -1)), 'starts_soon', id + ' day before start');
    assert.strictEqual(core.publishedStatus(e, from), 'in_force_temporary', id + ' on start date');
    if (to) {
      assert.strictEqual(core.publishedStatus(e, to), 'in_force_temporary', id + ' still in force on its last day');
      assert.strictEqual(core.publishedStatus(e, shift(to, 1)), 'expired', id + ' expired after its last day');
    } else {
      assert.strictEqual(core.publishedStatus(e, '2030-01-01'), 'in_force_temporary', id + ' no end date is claimed');
    }
  }
});

test('audit: Kapolei TFR is not shown in force before its UTC start', () => {
  const e = get('kapolei-hawaii-faa-security-tfr-fdc-6-1219');
  assert.strictEqual(core.publishedStatus(e, '2026-12-10'), 'starts_soon');
  assert.strictEqual(core.publishedStatus(e, '2026-12-12'), 'expired');
});

test('audit: wording that the source supports (not a ban where only use or recording is barred)', () => {
  for (const id of ['ateneum-art-museum-helsinki', 'kunsthaus-zurich', 'equinox-clubs-member-policies', 'old-red-medical-museum-utmb-galveston']) {
    assert.strictEqual(get(id).rules.camera_glasses, 'restricted', id);
  }
  assert.strictEqual(get('t-mobile-arena-las-vegas').rules.camera_glasses, 'prohibited');
  assert.doesNotMatch(get('t-mobile-arena-las-vegas').summary, /Smart glasses are not named/);
});
