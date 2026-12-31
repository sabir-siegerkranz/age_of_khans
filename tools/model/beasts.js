// Puts the oxen with their yoke, the sheep, the ram and the dog into the models of the map: node tools/model/beasts.js <zveri.json of the workshop> src/model/host.json
// They come ready, each with its two light copies, in the same form as the camel; the yoke moves with the bones of the left ox.
const fs = require('fs'), [from, host] = process.argv.slice(2), Z = JSON.parse(fs.readFileSync(from)), H = JSON.parse(fs.readFileSync(host));
for (const k of ['ox', 'yarmo', 'sheep', 'ram', 'dog']) { if (!Z[k]) throw new Error('no ' + k); H[k] = Z[k]; }
fs.writeFileSync(host, JSON.stringify(H)); console.log('beasts in', Object.keys(H).join(' '));
