// Contact sheets of the inspector's frames: node tools/sheet.js DIR [filter-regex] [per-sheet] [cols]
const fs = require('fs'), path = require('path'), { open } = require('./cdp');
(async () => {
  const dir = process.argv[2], re = new RegExp(process.argv[3] || '.'), per = +(process.argv[4] || 6), cols = +(process.argv[5] || 2);
  const files = fs.readdirSync(dir).filter(f => /\.(jpg|png)$/.test(f) && !/^sheet/.test(f) && re.test(f)).sort(); const B = await open({ w: 1500, h: 1400 });
  for (let i = 0, n = 0; i < files.length; i += per, n++) { const part = files.slice(i, i + per), html = '<body style="margin:0;background:#111;font:13px sans-serif;color:#fff">' + part.map(f => `<div style="display:inline-block;width:${100 / cols}%;position:relative"><img src="file://${path.join(dir, f)}" style="width:100%;display:block"><span style="position:absolute;left:4px;top:2px;background:#000a;padding:1px 4px">${f}</span></div>`).join('') + '</body>'; const tmp = path.join(dir, '_sheet.html'); fs.writeFileSync(tmp, html); await B.cdp('Page.navigate', { url: 'file://' + tmp }); await B.sleep(900); const h = await B.ev('document.body.scrollHeight'); await B.shot(path.join(dir, 'sheet' + String(n).padStart(2, '0') + '.jpg'), { jpg: 1, clip: { x: 0, y: 0, width: 1500, height: Math.min(h, 1400) } }); }
  await B.close(); console.log('sheets:', Math.ceil(files.length / per));
})();
