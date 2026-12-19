const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
global.window = global;
require('../src/services/art.js');
const art = BP.art, root = path.join(__dirname,'..');
function png(p,w,h){const b=fs.readFileSync(path.join(root,p));assert.equal(b.subarray(1,4).toString(),'PNG');if(w)assert.equal(b.readUInt32BE(16),w,p);if(h)assert.equal(b.readUInt32BE(20),h,p);}
for(const scene of ['forest','beach','ocean','meadow','mountain','pond','yard'])for(const period of ['day','night']){png(art.landscape(scene,period),1920,1080);if(scene!=='yard')png(art.landscape(scene,period,true),1000,1600);}
for(const animal of ['bird','pigeon','cockatiel','lovebird','owl','bat'])png(art.pose(animal,'fly'),2048,512);
for(const animal of ['rat','bird','pigeon','cat','dog','cockatiel','lovebird','guinea','bear','sloth','owl','penguin','croc','frog','salamander','crab','bat','bunny','fox','chick']){png(art.portrait(animal),512,512);for(const pose of ['idle','walk','love','eat','play','sleep','fly','special','drag'])png(art.pose(animal,pose),2048,512);}
for(const f of ['roof','wall','floor'])png(`assets/art/chibi/house/textures/${f}.png`);
png('assets/art/chibi/house/decor/ivy.png');
console.log('OK: 20 retratos, 180 hojas de poses, 26 paisajes, texturas y rutas del paquete Chibi.');
for(const animal of ['rat','bird','pigeon','cat','dog','cockatiel','lovebird','guinea','bear','sloth','owl','penguin','croc','frog','salamander','crab','bat','bunny','fox','chick'])png(art.accessory(animal,'signature'));
for(const a of ['bow','flower','witch','beret','crown','straw'])png(art.accessory('rat',a));
for(const i of [1,2,3,4])png(art.currency(i));
for(const k of ['oak','cherry','maple','pine','willow','lavender'])png(art.tree(k));
for(const i of [0,1,2]){png(art.plant(i));assert.equal(art.flora('plant-'+i),art.plant(i));}
for(const k of ['kelp','palm','reed','wildflower'])png(art.flora(k));
for(const k of ['butterfly','firefly','jelly'])png(art.fauna(k));png(art.layer('cloud'));
for(const k of ['bed','tv','sofa','plant','pot','window','pig','shelf','books','fish','gear'])png(art.object(k));
for(const k of ['calendar','bell','sun','moon','gift','seed','lemon'])png(art.icon(k));
const html=fs.readFileSync(path.join(root,'app.html'),'utf8');for(const m of html.matchAll(/(?:src|href)="([^"?#]+\.(?:png|css|js|webmanifest))(?:[^" ]*)"/g))assert.ok(fs.existsSync(path.join(root,m[1])),m[1]);
console.log('OK: accesorios por especie, comunes, moneda, árboles, flora/fauna, objetos, iconos y entradas HTML.');

assert.deepEqual(art.blinkKinds,['rat','bird','cat','dog','guinea','bunny','bear','sloth','chick','penguin','frog','croc','salamander','crab','pigeon','cockatiel','lovebird','owl','bat','fox']);
for(const k of art.blinkKinds)png(art.pose(k,'blink'),2048,512);
assert.notEqual(art.pose('fox','blink'),art.pose('fox','idle'));

assert.deepEqual(art.expressionKinds,['rat','bird','cat','dog','guinea','bunny','bear','sloth','fox','chick','penguin','frog','croc','salamander','crab','pigeon','cockatiel','lovebird','owl','bat']);
for(const k of art.expressionKinds)png(art.pose(k,'expression'),2048,512);
assert.notEqual(art.pose('fox','expression'),art.pose('fox','idle'));

assert.deepEqual(art.careKinds,['rat','bird','cat','dog','guinea','bunny','bear','sloth','fox','chick','frog','croc','salamander']);
for(const k of art.careKinds)for(const p of ['eat','drink','sniff'])png(art.pose(k,p),2048,512);
assert.equal(art.pose('crab','drink'),art.pose('crab','idle'));
assert.equal(art.pose('crab','sniff'),art.pose('crab','idle'));
