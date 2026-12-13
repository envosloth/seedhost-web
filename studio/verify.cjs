const fs=require('node:fs'),assert=require('node:assert/strict'),m=require('./plates/map.json');process.chdir(__dirname);
for(let p of ['after','waiting']){assert.match(m[p].copy,/Server CPU [\d.]+%/);assert.match(m[p].copy,/Optimized/);assert.doesNotMatch(m[p].copy,/Measuring|Unavailable|Optimize server/)}
assert.equal(m.mods.loaded,4);assert.doesNotMatch(m.mods.copy,/Added by hand|Not found on Modrinth/);assert.match(m.backups.copy,/Pinned/);assert.doesNotMatch(m.backups.copy,/Refresh backup list/);
for(const [k,s] of Object.entries({waiting:'Maya is hosting',ready:'sync the latest world',done:'latest version',group:'Always-on device keeps this group online',after:'Theo is hosting',stopClick:'Stopping',startClick:'Starting'}))assert.ok(m[k].copy.includes(s),k);
for(const k of ['saving','copy','sending','launch','boot'])console.log(k,m[k].step);
console.log('Two host viewpoints, server status, CPU + optimization, mod icons, and backup checks OK');