'use strict';

// Soft, minimal, low-contrast illustrated SVG scenes for place types.
// Designed for a calm light aesthetic: gentle gradients + fine architectural/landscape line art
// that sit quietly behind or beside the place card without competing with typography.

const SCENE_NAMES = [
  'park',
  'airport',
  'stadium',
  'museum',
  'beach',
  'street',
  'landmark',
  'worship',
  'campus',
  'transit',
  'government',
  'health',
  'nature',
  'generic'
];

const SCENE_LABELS = {
  park: 'Park',
  airport: 'Airport & airspace',
  stadium: 'Stadium & arena',
  museum: 'Museum & gallery',
  beach: 'Beach & coast',
  street: 'City street & civic area',
  landmark: 'Landmark & heritage',
  worship: 'Religious & sacred site',
  campus: 'Campus & school',
  transit: 'Transit station',
  government: 'Court & government',
  health: 'Civic & health facility',
  nature: 'National park & nature',
  generic: 'General place'
};

const KIND_MAP = {
  airport: 'airport',
  airspace: 'airport',
  museum: 'museum',
  stadium: 'stadium',
  place_of_worship: 'worship',
  university: 'campus',
  school: 'campus',
  exam: 'campus',
  childcare: 'campus',
  transit: 'transit',
  court: 'government',
  government: 'government',
  legislature: 'government',
  military: 'government',
  monument: 'landmark',
  heritage: 'landmark',
  theme_park: 'landmark',
  street: 'street',
  jurisdiction: 'street',
  local_government: 'street',
  hospital: 'health',
  pool: 'health',
  gym: 'health',
  cruise: 'beach'
};

function sceneFor(entry) {
  const kind = String((entry && entry.kind) || '').toLowerCase().trim();
  const name = String((entry && entry.name) || '').toLowerCase();

  // Distinguish national parks / nature reserves / beaches inside "park"
  if (kind === 'park') {
    if (/\b(beach|coast|bay|harbour|harbor|pier|waterfront|seashore|island|marine)\b/.test(name)) return 'beach';
    if (/\b(national park|nature reserve|forest|wilderness|canyon|mountain|volcano|glacier|wildlife|conservation|state park)\b/.test(name)) return 'nature';
    return 'park';
  }

  if (KIND_MAP[kind]) {
    // Refine jurisdiction/venue names that are clearly beaches or national parks
    if (kind === 'jurisdiction' && /\b(national park|nature|forest|marine)\b/.test(name)) return 'nature';
    return KIND_MAP[kind];
  }

  // Smart refinement for broad kinds ("venue", "event", "casino")
  if (kind === 'venue' || kind === 'event') {
    if (/\b(stadium|arena|ballpark|field|parkway|coliseum|speedway|dome|racecourse|court complex)\b/.test(name)) return 'stadium';
    if (/\b(museum|gallery|art center|art centre|exhibition|library|archive)\b/.test(name)) return 'museum';
    if (/\b(beach|pier|harbour|harbor|marina|boardwalk|waterfront|coast)\b/.test(name)) return 'beach';
    if (/\b(airport|heliport|airfield|terminal)\b/.test(name)) return 'airport';
    if (/\b(park|garden|botanical|arboretum|zoo|aquarium)\b/.test(name)) return 'park';
    if (/\b(station|subway|metro|rail|tram|ferry|port)\b/.test(name)) return 'transit';
    if (/\b(cathedral|church|temple|mosque|shrine|abbey|synagogue|chapel|basilica)\b/.test(name)) return 'worship';
    if (/\b(university|college|school|campus|academy)\b/.test(name)) return 'campus';
    if (/\b(palace|castle|tower|bridge|monument|memorial|theatre|theater|opera|hall|plaza|square)\b/.test(name)) return 'landmark';
    if (/\b(hospital|clinic|medical|health|pool|gym|fitness|spa|bath)\b/.test(name)) return 'health';
    if (/\b(court|courthouse|capitol|parliament|embassy|city hall|town hall|prison|detention)\b/.test(name)) return 'government';
  }

  return 'generic';
}

function sceneSvg(type) {
  const key = SCENE_NAMES.includes(type) ? type : 'generic';
  const uid = 'sc-' + key;
  const wrap = (inner) =>
    `<svg class="opr-scene-svg" viewBox="0 0 960 320" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">${inner}</svg>`;

  switch (key) {
    case 'airport':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#eef3f8"/>
            <stop offset="65%" stop-color="#f6f8fa"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <circle cx="780" cy="78" r="38" fill="#e6edf4" opacity=".8"/>
        <path d="M0 228 Q480 184 960 228 L960 320 L0 320 Z" fill="#edf1f5"/>
        <path d="M0 228 Q480 184 960 228" fill="none" stroke="#cfd8e3" stroke-width="1.5"/>
        <path d="M120 220 L120 300 M260 207 L260 300 M400 198 L400 300 M560 198 L560 300 M700 207 L700 300 M840 220 L840 300" stroke="#d9e1ea" stroke-width="1.2"/>
        <path d="M0 264 L960 264" stroke="#dde4ec" stroke-width="1" stroke-dasharray="6 8"/>
        <g transform="translate(650 112) rotate(-7)" fill="none" stroke="#9aa8b8" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" opacity=".75">
          <path d="M0 22 L76 16 Q96 15 104 22 Q96 28 76 28 L0 26 Z" fill="#e8eef4"/>
          <path d="M38 18 L18 0 L32 0 L62 17"/>
          <path d="M44 27 L26 48 L40 48 L66 28"/>
          <path d="M8 21 L0 8 L10 8 L22 20"/>
        </g>
        <path d="M68 180 L68 232 M60 180 L76 180 L73 166 L63 166 Z" fill="#e4ebf2" stroke="#bcc7d4" stroke-width="1.3"/>
      `);

    case 'park':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f0f6f1"/>
            <stop offset="70%" stop-color="#f7faf7"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <circle cx="745" cy="76" r="34" fill="#e9f0e4" opacity=".9"/>
        <path d="M0 245 Q240 198 510 232 T960 218 L960 320 L0 320 Z" fill="#e7efe8"/>
        <path d="M0 272 Q320 236 640 264 T960 250 L960 320 L0 320 Z" fill="#edf4ee"/>
        <g fill="#dde8de" stroke="#bfd0c1" stroke-width="1.3">
          <circle cx="670" cy="186" r="30"/><circle cx="705" cy="196" r="24"/><circle cx="638" cy="198" r="22"/>
          <circle cx="812" cy="178" r="34"/><circle cx="852" cy="192" r="26"/>
          <circle cx="136" cy="204" r="26"/><circle cx="168" cy="212" r="20"/>
        </g>
        <path d="M670 216 L670 246 M812 212 L812 246 M136 230 L136 254" stroke="#b9cab9" stroke-width="1.6" stroke-linecap="round"/>
        <path d="M260 320 Q430 272 560 264 T920 286" fill="none" stroke="#cfdcd0" stroke-width="1.5"/>
      `);

    case 'nature':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#edf4f2"/>
            <stop offset="70%" stop-color="#f6f9f8"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <circle cx="760" cy="72" r="30" fill="#e5eeeb"/>
        <path d="M0 245 L140 165 L270 218 L430 128 L595 212 L745 138 L900 206 L960 182 L960 320 L0 320 Z" fill="#e4eeeb"/>
        <path d="M0 260 L195 198 L360 248 L535 178 L715 244 L860 194 L960 228 L960 320 L0 320 Z" fill="#edf4f2" stroke="#c7d8d3" stroke-width="1.2"/>
        <path d="M430 128 L452 152 L436 150 L424 158 L412 148 Z" fill="#f7faf9"/>
        <path d="M745 138 L762 158 L748 156 L736 164 L728 154 Z" fill="#f7faf9"/>
        <g stroke="#b7ccc6" stroke-width="1.3" fill="none" stroke-linecap="round">
          <path d="M660 250 L668 228 L676 250 M692 254 L702 224 L712 254 M724 252 L732 232 L740 252"/>
        </g>
      `);

    case 'stadium':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#eff3f7"/>
            <stop offset="70%" stop-color="#f7f9fb"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <path d="M0 218 Q480 148 960 218 L960 320 L0 320 Z" fill="#e9eff4"/>
        <path d="M0 218 Q480 148 960 218" fill="none" stroke="#c6d2de" stroke-width="1.5"/>
        <path d="M0 240 Q480 176 960 240" fill="none" stroke="#d3dde6" stroke-width="1.2"/>
        <path d="M0 262 Q480 206 960 262" fill="none" stroke="#dce4ec" stroke-width="1.2"/>
        <path d="M120 284 Q480 240 840 284" fill="none" stroke="#bfd4c6" stroke-width="2"/>
        <g stroke="#b6c4d2" stroke-width="1.4" fill="#edf2f7">
          <line x1="760" y1="86" x2="760" y2="188"/>
          <rect x="734" y="64" width="52" height="24" rx="4"/>
          <line x1="850" y1="104" x2="850" y2="198"/>
          <rect x="828" y="84" width="44" height="20" rx="4"/>
        </g>
        <g fill="#c2cfdc">
          <circle cx="746" cy="76" r="2.5"/><circle cx="760" cy="76" r="2.5"/><circle cx="774" cy="76" r="2.5"/>
          <circle cx="840" cy="94" r="2.2"/><circle cx="850" cy="94" r="2.2"/><circle cx="860" cy="94" r="2.2"/>
        </g>
      `);

    case 'museum':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f5f3ef"/>
            <stop offset="70%" stop-color="#faf9f7"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g stroke="#d2cdc4" stroke-width="1.3" fill="none">
          <polygon points="560,126 735,76 910,126" fill="#eeebe5"/>
          <line x1="548" y1="136" x2="922" y2="136"/>
          <rect x="576" y="136" width="16" height="128" fill="#f3f0ea"/>
          <rect x="630" y="136" width="16" height="128" fill="#f3f0ea"/>
          <rect x="684" y="136" width="16" height="128" fill="#f3f0ea"/>
          <rect x="738" y="136" width="16" height="128" fill="#f3f0ea"/>
          <rect x="792" y="136" width="16" height="128" fill="#f3f0ea"/>
          <rect x="846" y="136" width="16" height="128" fill="#f3f0ea"/>
          <line x1="534" y1="264" x2="936" y2="264"/>
          <line x1="520" y1="276" x2="950" y2="276"/>
        </g>
        <path d="M680 264 A55 55 0 0 1 790 264" fill="none" stroke="#c8c2b8" stroke-width="1.3"/>
      `);

    case 'beach':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#eef5f8"/>
            <stop offset="65%" stop-color="#f6f9fb"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <circle cx="770" cy="82" r="34" fill="#f4efe2"/>
        <line x1="0" y1="192" x2="960" y2="192" stroke="#cde0ea" stroke-width="1.3"/>
        <rect x="0" y="192" width="960" height="58" fill="#e6f0f5" opacity=".75"/>
        <path d="M0 248 Q260 226 520 246 T960 236 L960 320 L0 320 Z" fill="#f3efe6"/>
        <path d="M0 248 Q260 226 520 246 T960 236" fill="none" stroke="#d9d1c3" stroke-width="1.3"/>
        <path d="M560 212 Q610 206 660 212 M690 224 Q745 218 800 224 M420 220 Q465 215 510 220" fill="none" stroke="#bed4e0" stroke-width="1.3" stroke-linecap="round"/>
      `);

    case 'street':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f1f3f6"/>
            <stop offset="70%" stop-color="#f8f9fa"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g fill="#eaedf1" stroke="#cfd5dd" stroke-width="1.2">
          <rect x="570" y="110" width="66" height="148" rx="3"/>
          <rect x="646" y="76" width="84" height="182" rx="3"/>
          <rect x="740" y="128" width="68" height="130" rx="3"/>
          <rect x="818" y="96" width="90" height="162" rx="3"/>
        </g>
        <g stroke="#d7dce3" stroke-width="1.1">
          <line x1="664" y1="100" x2="712" y2="100"/><line x1="664" y1="122" x2="712" y2="122"/><line x1="664" y1="144" x2="712" y2="144"/><line x1="664" y1="166" x2="712" y2="166"/>
          <line x1="836" y1="120" x2="890" y2="120"/><line x1="836" y1="144" x2="890" y2="144"/><line x1="836" y1="168" x2="890" y2="168"/>
        </g>
        <line x1="0" y1="258" x2="960" y2="258" stroke="#c8cfd8" stroke-width="1.4"/>
        <path d="M520 258 L410 320 M660 258 L690 320" stroke="#d5dbe3" stroke-width="1.3"/>
      `);

    case 'landmark':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f4f2f0"/>
            <stop offset="70%" stop-color="#faf9f7"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <circle cx="755" cy="94" r="44" fill="#ece7df" opacity=".8"/>
        <g fill="#ece9e4" stroke="#cbc5bc" stroke-width="1.3">
          <path d="M640 264 L640 120 L870 120 L870 264 L816 264 L816 196 A61 61 0 0 0 694 196 L694 264 Z"/>
          <rect x="628" y="106" width="254" height="14" rx="2"/>
          <line x1="640" y1="142" x2="870" y2="142"/>
        </g>
        <line x1="0" y1="264" x2="960" y2="264" stroke="#d5d0c8" stroke-width="1.4"/>
      `);

    case 'worship':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f6f3ee"/>
            <stop offset="70%" stop-color="#fbf9f6"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <circle cx="750" cy="86" r="42" fill="#f1eadf" opacity=".85"/>
        <g fill="#efeae2" stroke="#cfc6b8" stroke-width="1.3" stroke-linecap="round">
          <path d="M668 186 A82 82 0 0 1 832 186 Z"/>
          <line x1="750" y1="84" x2="750" y2="104"/>
          <rect x="652" y="186" width="196" height="78"/>
          <path d="M726 264 L726 218 A24 24 0 0 1 774 218 L774 264" fill="#faf8f5"/>
          <path d="M608 264 L608 144 L622 118 L636 144 L636 264 Z"/>
          <path d="M864 264 L864 144 L878 118 L892 144 L892 264 Z"/>
        </g>
        <line x1="0" y1="264" x2="960" y2="264" stroke="#d8d1c5" stroke-width="1.4"/>
      `);

    case 'campus':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f1f4f2"/>
            <stop offset="70%" stop-color="#f8faf9"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g fill="#eaeef0" stroke="#c8d1d6" stroke-width="1.3">
          <rect x="570" y="156" width="320" height="108" rx="3"/>
          <rect x="706" y="76" width="48" height="80" rx="2"/>
          <polygon points="700,76 730,44 760,76"/>
          <circle cx="730" cy="108" r="11" fill="#f7f9fa"/>
        </g>
        <g fill="#f7f9fa" stroke="#ced6db" stroke-width="1.2">
          <path d="M602 264 L602 208 A16 16 0 0 1 634 208 L634 264 Z"/>
          <path d="M656 264 L656 208 A16 16 0 0 1 688 208 L688 264 Z"/>
          <path d="M772 264 L772 208 A16 16 0 0 1 804 208 L804 264 Z"/>
          <path d="M826 264 L826 208 A16 16 0 0 1 858 208 L858 264 Z"/>
        </g>
        <line x1="0" y1="264" x2="960" y2="264" stroke="#cdd6d2" stroke-width="1.4"/>
      `);

    case 'transit':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#eff3f7"/>
            <stop offset="70%" stop-color="#f7f9fb"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g fill="none" stroke="#c8d3df" stroke-width="1.4">
          <path d="M520 264 A210 155 0 0 1 940 264"/>
          <path d="M565 264 A165 120 0 0 1 895 264" stroke="#d5dee8"/>
          <path d="M615 264 A115 84 0 0 1 845 264" stroke="#dfe6ee"/>
        </g>
        <line x1="0" y1="264" x2="960" y2="264" stroke="#c4cfd9" stroke-width="1.5"/>
        <path d="M688 264 L620 320 M772 264 L840 320 M718 264 L690 320 M742 264 L770 320" stroke="#cfd8e2" stroke-width="1.3"/>
      `);

    case 'government':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f1f2f5"/>
            <stop offset="70%" stop-color="#f8f9fb"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g fill="#ebedf1" stroke="#c8cdd6" stroke-width="1.3">
          <path d="M680 128 A60 54 0 0 1 800 128 Z"/>
          <line x1="740" y1="60" x2="740" y2="74"/>
          <rect x="652" y="128" width="176" height="20"/>
          <rect x="576" y="148" width="328" height="116"/>
        </g>
        <g stroke="#cfd4dd" stroke-width="1.3">
          <line x1="612" y1="158" x2="612" y2="264"/><line x1="654" y1="158" x2="654" y2="264"/>
          <line x1="696" y1="158" x2="696" y2="264"/><line x1="784" y1="158" x2="784" y2="264"/>
          <line x1="826" y1="158" x2="826" y2="264"/><line x1="868" y1="158" x2="868" y2="264"/>
        </g>
        <line x1="550" y1="264" x2="930" y2="264" stroke="#c5cbd4" stroke-width="1.5"/>
        <line x1="534" y1="276" x2="946" y2="276" stroke="#d5dae2" stroke-width="1.3"/>
      `);

    case 'health':
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#eff6f6"/>
            <stop offset="70%" stop-color="#f7fbfb"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g fill="#e8f1f1" stroke="#c3d7d7" stroke-width="1.3">
          <rect x="580" y="118" width="290" height="146" rx="14"/>
          <rect x="616" y="150" width="54" height="36" rx="6" fill="#f7fbfb"/>
          <rect x="696" y="150" width="54" height="36" rx="6" fill="#f7fbfb"/>
          <rect x="776" y="150" width="54" height="36" rx="6" fill="#f7fbfb"/>
          <rect x="696" y="210" width="54" height="54" rx="6" fill="#f7fbfb"/>
        </g>
        <path d="M723 82 L723 106 M711 94 L735 94" stroke="#a6c4c4" stroke-width="2.4" stroke-linecap="round"/>
        <line x1="0" y1="264" x2="960" y2="264" stroke="#cde0e0" stroke-width="1.4"/>
      `);

    default:
      return wrap(`
        <defs>
          <linearGradient id="${uid}-bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f3f4f6"/>
            <stop offset="70%" stop-color="#f9f9fb"/>
            <stop offset="100%" stop-color="#ffffff"/>
          </linearGradient>
        </defs>
        <rect width="960" height="320" fill="url(#${uid}-bg)"/>
        <g fill="none" stroke="#dde1e7" stroke-width="1.2">
          <path d="M460 320 Q620 220 960 248"/>
          <path d="M540 320 Q680 185 960 206"/>
          <path d="M620 320 Q740 150 960 164"/>
          <circle cx="775" cy="128" r="56" stroke="#e2e6ec"/>
          <circle cx="775" cy="128" r="24" stroke="#d5dbe3"/>
        </g>
        <line x1="0" y1="264" x2="960" y2="264" stroke="#e1e4ea" stroke-width="1.3"/>
      `);
  }
}

module.exports = { SCENE_NAMES, SCENE_LABELS, sceneFor, sceneSvg };
