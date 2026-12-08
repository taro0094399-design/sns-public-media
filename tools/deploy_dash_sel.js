// 汎用版（12/9）：manifest=window.__man、プレビュー名=window.__pv、'sel:店:番号' は window.__sel から解決
// 草純さま見本のデプロイ（Cloudflare の dash の「デプロイを作成」画面で実行する）
// 1) sns-public-media の manifest（HTML・写真/動画のURL・静止画の切り出し位置）を読む
// 2) 写真と動画を Instagram/Creema から直接取り込み、動画から静止画3枚を切り出す
// 3) 無圧縮の zip を作って、プレビュー「soujun」に入れる（保存ボタンは別に押す）
// 使い方：window.__sha にコミットのSHA（raw のキャッシュを避けるため）を入れてから実行。45秒を超えるので await せず、window.__dmDone を後で確認する
window.__dmDone = null; (async () => {
  const M = await (await fetch('https://raw.githubusercontent.com/taro0094399-design/sns-public-media/' + (window.__sha || 'main') + '/deploy/' + (window.__man || 'dm1209') + '.json')).json();
  const enc = new TextEncoder(); const files = []; const log = [];
  for (const [p, t] of Object.entries(M.files)) files.push([p, enc.encode(t)]);
  const blobs = {};
  const keys = Object.keys(M.media);
  for (let i = 0; i < keys.length; i += 6) {
    await Promise.all(keys.slice(i, i + 6).map(async k => {
      try { let u = M.media[k]; if (u.startsWith('sel:')) { const [, sk, si] = u.split(':'); u = window.__sel[sk][+si]; } const r = await fetch(u); if (!r.ok) throw r.status; const b = await r.blob(); blobs[k] = b; files.push([k, new Uint8Array(await b.arrayBuffer())]); }
      catch (e) { log.push('NG ' + k + ' ' + e); }
    }));
  }
  const grab = (vk, frac) => new Promise((res) => {
    const b = blobs[vk]; if (!b) return res(null);
    const v = document.createElement('video'); v.muted = true; v.src = URL.createObjectURL(b);
    v.onloadedmetadata = () => { v.currentTime = Math.max(0.1, v.duration * frac); };
    v.onseeked = () => { const c = document.createElement('canvas'); c.width = v.videoWidth; c.height = v.videoHeight; c.getContext('2d').drawImage(v, 0, 0); c.toBlob(async bl => res(bl ? new Uint8Array(await bl.arrayBuffer()) : null), 'image/jpeg', 0.86); };
    v.onerror = () => res(null); setTimeout(() => res(null), 20000);
  });
  for (const [p, [vk, frac]] of Object.entries(M.posters || {})) { const d = await grab(vk, frac); if (d) files.push([p, d]); else log.push('NG poster ' + p); }
  // CRC32 と zip（無圧縮）
  const T = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; T[n] = c >>> 0; }
  const crc = d => { let c = 0xFFFFFFFF; for (let i = 0; i < d.length; i++) c = T[(c ^ d[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
  const parts = [], cen = []; let off = 0;
  for (const [name, data] of files) {
    const nb = enc.encode(name), cr = crc(data);
    const h = new DataView(new ArrayBuffer(30)); h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint32(14, cr, true); h.setUint32(18, data.length, true); h.setUint32(22, data.length, true); h.setUint16(26, nb.length, true);
    parts.push(new Uint8Array(h.buffer), nb, data);
    const c = new DataView(new ArrayBuffer(46)); c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint32(16, cr, true); c.setUint32(20, data.length, true); c.setUint32(24, data.length, true); c.setUint16(28, nb.length, true); c.setUint32(42, off, true);
    cen.push(new Uint8Array(c.buffer), nb); off += 30 + nb.length + data.length;
  }
  const cs = cen.reduce((a, b) => a + b.length, 0);
  const e = new DataView(new ArrayBuffer(22)); e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, cs, true); e.setUint32(16, off, true);
  const zip = new File([...parts, ...cen, new Uint8Array(e.buffer)], (window.__man || 'dm1209') + '.zip', { type: 'application/zip' });
  window.__dmZip = zip;
  // フォームに入れる
  const radio = document.querySelector('input[type=radio][value=preview]');
  if (radio && !radio.checked) radio.click();
  await new Promise(r => setTimeout(r, 500));
  const nm = document.querySelector('input[name=previewName]');
  if (nm) { Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(nm, window.__pv || 'dm1209'); nm.dispatchEvent(new Event('input', { bubbles: true })); nm.dispatchEvent(new Event('change', { bubbles: true })); }
  const fi = document.querySelector('input[type=file][accept=".zip"]'); const dt = new DataTransfer(); dt.items.add(zip); fi.files = dt.files; fi.dispatchEvent(new Event('change', { bubbles: true }));
  window.__dmLog = log;
  return window.__dmDone = { files: files.length, mb: (zip.size / 1e6).toFixed(1), ng: log, radio: !!radio, name: nm ? nm.value : null };
})().catch(e => window.__dmDone = { error: String(e) });
