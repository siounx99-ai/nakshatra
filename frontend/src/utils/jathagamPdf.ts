import type { JathagamResponse, Lang, SavedProfile } from '../types';

const SOUTH_GRID: (number | null)[][] = [
  [11, 0, 1, 2],
  [10, null, null, 3],
  [9, null, null, 4],
  [8, 7, 6, 5],
];

function esc(s: unknown): string {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function buildChartTable(
  title: string,
  jathagam: JathagamResponse,
  mode: 'rasi' | 'navamsam',
  centerLabel: string,
): string {
  const cellsByIdx: Record<number, string[]> = {};
  for (let i = 0; i < 12; i++) cellsByIdx[i] = [];

  for (const g of jathagam.grahas) {
    const idx = mode === 'rasi' ? g.rasi_idx : g.navamsam_idx;
    if (typeof idx === 'number' && idx >= 0 && idx < 12) {
      const short = g.short || (g.key === 'Ascendant' ? 'லக்' : g.name.slice(0, 4));
      cellsByIdx[idx].push(esc(short));
    }
  }

  let rowsHtml = '';
  SOUTH_GRID.forEach((row, rIdx) => {
    rowsHtml += '<tr>';
    row.forEach((cellIdx, cIdx) => {
      if (cellIdx === null) {
        if (rIdx === 1 && cIdx === 1) {
          rowsHtml += `<td colspan="2" rowspan="2" class="center-cell"><b>${esc(centerLabel)}</b></td>`;
        }
        return;
      }
      const isLagnam =
        (mode === 'rasi' ? jathagam.lagnam.idx : jathagam.grahas.find((x) => x.key === 'Ascendant')?.navamsam_idx) ===
        cellIdx;
      const items = cellsByIdx[cellIdx].join(' · ');
      rowsHtml += `<td class="${isLagnam ? 'lag-cell' : ''}">${items || '&nbsp;'}</td>`;
    });
    rowsHtml += '</tr>';
  });

  return `
    <div class="chart-box">
      <div class="chart-title">${esc(title)}</div>
      <table class="kattam">${rowsHtml}</table>
    </div>
  `;
}

export function exportJathagamPdf(profile: SavedProfile, jathagam: JathagamResponse, lang: Lang): void {
  const rasiChart = buildChartTable(
    lang === 'en' ? 'Rasi Chart (D1)' : 'ராசி கட்டம் (D1)',
    jathagam,
    'rasi',
    lang === 'en' ? 'RASI' : 'ராசி',
  );
  const navChart = buildChartTable(
    lang === 'en' ? 'Navamsam Chart (D9)' : 'நவாம்சம் (D9)',
    jathagam,
    'navamsam',
    lang === 'en' ? 'NAVAMSAM' : 'நவாம்சம்',
  );

  const grahaRows = jathagam.grahas
    .map(
      (g) => `
      <tr>
        <td>${esc(g.name)}</td>
        <td>${esc(g.rasi_name)}</td>
        <td>${esc(g.nakshatram_name)} (${g.pada})</td>
        <td>${g.degree.toFixed(1)}°</td>
        <td>${g.retrograde ? 'R (வக்கிரம்)' : 'Direct'}</td>
      </tr>`,
    )
    .join('');

  const holisticHtml = jathagam.holistic
    ? `
      <div class="section holistic">
        <div class="sec-head">
          <span>${lang === 'en' ? 'Holistic Jothidar Verdict' : 'ஒருங்கிணைந்த ஜோதிட சாராம்சம்'}</span>
          <span class="badge">${jathagam.holistic.score}% · ${esc(jathagam.holistic.status_label)}</span>
        </div>
        <p><b>${lang === 'en' ? 'Verdict:' : 'மொத்த பலன்:'}</b> ${esc(jathagam.holistic.verdict)}</p>
        <p><b>${lang === 'en' ? 'Caution:' : 'எச்சரிக்கை:'}</b> ${esc(jathagam.holistic.caution)}</p>
        <p><b>${lang === 'en' ? 'Pariharam:' : 'பரிகாரம்:'}</b> ${esc(jathagam.holistic.pariharam)}</p>
      </div>`
    : '';

  const html = `<!doctype html>
<html lang="${lang === 'en' ? 'en' : 'ta'}">
<head>
  <meta charset="utf-8" />
  <title>${esc(profile.name)} - Nakshatra Jathagam</title>
  <style>
    @page { size: A4; margin: 12mm; }
    body { font-family: system-ui, -apple-system, 'Noto Sans Tamil', sans-serif; color: #111827; margin: 0; padding: 16px; font-size: 12px; line-height: 1.45; }
    .header { border-bottom: 2px solid #b4860b; padding-bottom: 8px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: baseline; }
    .brand { font-size: 18px; font-weight: 800; color: #926606; }
    .meta-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; background: #faf7ef; border: 1px solid #e5d8b0; padding: 8px 10px; border-radius: 8px; margin-bottom: 12px; }
    .charts-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 12px; }
    .chart-title { font-weight: 700; text-align: center; margin-bottom: 4px; color: #785305; }
    table.kattam { width: 100%; border-collapse: collapse; table-layout: fixed; }
    table.kattam td { border: 1px solid #8a6c22; height: 48px; text-align: center; vertical-align: middle; font-size: 11px; padding: 3px; }
    table.kattam td.lag-cell { background: #fef3c7; font-weight: 700; }
    table.kattam td.center-cell { background: #f9f3df; color: #785305; font-size: 12px; }
    .section { border: 1px solid #d1d5db; border-radius: 8px; padding: 8px 10px; margin-bottom: 10px; }
    .holistic { border-color: #d4af37; background: #fffdf6; }
    .sec-head { font-weight: 800; color: #785305; display: flex; justify-content: space-between; margin-bottom: 6px; }
    .badge { background: #fef3c7; border: 1px solid #d4af37; padding: 1px 8px; border-radius: 99px; font-size: 11px; }
    table.grahas { width: 100%; border-collapse: collapse; font-size: 11px; }
    table.grahas th, table.grahas td { border: 1px solid #e5e7eb; padding: 4px 6px; text-align: left; }
    table.grahas th { background: #f3f4f6; }
    p { margin: 4px 0; }
    @media print { body { padding: 0; } .no-print { display: none; } }
  </style>
</head>
<body>
  <div class="header">
    <div class="brand">✨ நட்சத்திரா · ஜாதக அறிக்கை (Nakshatra Jathagam)</div>
    <div>${esc(jathagam.code || '')}</div>
  </div>
  <div class="meta-grid">
    <div><b>பெயர் / Name:</b> ${esc(profile.name)}</div>
    <div><b>பிறந்த தேதி:</b> ${esc(profile.dob)} · ${esc(profile.tob)}</div>
    <div><b>இடம்:</b> ${esc(profile.city)}</div>
    <div><b>லக்னம்:</b> ${esc(jathagam.lagnam.name)}</div>
    <div><b>ராசி:</b> ${esc(jathagam.rasi.name)}</div>
    <div><b>நட்சத்திரம்:</b> ${esc(jathagam.nakshatram.name)} (${jathagam.nakshatram.pada})</div>
    <div><b>தசை / புத்தி:</b> ${esc(jathagam.dasa.maha)} - ${esc(jathagam.dasa.bhukti)}</div>
    <div><b>அந்தரம்:</b> ${esc(jathagam.dasa.anthar)}</div>
    <div><b>ஆயுள் தசை இருப்பு:</b> ${jathagam.dasa.years_remaining} yrs</div>
  </div>
  ${holisticHtml}
  <div class="charts-row">${rasiChart}${navChart}</div>
  <div class="section">
    <div class="sec-head"><span>${lang === 'en' ? 'Planetary Positions (Graha Nilai)' : 'கிரக நிலைகள்'}</span></div>
    <table class="grahas">
      <thead><tr><th>Graha</th><th>Rasi</th><th>Nakshatram</th><th>Degree</th><th>Motion</th></tr></thead>
      <tbody>${grahaRows}</tbody>
    </table>
  </div>
  <div class="no-print" style="margin-top:12px;text-align:center;">
    <button onclick="window.print()" style="padding:8px 18px;background:#d4af37;border:none;border-radius:6px;font-weight:700;cursor:pointer;">Save as PDF / Print</button>
  </div>
  <p style="margin-top:10px;text-align:center;font-size:10px;color:#6b7280;">
    Generated by Nakshatra: Tamil Jothidam · https://play.google.com/store/apps/details?id=com.vexor.nakshatra
  </p>
  <script>setTimeout(function(){ try { window.print(); } catch(e){} }, 350);</script>
</body>
</html>`;

  const win = window.open('', '_blank', 'width=900,height=700');
  if (win) {
    win.document.open();
    win.document.write(html);
    win.document.close();
    return;
  }

  // Fallback for strict WebViews / popup blockers: download standalone HTML card
  const blob = new Blob([html], { type: 'text/html;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `${(profile.name || 'jathagam').replace(/\s+/g, '_')}_nakshatra.html`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
