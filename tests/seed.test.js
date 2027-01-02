'use strict';
const test = require('node:test'), assert = require('node:assert');
const core = require('../lib/core.js');
const seed = require('../data/seed.json');
const E = seed.entries;
const byName = (re) => E.filter((e) => re.test(e.name));

test('seed: size and sourcing rules', () => {
  assert.ok(E.length >= 190, `entries ${E.length}`);
  for (const e of E) {
    assert.match(e.source.url, /^https?:\/\//, e.id);
    assert.ok(['official', 'secondary'].includes(e.source.type), e.id);
  }
  // Phase 3 replaced these secondary sources
  assert.ok(!E.some((e) => /xtour|phnom penh post/i.test(e.source.publisher)), 'XTOUR / Phnom Penh Post no longer primary sources');
});

test('seed: Thai and Singapore airport circles use official AIP reference points', () => {
  const th = byName(/9 km drone zone/);
  assert.ok(th.length >= 15);
  for (const e of th) {
    assert.strictEqual(e.location.precision, 'official_coordinates');
    assert.match(e.location.coordinates_source, /aip\.caat\.or\.th/);
    assert.strictEqual(e.geometry.radius_m, 9000);
  }
  for (const e of byName(/5 km drone zone/)) assert.match(e.location.coordinates_source, /aim-sg\.caas\.gov\.sg/);
});

test('seed: Japan Drone Act zones are 1,000 m (Act No. 47 of 2026)', () => {
  const jp = byName(/Drone Act zone/);
  assert.ok(jp.length >= 6);
  for (const e of jp) { assert.strictEqual(e.geometry.radius_m, 1000); assert.match(e.summary, /1,000 m/); }
});

test('seed: FAA TFR polygons and circles answer point checks', () => {
  const mc = byName(/Mcgregor — FAA security TFR/i)[0];
  assert.ok(mc && mc.geometry.type === 'Polygon');
  const inside = core.check(E, { lat: 31.415, lng: -97.465, activity: 'drones' });
  assert.strictEqual(inside.answer, 'prohibited');
  assert.ok(inside.matches.some((m) => m.id === mc.id));
  const far = core.check(E, { lat: 31.20, lng: -97.80, activity: 'drones' });
  assert.ok(!far.matches.some((m) => m.id === mc.id));
  const dl = core.check(E, { lat: 33.8121, lng: -117.9190, activity: 'drones' });
  assert.strictEqual(dl.answer, 'prohibited');
  assert.ok(dl.matches.some((m) => /Disneyland/.test(m.name)));
});

test('seed: Punjab extension end date is derived and labelled', () => {
  const p = byName(/^Punjab province/)[0];
  assert.strictEqual(p.expires, '2027-01-17');
  assert.match(p.lifecycle_note, /derived, not published/);
});

test('seed: mainland China drone rules exclude Hong Kong and Macao', () => {
  const cn = byName(/^China \(drone controlled airspace/)[0];
  assert.ok(cn && cn.geometry.type === 'MultiPolygon');
  const hit = (lat, lng) => core.check(E, { lat, lng, activity: 'drones' }).matches.some((m) => m.id === cn.id);
  assert.ok(hit(39.9, 116.4), 'Beijing');
  assert.ok(!hit(22.30, 114.17), 'Hong Kong');
  assert.ok(!hit(22.19, 113.54), 'Macao');
});

test('seed: Beijing bans drone flights city-wide and mainland entries carry official sources (phase 29)', () => {
  const bj = byName(/^Beijing \(drone flight, possession and carriage ban\)/)[0];
  assert.ok(bj && bj.country === 'CN' && bj.rules.drones === 'prohibited');
  assert.ok(['Polygon', 'MultiPolygon'].includes(bj.geometry.type));
  assert.match(bj.summary, /whole of Beijing/);
  const hit = core.check(E, { lat: 39.9042, lng: 116.4074, activity: 'drones' });
  assert.strictEqual(hit.answer, 'prohibited');
  assert.ok(hit.matches.some((m) => m.id === bj.id));
  const cn = E.filter((e) => e.country === 'CN');
  assert.ok(cn.length >= 15, 'mainland China entries ' + cn.length);
  for (const e of cn) assert.strictEqual(e.source.type, 'official', e.id);
});

test('seed: Army-Navy Game day VIP restriction covers MetLife Stadium and Manhattan (phase 30)', () => {
  const an = E.find((e) => e.id === 'army-navy-game-metlife-stadium-vip-tfr-fdc-6-2175');
  assert.ok(an && an.rules.drones === 'prohibited' && an.temporary === true);
  assert.strictEqual(an.geometry.type, 'circle');
  assert.strictEqual(an.geometry.radius_m, 55560);
  assert.strictEqual(an.effective_from, '2026-12-12');
  assert.strictEqual(an.expires, '2026-12-13');
  assert.match(an.source.url, /detail_6_2175$/);
  for (const [lat, lng] of [[40.8135, -74.0744], [40.7580, -73.9855]]) {
    const hit = core.check(E, { lat, lng, activity: 'drones' });
    assert.ok(hit.matches.some((m) => m.id === an.id), 'covered ' + lat + ',' + lng);
  }
});

test('seed: delivery-robot rules for Chicago, Alexandria, Finland, Estonia, Barnsley and proposed Miami-Dade (phase 32)', () => {
  const ids = ['chicago-sidewalks-personal-delivery-device-pilot', 'alexandria-va-personal-delivery-devices', 'finland-sidewalks-delivery-robots',
    'estonia-sidewalks-self-driving-delivery-robots', 'barnsley-delivery-robot-trials', 'miami-dade-county-personal-delivery-devices-ordinance-proposed'];
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.rules.robots, 'restricted', id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.ok(e.geometry && ['Polygon', 'MultiPolygon'].includes(e.geometry.type), id + ' boundary');
  }
  const chi = E.find((x) => x.id === 'chicago-sidewalks-personal-delivery-device-pilot');
  assert.strictEqual(chi.expires, '2027-05-31');
  assert.strictEqual(chi.temporary, true);
  assert.strictEqual(E.find((x) => x.id === 'miami-dade-county-personal-delivery-devices-ordinance-proposed').status, 'proposed');
  for (const [lat, lng, id] of [[41.8781, -87.6298, 'chicago-sidewalks-personal-delivery-device-pilot'], [60.1699, 24.9384, 'finland-sidewalks-delivery-robots'],
    [59.437, 24.7536, 'estonia-sidewalks-self-driving-delivery-robots']]) {
    const hit = core.check(E, { lat, lng, activity: 'robots' });
    assert.ok(hit.matches.some((m) => m.id === id), 'covered ' + id);
  }
});

test('seed: phase 33 batch (Taiwan New Year drone prohibitions, Hoboken robots, Delhi IGI drones, NTNU and Radboud smart glasses)', () => {
  const drones = ['hsinchu-county-2027-new-years-eve-party-drone-prohibition', 'taichung-2027-new-years-eve-party-central-park-drone-prohibition',
    'taichung-2027-new-years-day-flag-raising-drone-prohibition', 'miaoli-county-2027-new-years-day-flag-raising-drone-prohibition',
    'new-taipei-christmasland-2026-drone-prohibition', 'new-taipei-2027-1314-cross-river-fireworks-drone-control-zone'];
  for (const id of drones) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.rules.drones, 'prohibited', id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.ok(e.geometry && e.geometry.type === 'Polygon', id + ' polygon');
    assert.strictEqual(e.temporary, true, id);
  }
  const hob = E.find((x) => x.id === 'hoboken-delivery-robot-pilot-personal-delivery-devices');
  assert.ok(hob && hob.rules.robots === 'restricted');
  const igi = E.find((x) => x.id === 'delhi-igi-airport-sub-division-drone-ban-nov-2026-jan-2027');
  assert.ok(igi && igi.expires === '2027-01-16');
  for (const id of ['ntnu-campuses-smart-glasses-guideline', 'radboud-university-campus-camera-glasses-ban']) {
    const e = E.find((x) => x.id === id);
    assert.ok(e && e.rules.camera_glasses === 'prohibited', id);
  }
  const hit = core.check(E, { lat: 24.826653, lng: 121.012722, activity: 'drones' });
  assert.ok(hit.matches.some((m) => m.id === 'hsinchu-county-2027-new-years-eve-party-drone-prohibition'), 'hsinchu covered');
});

test('seed: phase 34 batch (Taiwan revised drone-area lists, QPAC, Ensemble Arts Philly, theatres, Glenstone, university smart-glasses rules)', () => {
  const lists = ['taipei-city-prohibited-or-restricted-drone-areas-dec-2026', 'new-taipei-city-prohibited-or-restricted-drone-areas-dec-2026',
    'taoyuan-city-prohibited-or-restricted-drone-areas-dec-2026', 'taichung-city-prohibited-or-restricted-drone-areas-dec-2026',
    'tainan-city-prohibited-or-restricted-drone-areas-dec-2026', 'kaohsiung-city-prohibited-or-restricted-drone-areas-dec-2026',
    'keelung-city-prohibited-or-restricted-drone-areas-dec-2026', 'hsinchu-city-prohibited-or-restricted-drone-areas-dec-2026',
    'taitung-county-prohibited-or-restricted-drone-areas-dec-2026', 'hualien-county-prohibited-or-restricted-drone-areas-dec-2026'];
  for (const id of lists) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.rules.drones, 'restricted', id);
    assert.strictEqual(e.effective_from, '2026-12-22', id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.ok(e.geometry && ['Polygon', 'MultiPolygon'].includes(e.geometry.type), id + ' boundary');
    const polys = e.geometry.type === 'MultiPolygon' ? e.geometry.coordinates : [e.geometry.coordinates];
    const pts = polys.flatMap((p) => p[0]);
    const lons = pts.map((p) => p[0]);
    assert.ok(Math.max(...lons) - Math.min(...lons) > 0.05, id + ' boundary is an area, not a building');
  }
  for (const id of ['stanford-university-assessments-smart-glasses-guidance', 'university-of-chicago-sds-testing-center-smart-glasses',
    'university-of-helsinki-examinations-smart-glasses', 'sakarya-university-examinations-smart-glasses',
    'wolverhampton-grand-theatre-smart-glasses-and-recording', 'charing-cross-theatre-london-recording-and-smart-glasses']) {
    const e = E.find((x) => x.id === id);
    assert.ok(e && e.rules.camera_glasses === 'prohibited', id);
    assert.strictEqual(e.source.type, 'official', id);
  }
  for (const id of ['queensland-performing-arts-centre-qpac-conditions-of-entry', 'ensemble-arts-philly-venues-audience-guidelines',
    'university-of-galway-examination-venues-smart-glasses', 'glenstone-museum-potomac-photography-policy']) {
    const e = E.find((x) => x.id === id);
    assert.ok(e && e.rules.camera_glasses === 'restricted', id);
  }
  const sak = E.find((x) => x.id === 'sakarya-university-examinations-smart-glasses');
  assert.strictEqual(sak.country, 'TR');
  const hit = core.check(E, { lat: 25.13172, lng: 121.74465, activity: 'drones' });
  assert.ok(hit.matches.some((m) => m.id === 'keelung-city-prohibited-or-restricted-drone-areas-dec-2026'), 'keelung covered');
});

test('seed: phase 35 corridor batch (SF Bay Area, London, NYC airports, transit, hospitals, courts, stadium, university, parks)', () => {
  const ids = [
    'san-francisco-international-airport-sfo-filming-policy',
    'oakland-international-airport-oak-filming-requirements',
    'san-jose-mineta-international-airport-sjc-drone-policy',
    'bart-san-francisco-bay-area-photography-and-videography-policy',
    'sfmta-muni-san-francisco-filming-and-photography-guidelines',
    'sf-dph-zuckerberg-sfgh-personal-and-care-related-recording-policy',
    'levis-stadium-santa-clara-cameras-and-drones',
    'san-francisco-superior-court-courtroom-conduct-recording',
    'uc-berkeley-unmanned-aircraft-system-drone-policy',
    'east-bay-regional-park-district-drone-prohibition',
    'network-rail-london-stations-photography-and-filming-guidelines',
    'guys-and-st-thomas-nhs-london-filming-and-photography-guidance',
    'kings-college-hospital-nhs-london-filming-and-photography',
    'barts-health-nhs-trust-london-filming-and-photography',
    'us-district-court-sdny-local-civil-rule-1-8-recording',
    'us-district-court-edny-brooklyn-local-civil-rule-1-8-recording',
    'newyork-presbyterian-hospital-new-york-filming-and-recording',
    'nyu-langone-health-new-york-photography-and-recording',
  ];
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.ok(e.location && typeof e.location.lat === 'number' && typeof e.location.lng === 'number', id + ' coords');
  }
  assert.strictEqual(E.find((x) => x.id === 'levis-stadium-santa-clara-cameras-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'east-bay-regional-park-district-drone-prohibition').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'us-district-court-sdny-local-civil-rule-1-8-recording').rules.recording, 'prohibited');
});

test('seed: phase 36 corridor batch (NYC airports, transit, drones, universities, court; SF Bay Area hospitals, transit, stadium, museum, university, court, park; London transit, universities)', () => {
  const ids = [
    'john-f-kennedy-international-airport-jfk-media-filming-and-photography',
    'laguardia-airport-lga-media-filming-and-photography',
    'newark-liberty-international-airport-ewr-media-filming-and-photography',
    'path-train-port-authority-trans-hudson-photography-and-filming-rules',
    'nyc-ferry-new-york-city-transit-onboard-filming-requests',
    'new-york-city-drone-take-off-and-landing-permits-nypd',
    'columbia-university-new-york-city-unmanned-aircraft-systems-policy',
    'fordham-university-new-york-city-drones-unmanned-aircraft-systems',
    'us-court-of-appeals-second-circuit-new-york-cameras-in-the-courtroom',
    'brooklyn-bridge-park-new-york-city-drone-permits-not-issued',
    'san-francisco-va-medical-center-visitation-policy-cameras',
    'ucsf-health-hospitals-san-francisco-taking-pictures-policy',
    'caltrain-san-francisco-bay-area-filming-permit-requirements',
    'chase-center-san-francisco-camera-and-video-policy',
    'fine-arts-museums-of-san-francisco-de-young-legion-of-honor-photography-and-drones',
    'university-of-san-francisco-unmanned-aircraft-systems-drone-policy',
    'california-court-of-appeal-first-appellate-district-san-francisco-electronic-devices',
    'golden-gate-national-recreation-area-san-francisco-no-drone-zone',
    'transport-for-london-tfl-conditions-of-carriage-photography-and-filming',
    'uber-boat-by-thames-clippers-london-transit-filming-enquiries',
    'university-college-london-ucl-drones-and-unmanned-aircraft-flying',
    'kings-college-london-filming-policy-and-procedure',
  ];
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-21', id);
    assert.ok(e.location && typeof e.location.lat === 'number' && typeof e.location.lng === 'number', id + ' coords');
    assert.ok(!/[\u2014]/.test(e.summary), id + ' em dash');
  }
  const C = require('../lib/corridors');
  const cov = Object.fromEntries(C.coverage(E).map((r) => [r.corridor.id, r]));
  assert.deepStrictEqual(cov['sf-bay-area'].gaps, [], 'SF Bay Area gaps closed');
  assert.ok(!cov['nyc'].gaps.some((g) => g.category !== 'delivery_robots_sidewalks'), 'NYC only delivery robots gap remains');
  assert.ok(!cov['london'].gaps.some((g) => g.category !== 'delivery_robots_sidewalks'), 'London only delivery robots gap remains');
  assert.strictEqual(E.find((x) => x.id === 'brooklyn-bridge-park-new-york-city-drone-permits-not-issued').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'fine-arts-museums-of-san-francisco-de-young-legion-of-honor-photography-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'california-court-of-appeal-first-appellate-district-san-francisco-electronic-devices').rules.recording, 'prohibited');
});

test('seed: phase 37 corridor batch (SF Bay Area SAP Center smart-glasses ban, Presidio, Ninth Circuit, Santa Clara court/univ, museums; NYC Barclays, AMNH, Guggenheim, Central Park, Hudson River Park; London Stansted, The O2, Tottenham, UCLH, Imperial)', () => {
  const ids = [
    'sap-center-at-san-jose-ai-smart-glasses-and-recording-policy',
    'the-presidio-san-francisco-operating-drones-policy',
    'us-court-of-appeals-ninth-circuit-san-francisco-photo-and-electronics',
    'santa-clara-county-superior-court-recording-and-broadcasting',
    'santa-clara-university-drone-use-and-procedures',
    'asian-art-museum-san-francisco-photography-and-drones',
    'exploratorium-san-francisco-photography-and-video-policy',
    'california-academy-of-sciences-san-francisco-filming-and-photo-shoots',
    'barclays-center-brooklyn-cameras-recording-and-drones',
    'american-museum-of-natural-history-new-york-photography-and-drones',
    'solomon-r-guggenheim-museum-new-york-visitor-photography',
    'central-park-new-york-film-photo-and-drones',
    'hudson-river-park-new-york-drones-prohibited',
    'london-stansted-airport-location-filming-and-photography',
    'the-o2-arena-london-cameras-and-recording-equipment',
    'tottenham-hotspur-stadium-london-ground-regulations-recording',
    'uclh-nhs-london-mobile-phones-photos-and-recording',
    'imperial-college-london-library-filming-and-photography',
  ];
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-22', id);
    assert.ok(e.location && typeof e.location.lat === 'number' && typeof e.location.lng === 'number', id + ' coords');
    assert.ok(!/[\u2014]/.test(e.summary), id + ' em dash');
  }
  assert.strictEqual(E.find((x) => x.id === 'sap-center-at-san-jose-ai-smart-glasses-and-recording-policy').rules.camera_glasses, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'barclays-center-brooklyn-cameras-recording-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'central-park-new-york-film-photo-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'hudson-river-park-new-york-drones-prohibited').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'the-o2-arena-london-cameras-and-recording-equipment').rules.recording, 'prohibited');
});

test('seed: phase 38 corridor batch (SF Bay Area Alameda Court, SJSU, Film SF drones, Oakland drones, Oakland Arena, PayPal Park; London LCY 5km FRZ, Luton, Emirates Stadium, Hampstead Heath, GOSH, Imperial NHS, QMUL; NYC Northwell 800.22, Montefiore, NYU, Staten Island Ferry, MOME, Brooklyn Museum, Carnegie Hall, NY 22 NYCRR 29.1)', () => {
  const ids = [
    'alameda-county-superior-court-media-and-recording-rules',
    'san-jose-state-university-sjsu-drones-compliance',
    'san-francisco-film-sf-drone-filming-permit-requirements',
    'city-of-oakland-filming-with-drones-permit-policy',
    'oakland-arena-and-coliseum-drones-and-cameras-policy',
    'paypal-park-san-jose-cameras-recording-and-drones',
    'london-city-airport-lcy-5km-drone-flight-restriction-zone',
    'london-luton-airport-lla-filming-and-photography-permits',
    'emirates-stadium-arsenal-ground-regulations-drones-and-recording',
    'hampstead-heath-london-filming-photography-and-drones',
    'great-ormond-street-hospital-gosh-london-filming-and-photography',
    'imperial-college-healthcare-nhs-trust-london-filming-and-photography',
    'queen-mary-university-of-london-qmul-drones-guidance',
    'northwell-health-new-york-policy-800-22-audiovisual-recording',
    'montefiore-medical-center-bronx-nyc-media-photography-policy',
    'new-york-university-nyu-campus-filming-and-photography',
    'staten-island-ferry-nyc-dot-filming-and-photography-permits',
    'nyc-mome-exterior-filming-and-photography-permit-rules',
    'brooklyn-museum-new-york-film-and-photo-shoots',
    'carnegie-hall-new-york-photography-and-recording-policy',
    'new-york-state-courts-22-nycrr-29-1-courthouse-recording',
  ];
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-23', id);
    assert.ok(e.location && typeof e.location.lat === 'number' && typeof e.location.lng === 'number', id + ' coords');
    assert.ok(!/[\u2014]/.test(e.summary), id + ' em dash');
  }
  assert.strictEqual(E.find((x) => x.id === 'oakland-arena-and-coliseum-drones-and-cameras-policy').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'paypal-park-san-jose-cameras-recording-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'london-city-airport-lcy-5km-drone-flight-restriction-zone').location.radius_m, 5000);
  assert.strictEqual(E.find((x) => x.id === 'emirates-stadium-arsenal-ground-regulations-drones-and-recording').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'hampstead-heath-london-filming-photography-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'new-york-state-courts-22-nycrr-29-1-courthouse-recording').rules.recording, 'prohibited');
});

test('seed: phase 39 official robot-law queue and Tier 2 hardware-city batch (DC/NC Dec 2026 statute refreshes; SG LTA, Coral Gables, Foster City, Austin; Austin, Miami, Phoenix, DFW, Houston, Singapore, LA)', () => {
  const ids = [
    'singapore-lta-autonomous-mobile-robots-public-paths',
    'coral-gables-personal-delivery-devices-ordinance-2026-18',
    'foster-city-autonomous-delivery-robots-pilot',
    'austin-personal-delivery-devices-pilot-resolution-20170810-012',
    'city-of-austin-film-production-city-permits',
    'capmetro-austin-rail-media-photography-safety-guidelines',
    'university-of-texas-at-austin-uav-and-filming-policy',
    'texas-state-capitol-grounds-spb-drone-policy',
    'texas-state-capitol-spb-production-policy',
    'q2-stadium-austin-cameras-and-drones-policy',
    'kaseya-center-miami-cameras-recording-and-drones',
    'florida-international-university-fiu-uas-drone-policy',
    'vizcaya-museum-and-gardens-miami-photography-and-filming',
    'phoenix-sky-harbor-airport-phx-drones',
    'arizona-state-university-asu-uas-policy',
    'phoenix-zoo-photography-and-video-policy',
    'dfw-international-airport-filming-and-photography-permit',
    'dart-dallas-commercial-photography-and-filming-policy',
    'ut-dallas-utdpp1128-unmanned-aircraft-systems-policy',
    'smu-dallas-drone-basic-safety-rules',
    'american-airlines-center-dallas-cameras-and-recording',
    'perot-museum-dallas-cameras-and-drones-policy',
    'fort-worth-zoo-photography-and-video-policy',
    'university-of-houston-system-uas-drone-policy',
    'national-university-of-singapore-nus-filming-and-photography',
    'intuit-dome-inglewood-camera-and-video-policy',
    'griffith-observatory-los-angeles-photography-and-drones',
    'los-angeles-county-parks-drones-prohibited',
  ];
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-24', id);
  }
  const dc = E.find((x) => x.id === 'district-of-columbia-sidewalks-state-delivery-robot-law');
  assert.strictEqual(dc.effective_or_reported_date, '2026-12-05');
  const nc = E.find((x) => x.id === 'north-carolina-sidewalks-state-delivery-robot-law');
  assert.strictEqual(nc.effective_or_reported_date, '2026-12-01');
  assert.strictEqual(E.find((x) => x.id === 'texas-state-capitol-grounds-spb-drone-policy').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'singapore-lta-autonomous-mobile-robots-public-paths').rules.robots, 'restricted');
});

test('seed: phase 40 Tier 2 hardware-city sprint batch 2 (Tokyo, Los Angeles, Phoenix, Austin, Dallas-Fort Worth, Miami, Singapore)', () => {
  const ids = [
    'tokyo-haneda-airport-terminals-photography-and-filming',
    'narita-international-airport-photography-and-filming-rules',
    'shinjuku-gyoen-national-garden-tokyo-drones-and-photography',
    'national-museum-of-western-art-tokyo-photography-rules',
    'edo-tokyo-museum-photography-rules',
    'imperial-palace-east-gardens-tokyo-photography-and-filming-rules',
    'hama-rikyu-gardens-tokyo-drones-and-photography-rules',
    'teamlab-borderless-azabudai-hills-tokyo-photography-rules',
    'tokyo-tower-commercial-filming-and-live-streaming',
    'tokyo-metropolitan-art-museum-exhibition-room-photography',
    'los-angeles-international-airport-lax-film-office-filming-and-photography',
    'hollywood-burbank-airport-bur-filming-public-areas',
    'long-beach-airport-lgb-commercial-filming-protocol',
    'la-metro-los-angeles-photography-and-filming-guidelines',
    'ucla-los-angeles-drone-procedures',
    'usc-los-angeles-unmanned-aerial-systems-drone-policy',
    'los-angeles-county-superior-court-cameras-and-recording-general-order',
    'hollywood-bowl-los-angeles-cameras-recording-and-drones',
    'walt-disney-concert-hall-los-angeles-photography-and-recording',
    'moca-los-angeles-photography-and-video-rules',
    'phoenix-art-museum-photography-and-videography-guidelines',
    'desert-botanical-garden-phoenix-photo-and-video-shoots',
    'bullock-texas-state-history-museum-austin-photo-and-video-policy',
    'lbj-presidential-library-austin-photography-and-video',
    'blanton-museum-of-art-austin-photography-and-video-guidelines',
    'circuit-of-the-americas-austin-cameras-and-drones',
    'dallas-museum-of-art-visitor-photography-guidelines',
    'amon-carter-museum-fort-worth-photo-and-video-policy',
    'dallas-arboretum-and-botanical-garden-drones-and-photography',
    'dallas-zoo-drones-and-commercial-photography',
    'frost-science-museum-miami-photography-and-videography',
    'historymiami-museum-miami-visitor-photography-video-and-drones',
    'fairchild-tropical-botanic-garden-miami-filming-and-photography',
    'miami-international-airport-mia-film-and-photo-permit',
    'singapore-public-transport-photography-and-videography-guidelines-lta',
    'singapore-nparks-drone-flying-parks-and-nature-reserves',
    'national-museum-of-singapore-filming-and-photography-rules',
    'mandai-wildlife-reserve-singapore-drones-and-flash-photography',
    'marina-bay-singapore-ura-commercial-filming-and-photography-permit',
    'esplanade-theatres-on-the-bay-singapore-photography-and-recording',
  ];
  assert.strictEqual(ids.length, 40);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-24', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[\u2014\u2013]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
  }
  assert.strictEqual(E.find((x) => x.id === 'usc-los-angeles-unmanned-aerial-systems-drone-policy').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'singapore-nparks-drone-flying-parks-and-nature-reserves').rules.drones, 'restricted');
});

test('seed: phase 41 Tier 2 hardware-city sprint batch 3 (Phoenix, Austin, Dallas-Fort Worth, Miami, Tokyo)', () => {
  const ids = [
    'musical-instrument-museum-phoenix-photography-and-recording-rules',
    'taliesin-west-scottsdale-photography-and-videography-rules',
    'arizona-science-center-phoenix-photography-and-videography-guidelines',
    'maricopa-county-superior-court-phoenix-filming-empty-courtrooms',
    'scottsdale-parks-and-preserve-drone-rules',
    'city-of-scottsdale-commercial-filming-permit',
    'city-of-tempe-parks-hobbyist-drone-restrictions',
    'city-of-mesa-parks-drone-designated-areas',
    'arizona-state-university-commercial-filming-and-photography-approval',
    'phoenix-theatre-company-photography-and-recording-during-performances',
    'travis-county-civil-and-family-courts-austin-recording-and-photographing',
    'moody-center-austin-cameras-and-recording-equipment-prohibited',
    'austin-public-library-filming-and-professional-photography-requests',
    'zilker-botanical-garden-austin-photography-session-fee-and-filming-permits',
    'austin-bergstrom-international-airport-commercial-filming-rules',
    'austin-convention-center-drone-and-uav-operations-at-events',
    'dallas-love-field-airport-commercial-filming-and-photography-permit',
    'fort-worth-botanic-garden-photography-passes-and-drones',
    'nasher-sculpture-center-dallas-photoshoots-and-drones',
    'att-stadium-arlington-camera-restrictions-and-drone-prohibition',
    'modern-art-museum-of-fort-worth-photography-policies',
    'globe-life-field-arlington-camera-equipment-and-drones-prohibited',
    'portmiami-commercial-filming-and-photography-permit',
    'miami-dade-transit-metrorail-filming-and-photography-permit-rules',
    'perez-art-museum-miami-visitor-photography-and-video-rules',
    'miami-dade-college-unmanned-aircraft-systems-drone-policy',
    'zoo-miami-personal-photography-and-commercial-filming-permits',
    'lowe-art-museum-university-of-miami-gallery-photography-rules',
    'jr-east-stations-and-trains-photography-and-recording-manners',
    'mori-art-museum-roppongi-tokyo-gallery-photography-rules',
    'national-art-center-tokyo-photography-tripods-and-drones',
    'sumida-hokusai-museum-tokyo-photography-permitted-areas',
    'tokyo-photographic-art-museum-exhibition-room-photography-rules',
    'shibuya-city-parks-tokyo-commercial-filming-permission',
    'kyu-furukawa-gardens-tokyo-photography-rules',
  ];
  assert.strictEqual(ids.length, 35);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-24', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[\u2014\u2013]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
  }
  assert.strictEqual(E.find((x) => x.id === 'phoenix-theatre-company-photography-and-recording-during-performances').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'fort-worth-botanic-garden-photography-passes-and-drones').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'national-art-center-tokyo-photography-tripods-and-drones').rules.drones, 'prohibited');
  assert.ok(E.length >= 1009, 'total ' + E.length);
});

test('seed: phase 42 Tier 2 hardware-city sprint batch 4 (Singapore, Tokyo, Los Angeles, Austin, Phoenix, Dallas-Fort Worth, Miami)', () => {
  const ids = [
    'parliament-house-singapore-photography-not-allowed',
    'singapore-botanic-gardens-drones-and-model-aircraft-not-allowed',
    'changi-airport-singapore-filming-and-photography-permits',
    'national-stadium-singapore-photography-and-videography-conditions-of-entry',
    'sengkang-general-hospital-singapore-photography-and-recording-of-patients-or-staff',
    'jurong-community-hospital-singapore-ward-photography-and-video-recording-prohibited',
    'sentosa-singapore-filming-and-commercial-photography-prior-approval',
    'ntu-library-singapore-filming-photoshoots-and-audio-recording-permit',
    'peranakan-museum-singapore-photography-and-filming-rules',
    'singapore-art-museum-photography-and-filming-guidelines',
    'singapore-nparks-parks-and-nature-reserves-filming-and-commercial-photography-permit',
    'tokyo-metro-stations-and-trains-personal-photography-rules',
    'toei-transportation-tokyo-station-and-vehicle-filming-permission',
    'tokyo-metropolitan-teien-art-museum-no-photography-in-galleries',
    'tokyo-metropolitan-police-remote-operated-small-vehicle-delivery-robot-notification',
    'tokyo-metropolitan-hospitals-location-filming-permission',
    'bmo-stadium-los-angeles-camera-and-video-recording-policy',
    'grammy-museum-los-angeles-photography-and-recording-rules',
    'cal-state-la-los-angeles-unmanned-aerial-systems-drone-guidelines',
    'los-angeles-county-health-services-hospitals-media-and-filming-rules',
    'austin-municipal-court-courtroom-photographs-and-recordings-prohibited',
    'texas-performing-arts-austin-photo-and-video-policy',
    'harry-ransom-center-austin-camera-use-policy',
    'state-farm-stadium-glendale-prohibited-cameras-and-drones',
    'phoenix-childrens-hospital-visitor-photography-and-recording-prohibited',
    'city-of-dallas-commercial-filming-permit-public-property',
    'university-of-north-texas-denton-unmanned-aircraft-system-policy',
    'klyde-warren-park-dallas-drone-use-and-commercial-filming-permits',
    'fort-worth-stockyards-commercial-photography-and-filming-permission',
    'ariat-arena-fort-worth-camera-recording-and-drone-rules',
    'frost-art-museum-fiu-miami-visitor-photography-and-video-rules',
    'miami-beach-botanical-garden-photo-shoots-and-commercial-filming',
    'uhealth-miller-school-miami-filming-and-photography-prior-approval',
  ];
  assert.strictEqual(ids.length, 33);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-25', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[\u2014\u2013]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
  }
  assert.strictEqual(E.find((x) => x.id === 'parliament-house-singapore-photography-not-allowed').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'tokyo-metropolitan-police-remote-operated-small-vehicle-delivery-robot-notification').rules.robots, 'restricted');
  assert.strictEqual(E.find((x) => x.id === 'singapore-botanic-gardens-drones-and-model-aircraft-not-allowed').rules.drones, 'prohibited');
  assert.ok(E.length >= 1042, 'total ' + E.length);
});

test('seed: phase 43 Tier 2 hardware-city sprint batch 5 (Austin, Phoenix, Dallas-Fort Worth, Miami, Los Angeles, Singapore, Tokyo)', () => {
  const ids = [
    'long-center-austin-photography-and-recording-devices-restricted',
    'lady-bird-johnson-wildflower-center-austin-photo-video-and-drone-policies',
    'acl-live-moody-theater-austin-cameras-recording-devices-and-drones-prohibited',
    'st-davids-healthcare-austin-media-interviews-photos-and-video-approval',
    'contemporary-austin-laguna-gloria-photoshoot-bookings-and-commercial-approval',
    'valley-metro-phoenix-filming-and-photography-guidelines',
    'heard-museum-phoenix-photography-and-filming-policy',
    'phoenix-sky-harbor-airport-phx-commercial-and-media-filming-permit',
    'global-credit-union-arena-phoenix-camera-policy',
    'mesa-arts-center-professional-cameras-and-recording-devices-theater-policy',
    'phoenix-convention-center-filming-and-commercial-photography-authorization',
    'dallas-medical-center-farmers-branch-visitors-refrain-from-photographs-or-videos',
    'baylor-scott-white-health-dallas-media-interviews-and-photographs-approval',
    'texas-motor-speedway-drones-prohibited-and-camera-policy',
    'sixth-floor-museum-dealey-plaza-dallas-filming-photography-and-drone-rules',
    'frontiers-of-flight-museum-dallas-photography-and-videography-approval',
    'texas-christian-university-fort-worth-filming-drones-and-photography-policy',
    'trinity-metro-fort-worth-commercial-filming-advance-approval',
    'dallas-county-civil-courts-recording-and-broadcasting-rules',
    'baptist-health-south-florida-miami-recording-devices-including-glasses-prohibited',
    'adrienne-arsht-center-miami-photography-filming-and-recording-prohibited',
    'kia-forum-inglewood-camera-and-recording-policy',
    'kk-womens-and-childrens-hospital-singapore-unauthorised-photography-and-recording-prohibited',
    'national-university-hospital-singapore-photography-and-video-recording-prohibited',
    'singapore-indoor-stadium-photography-recording-and-drone-conditions-of-entry',
    'tokyo-district-court-photography-and-recording-not-allowed-on-premises',
    'tokyo-d-tower-hospital-photography-and-recording-without-permission-prohibited',
  ];
  assert.strictEqual(ids.length, 27);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-26', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[\u2014\u2013]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
  }
  assert.strictEqual(E.find((x) => x.id === 'baptist-health-south-florida-miami-recording-devices-including-glasses-prohibited').rules.camera_glasses, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'tokyo-district-court-photography-and-recording-not-allowed-on-premises').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'texas-motor-speedway-drones-prohibited-and-camera-policy').rules.drones, 'prohibited');
  assert.ok(E.length >= 1069, 'total ' + E.length);
});

test('seed: phase 44 London and NYC sidewalk/micromobility rules plus London, NYC and SF Bay Area venues (sprint batch 6)', () => {
  const ids = [
    'transport-for-london-tfl-e-scooters-powered-transporters-pavements-sidewalks',
    'lambeth-london-rental-e-scooters-pavement-riding-offence-sidewalks',
    'city-of-london-rental-e-scooters-illegal-on-pavement-sidewalks',
    'richmond-upon-thames-london-rental-e-scooters-not-on-pavements-sidewalks',
    'new-york-city-sidewalks-bicycle-and-e-bike-riding-not-permitted-nyc-dot',
    'new-york-city-sidewalks-e-scooter-riders-may-not-ride-on-sidewalk',
    'new-york-city-parks-electric-micromobility-pilot-e-bikes-and-e-scooters',
    'new-york-city-autonomous-vehicle-testing-permit-program-nyc-dot',
    'national-portrait-gallery-london-personal-photography-tripods-and-flash-prohibited',
    'british-library-reading-rooms-london-self-service-photography-no-audio-or-video-recording',
    'national-theatre-london-personal-photos-unauthorised-commercial-filming-prohibited',
    'design-museum-london-personal-photography-no-flash-tripods-or-selfie-sticks',
    'wallace-collection-london-personal-photography-drones-and-equipment-not-permitted',
    'wellcome-collection-london-personal-photography-professional-filming-by-arrangement',
    'courtauld-gallery-london-personal-photos-and-videos-no-flash-or-selfie-sticks',
    'sadlers-wells-london-no-cameras-phones-or-recording-equipment-in-auditorium',
    'the-old-vic-london-photos-and-filming-not-allowed-during-performance',
    'english-national-opera-london-coliseum-do-not-photograph-or-record-performance',
    'barbican-centre-london-photographs-and-recording-devices-prohibited-during-performances',
    'the-high-line-new-york-city-film-and-photo-shoots-approval-drones-not-permitted',
    'new-york-public-library-handheld-cameras-personal-photos-flash-and-tripods-prohibited',
    'frick-collection-new-york-city-no-photography-in-galleries-no-videography',
    'intrepid-museum-new-york-city-personal-pictures-recording-devices-approval-drones-prohibited',
    'bronx-zoo-new-york-city-personal-photography-commercial-filming-permission',
    'new-york-botanical-garden-bronx-photography-rules-and-drone-use-prohibited',
    'radio-city-music-hall-new-york-city-photos-videos-recording-devices-and-drones-prohibited',
    'brooklyn-botanic-garden-new-york-city-personal-photography-permits-drones-not-permitted',
    'brooklyn-academy-of-music-bam-photography-and-personal-recording-devices-prohibited',
    'new-museum-new-york-city-personal-photography-and-video-permitted-drones-not-allowed',
    'little-island-new-york-city-personal-photos-allowed-commercial-shoots-and-drones-prohibited',
    'computer-history-museum-mountain-view-personal-photography-professional-cameras-prohibited',
    'oakland-museum-of-california-personal-photography-no-tripods-selfie-sticks-or-drones',
    'moscone-center-san-francisco-permission-required-for-filming',
    'stanford-university-campus-filming-photography-livestreaming-and-recording-restricted',
    'sfjazz-center-san-francisco-no-cameras-or-photography-allowed',
    'oakland-zoo-drones-and-flying-objects-not-allowed',
    'san-jose-museum-of-art-personal-non-flash-photography-professional-filming-approval',
    'bampfa-uc-berkeley-photos-and-short-videos-no-flash-no-recording-in-theater',
    'gardens-of-golden-gate-park-san-francisco-photography-permits-and-tripod-rules',
    'cooper-hewitt-smithsonian-design-museum-new-york-city-photography-no-tripods-selfie-sticks',
    'san-francisco-ballet-war-memorial-opera-house-photographs-and-recordings-forbidden',
    'cantor-arts-center-stanford-personal-non-flash-photography-no-videography-or-photo-shoots',
  ];
  assert.strictEqual(ids.length, 42);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-26', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[\u2014\u2013]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  const pilot = E.find((x) => x.id === 'new-york-city-parks-electric-micromobility-pilot-e-bikes-and-e-scooters');
  assert.strictEqual(pilot.expires, '2026-12-31');
  assert.strictEqual(E.find((x) => x.id === 'sadlers-wells-london-no-cameras-phones-or-recording-equipment-in-auditorium').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'intrepid-museum-new-york-city-personal-pictures-recording-devices-approval-drones-prohibited').rules.drones, 'prohibited');
  assert.ok(E.length >= 1111, 'total ' + E.length);
});

test('seed: phase 45 corridor batch, SF Bay Area transit, hospitals and stadiums, London courts, hospitals, stadium and borough drone rules, NYC arenas (daily batch 2026-12-27)', () => {
  const ids = [
    'vta-santa-clara-valley-transportation-authority-filming-photography-license',
    'samtrans-san-mateo-county-transit-district-film-permit-buses-caltrain',
    'smart-sonoma-marin-area-rail-transit-permission-required-filming-photography',
    'santa-clara-valley-healthcare-scvmc-oconnor-st-louise-patient-visitor-photography-recording',
    'california-memorial-stadium-berkeley-cameras-video-cameras-prohibited',
    'stanford-athletics-facilities-stanford-stadium-video-cameras-long-lenses-drones-prohibited',
    'excite-ballpark-san-jose-giants-cameras-lenses-tripods-permission',
    'royal-courts-of-justice-london-photography-live-streaming-filming-prohibited',
    'rolls-building-london-courts-photography-live-streaming-filming-prohibited',
    'city-hall-greater-london-authority-photography-filming-admissions-policy',
    'london-stadium-queen-elizabeth-olympic-park-camera-equipment-and-drones',
    'royal-marsden-london-recording-filming-and-photography-guidance',
    'whittington-health-london-filming-and-photography-live-broadcast-consent',
    'evelina-london-childrens-hospital-filming-and-photography',
    'ealing-council-london-parks-drones-ranger-discretion',
    'hillingdon-council-london-drone-policy-parks-open-spaces-zero-tolerance',
    'tower-hamlets-london-parks-rules-drones-model-aircraft-not-permitted',
    'wandsworth-london-drone-filming-guidelines-battersea-park',
    'richmond-upon-thames-london-pspo-2026-drones-power-driven-model-aircraft',
    'queen-elizabeth-olympic-park-london-drone-use-policy-2026',
    'ubs-arena-belmont-park-elmont-professional-cameras-recording-devices-drones-prohibited',
    'usta-billie-jean-king-national-tennis-center-us-open-cameras-recording-drones-prohibited',
  ];
  assert.strictEqual(ids.length, 22);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-27', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  assert.strictEqual(E.find((x) => x.id === 'royal-courts-of-justice-london-photography-live-streaming-filming-prohibited').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'richmond-upon-thames-london-pspo-2026-drones-power-driven-model-aircraft').expires, '2029-09-21');
  assert.strictEqual(E.find((x) => x.id === 'ubs-arena-belmont-park-elmont-professional-cameras-recording-devices-drones-prohibited').rules.drones, 'prohibited');
  assert.ok(E.length >= 1133, 'total ' + E.length);
});

test('seed: phase 46 corridor batch, SF Bay Area airports, parks and watershed drone rules and university, London borough park drone rules, museums, stadiums, hospitals and airport filming, NYC parks, museums, arena and city buildings (daily batch 2026-12-28)', () => {
  const ids = [
    'san-jose-mineta-international-airport-sjc-commercial-film-video-photography-policy',
    'midpeninsula-regional-open-space-district-preserves-drones-not-permitted-filming-permits',
    'east-bay-municipal-utility-district-ebmud-watershed-lands-drones-remote-controlled-devices-prohibited',
    'san-mateo-county-parks-drones-self-propelled-model-vehicles-prohibited',
    'san-carlos-and-half-moon-bay-airports-san-mateo-county-drone-notification-within-5-miles',
    'cal-state-east-bay-hayward-drone-use-prohibited-without-approved-flight-operations-plan',
    'hackney-council-london-parks-recreational-drones-not-permitted',
    'royal-borough-of-greenwich-london-parks-open-spaces-drones-not-allowed',
    'brent-council-london-parks-flying-drones-model-aircraft-not-permitted-unless-permitted',
    'royal-museums-greenwich-national-maritime-museum-cutty-sark-drones-commercial-photography-not-allowed',
    'somerset-house-london-personal-photography-except-kings-barge-house-filming-may-be-stopped',
    'selhurst-park-crystal-palace-london-ground-regulations-recording-personal-use-only',
    'kia-oval-london-ground-regulations-cameras-recording-match-details-accreditation',
    'st-georges-university-hospitals-london-no-photography-or-filming-without-prior-agreement',
    'homerton-healthcare-london-recording-your-care-do-not-record-other-patients',
    'london-city-airport-lcy-commercial-filming-photography-prior-approval',
    'heathrow-airport-filming-permits-non-news-commercial-filming-photography',
    'governors-island-new-york-city-drones-prohibited-items',
    'new-york-historical-manhattan-personal-photos-flash-tripods-prohibited-recording-prohibited',
    'museum-of-the-city-of-new-york-personal-still-photography-tripods-selfie-sticks-flash-not-permitted',
    'forest-hills-stadium-queens-detachable-lens-cameras-recording-equipment-drones-not-allowed',
    'new-york-transit-museum-brooklyn-personal-handheld-photos-no-tripods-selfie-sticks-drones',
    'moma-ps1-long-island-city-tripods-professional-video-approval-drones-prohibited',
    'nyc-dcas-municipal-building-borough-halls-courts-filming-photography-approval-required',
  ];
  assert.strictEqual(ids.length, 24);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-28', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  assert.strictEqual(E.find((x) => x.id === 'midpeninsula-regional-open-space-district-preserves-drones-not-permitted-filming-permits').rules.drones, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'st-georges-university-hospitals-london-no-photography-or-filming-without-prior-agreement').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'forest-hills-stadium-queens-detachable-lens-cameras-recording-equipment-drones-not-allowed').rules.drones, 'prohibited');
  assert.ok(E.length >= 1157, 'total ' + E.length);
});

test('seed: phase 47 corridor batch, SF Bay Area courts, colleges and transit, London railways, airport and river drones, NYC hospitals, colleges and transit (daily batch 2026-12-29)', () => {
  const ids = [
    'cow-palace-daly-city-arena-professional-photography-detachable-lenses-drones',
    'saint-marys-college-of-california-moraga-commercial-filming-drones',
    'san-francisco-permit-center-recording-policy-wearable-cameras',
    'salesforce-transit-center-san-francisco-film-permit-required',
    'marin-county-superior-court-courtroom-hallway-recording-approval',
    'san-mateo-county-superior-court-recording-permission-media-requests',
    'college-of-san-mateo-filming-permission-insurance',
    'san-francisco-state-university-sfsu-drone-flight-proposal',
    'livermore-municipal-airport-commercial-filming-request-fees',
    'london-biggin-hill-airport-drone-flight-restricted-zone',
    'st-pancras-international-london-professional-photography-filming-application',
    'south-western-railway-london-commercial-filming-requests',
    'gatwick-express-london-trains-stations-filming-permission',
    'c2c-railway-london-fenchurch-street-filming-insurance-off-peak',
    'university-of-east-london-campus-drones-express-permission',
    'city-of-london-corporation-guildhall-old-bailey-mansion-house-filming',
    'port-of-london-authority-tidal-thames-drone-operations',
    'mount-sinai-health-system-new-york-city-media-professional-recording-authorization',
    'maimonides-medical-center-brooklyn-patient-visitor-photography-recording',
    'united-nations-headquarters-new-york-city-visitor-photography-video-recording',
    'roosevelt-island-tram-new-york-city-filming-weekdays-only',
    'brooklyn-bankruptcy-court-recording-photographing-prohibited',
    'fashion-institute-of-technology-new-york-city-recording-approval',
    'borough-of-manhattan-community-college-bmcc-new-york-city-filming-permits',
    'port-authority-bus-terminal-new-york-city-extended-photography-filming',
  ];
  assert.strictEqual(ids.length, 25);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-29', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  assert.strictEqual(E.find((x) => x.id === 'london-biggin-hill-airport-drone-flight-restricted-zone').rules.drones, 'restricted');
  assert.strictEqual(E.find((x) => x.id === 'san-francisco-permit-center-recording-policy-wearable-cameras').rules.camera_glasses, 'restricted');
  assert.strictEqual(E.find((x) => x.id === 'brooklyn-bankruptcy-court-recording-photographing-prohibited').rules.recording, 'prohibited');
  assert.ok(E.length >= 1182, 'total ' + E.length);
});

test('seed: phase 48 corridor batch, SF Bay Area hospitals, courts and university, London railways and universities, NYC hospitals, colleges and transit (daily batch 2026-12-30)', () => {
  const ids = [
    'san-mateo-medical-center-visitor-recording-private-areas',
    'marinhealth-medical-center-greenbrae-patient-consent-recordings-filming',
    'stanford-medicine-hospital-clinics-palo-alto-media-filming-photography',
    'sonoma-county-superior-court-santa-rosa-cameras-recording',
    'solano-county-superior-court-fairfield-photography-recording-court-order',
    'sonoma-state-university-rohnert-park-drone-prior-campus-approval',
    'chiltern-railways-london-marylebone-station-photography',
    'thameslink-railway-london-filming-advance-permission',
    'greater-anglia-railway-london-liverpool-street-filming-permission',
    'southeastern-railway-london-filming-requests-currently-not-accepted',
    'soas-university-of-london-library-photography-filming',
    'birkbeck-university-of-london-recording-teaching-sessions',
    'university-of-greenwich-london-libraries-filming-permission',
    'royal-academy-of-music-london-performance-venues-recording',
    'va-new-york-harbor-health-care-visitation-policy-cameras',
    'va-bronx-health-care-visitation-policy-cameras',
    'queens-college-new-york-city-classroom-photography-recording',
    'pratt-institute-brooklyn-libraries-filming-permission',
    'juilliard-school-new-york-city-outside-parties-photography-recording',
    'kingsborough-community-college-brooklyn-film-productions-drones',
    'laguardia-community-college-queens-photography-video-guidelines',
    'grand-central-terminal-new-york-city-film-photography-permit',
  ];
  assert.strictEqual(ids.length, 22);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-30', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  assert.strictEqual(E.find((x) => x.id === 'juilliard-school-new-york-city-outside-parties-photography-recording').rules.recording, 'prohibited');
  assert.strictEqual(E.find((x) => x.id === 'kingsborough-community-college-brooklyn-film-productions-drones').rules.drones, 'restricted');
  assert.ok(E.length >= 1204, 'total ' + E.length);
});

test('seed: phase 49 corridor batch, SF Bay Area TFR, parks and venues, London hospitals, heliport and universities, NYC libraries, colleges, parks and stadium (daily batch 2026-12-31)', () => {
  const ids = [
    'san-francisco-bay-sausalito-drone-tfr-fdc-6-5496',
    'santa-clara-county-parks-drones-commercial-photography-permits',
    'marin-county-open-space-district-drones-prohibited',
    'sonoma-county-regional-parks-drones-commercial-photography',
    'palo-alto-open-space-parks-photography-film-drones',
    'skyline-college-san-bruno-drones-prohibited',
    'san-francisco-law-library-photography-filming',
    'filoli-woodside-photography-drones',
    'san-jose-city-film-permits-public-property',
    'east-london-nhs-foundation-trust-filming-recording-prohibited',
    'london-north-west-university-healthcare-nhs-media-filming-permission',
    'london-heliport-battersea-drone-flight-restricted-zone',
    'excel-london-filming-photography-permits',
    'canary-wharf-estate-london-filming-photography-permits',
    'goldsmiths-university-london-student-recording-teaching',
    'university-of-westminster-london-student-class-recording-consent',
    'brooklyn-college-library-new-york-city-filming-photography',
    'hunter-college-new-york-city-film-media-student-filming',
    'bronx-community-college-library-new-york-city-photography-filming',
    'brooklyn-public-library-new-york-city-photography-filming',
    'battery-park-city-parks-new-york-city-commercial-filming-permits',
    'randalls-island-park-new-york-city-film-photo-permits',
    'brooklyn-cyclones-maimonides-park-stadium-cameras',
  ];
  assert.strictEqual(ids.length, 23);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2026-12-31', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  const tfr = E.find((x) => x.id === 'san-francisco-bay-sausalito-drone-tfr-fdc-6-5496');
  assert.strictEqual(tfr.rules.drones, 'prohibited');
  assert.strictEqual(tfr.temporary, true);
  assert.strictEqual(tfr.expires, '2027-01-01');
  assert.ok(E.length >= 1227, 'total ' + E.length);
});

test('seed: phase 50 corridor batch, SF Bay Area courts, parks and e-scooters, London airports, stadiums, hospitals and railways, NYC parks, hospitals and venues (daily batch 2027-01-01)', () => {
  const ids = [
    'napa-county-superior-court-smart-glasses-recording',
    'contra-costa-county-superior-court-filming-photography-recording',
    'fremont-ca-city-parks-drones-prohibited',
    'eugene-oneill-national-historic-site-danville-drones-prohibited',
    'john-muir-national-historic-site-martinez-drones-filming',
    'oakland-seaport-port-of-oakland-drones-written-permission',
    'berkeley-ca-shared-e-scooters-sidewalk-riding-prohibited',
    'san-francisco-sfmta-electric-scooters-sidewalk-riding-illegal',
    'fulham-fc-craven-cottage-london-drones-cameras-prohibited',
    'brentford-fc-gtech-community-stadium-london-drones-prohibited',
    'charlton-athletic-the-valley-london-drones-prohibited',
    'nelft-nhs-foundation-trust-london-media-filming-requests',
    'croydon-health-services-nhs-london-photography-recording-consent',
    'raf-northolt-london-drone-flight-restriction-zone',
    'westminster-city-council-london-drone-filming-applications',
    'avanti-west-coast-london-euston-train-photography',
    'world-trade-center-new-york-city-film-photo-permits',
    'hospital-for-special-surgery-hss-new-york-city-photos-videos',
    'gateway-national-recreation-area-new-york-city-drones-prohibited',
    'pace-university-new-york-city-video-audio-recording-authorization',
    'richmond-university-medical-center-staten-island-media-photography',
    'staten-island-zoo-new-york-city-professional-photography-filming',
    'bryant-park-new-york-city-film-photography-permits',
  ];
  assert.strictEqual(ids.length, 23);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2027-01-01', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  assert.strictEqual(E.find((x) => x.id === 'napa-county-superior-court-smart-glasses-recording').rules.camera_glasses, 'restricted');
  assert.ok(E.length >= 1250, 'total ' + E.length);
});

test('seed: phase 51 corridor batch, SF Bay Area parks, libraries and colleges, London parks, markets and landmarks, NYC parks, cultural venues and public housing (daily batch 2027-01-02)', () => {
  const ids = [
    'marin-water-mt-tam-watershed-commercial-filming-photography-permits',
    'oakland-public-library-photography-filming-recording-policy',
    'napa-valley-college-uav-drones-college-grounds',
    'san-mateo-county-unincorporated-right-of-way-filming-encroachment-permit',
    'san-mateo-county-parks-commercial-film-photo-shoot-permit',
    'san-rafael-ca-filming-event-permits-business-license',
    'alameda-ca-commercial-filming-still-photography-public-right-of-way',
    'lambeth-council-london-professional-filming-photography-licensing',
    'camden-council-london-parks-filming-professional-photography-permission',
    'borough-market-london-filming-photography-policy',
    'camden-market-london-professional-filming-photography-licensed',
    'tower-bridge-london-public-drones-prohibited',
    'southwark-cathedral-london-photography-services-commercial',
    'lincolns-inn-london-filming-photography-permission',
    'brunel-university-london-library-filming-photography',
    'chelsea-westminster-hospital-london-media-filming-authorization',
    'nycha-new-york-city-filming-photography-prior-permission',
    'wave-hill-bronx-photo-film-shoots',
    'queens-botanical-garden-professional-photography-videography',
    'trinity-church-wall-street-new-york-city-photography-film-policy',
    'new-york-city-bar-association-photography-policy',
    'bronx-museum-new-york-city-gallery-photography',
    'prospect-park-brooklyn-film-photo-shoot-permits',
    'snug-harbor-staten-island-special-occasion-photography-drones',
  ];
  assert.strictEqual(ids.length, 24);
  for (const id of ids) {
    const e = E.find((x) => x.id === id);
    assert.ok(e, id);
    assert.strictEqual(e.source.type, 'official', id);
    assert.strictEqual(e.retrieved, '2027-01-02', id);
    assert.ok(e.location.lat !== null && e.location.lng !== null, id + ' coordinates');
    assert.ok(!/[—–]/.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' em dash');
    assert.ok(!/crypto|token|web3|airdrop|fundraising/i.test(e.summary + e.name + (e.lifecycle_note || '')), id + ' banned word');
  }
  assert.strictEqual(E.find((x) => x.id === 'tower-bridge-london-public-drones-prohibited').rules.drones, 'restricted');
  assert.ok(E.length >= 1274, 'total ' + E.length);
});
