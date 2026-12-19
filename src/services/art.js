/* V28: single registry for the active art pack. Saved records use stable IDs. */
(function (BP) {
  'use strict';
  const version = '64';
  const pack = 'assets/art/chibi/';
  const scenes = new Set(['forest','beach','ocean','meadow','mountain','pond','yard']);
  const kinds = new Set(['rat','bird','pigeon','cat','dog','cockatiel','lovebird','guinea','bear','sloth','owl','penguin','croc','frog','salamander','crab','bat','bunny','fox','chick']);
  const flyers = new Set(['bird','pigeon','cockatiel','lovebird','owl','bat']);
  // Species with independently illustrated sleep poses. Keep the approved portraits unchanged.
  const restingKinds = Object.freeze(['rat','bird','cat','dog','pigeon','cockatiel','lovebird','guinea','bear','sloth','bunny','fox','owl','penguin','croc','frog','salamander','crab','bat','chick']);
  // Distinct, independently illustrated flight frames; the other flyers use provisional sheets.
  const illustratedFlightKinds = Object.freeze(['bird','pigeon','cockatiel','lovebird','owl','bat']);
  const illustratedWalkKinds = Object.freeze(['rat','cat','dog','bunny','guinea','frog','crab','penguin','croc','salamander','bear','sloth','fox','chick','bird','pigeon','cockatiel','lovebird','owl','bat']);
  const blinkKinds = Object.freeze(['rat','bird','cat','dog','guinea','bunny','bear','sloth','chick','penguin','frog','croc','salamander','crab','pigeon','cockatiel','lovebird','owl','bat','fox']);
  // V59: static facial variants in one four-cell atlas (neutral, happy, curious, surprised).
  const expressionKinds = Object.freeze(['rat','bird','cat','dog','guinea','bunny','bear','sloth','fox','chick','penguin','frog','croc','salamander','crab','pigeon','cockatiel','lovebird','owl','bat']);
  // V61–62: species with distinct drawn feeding, drinking and sniffing poses.
  const careKinds = Object.freeze(['rat','bird','cat','dog','guinea','bunny','bear','sloth','fox','chick','frog','croc','salamander']);
  const poses = new Set(['idle','walk','love','eat','play','sleep','fly','special','drag']);
  const safe = (value, fallback) => /^[a-z][a-z0-9-]*$/.test(String(value)) ? String(value) : fallback;
  const species = kind => kinds.has(kind) ? kind : 'rat';
  const portrait = kind => `${pack}animals/${species(kind)}/portrait/idle.png`;
  const pose = (kind, name) => {
    kind = species(kind);
    if (name === 'expression') return `${pack}animals/${kind}/poses/${expressionKinds.includes(kind) ? 'expression' : 'idle'}.png`;
    if (name === 'blink') return `${pack}animals/${kind}/poses/${blinkKinds.includes(kind) ? 'blink' : 'idle'}.png`;
    if (name === 'drink' || name === 'sniff') return `${pack}animals/${kind}/poses/${careKinds.includes(kind) ? name : 'idle'}.png`;
    name = poses.has(name) ? name : 'idle';
    return `${pack}animals/${kind}/poses/${name === 'fly' && flyers.has(kind) ? 'flight' : name}.png`;
  };
  const landscape = (scene, period, mobile = false) => {
    scene = scenes.has(scene) ? scene : 'forest';
    return `${pack}backgrounds/${scene}/${period === 'night' ? 'night' : 'day'}${mobile && scene !== 'yard' ? '-portrait' : ''}.png`;
  };
  const object = key => `${pack}house/objects/${safe(key,'plant')}.png`;
  const icon = key => `${pack}ui/${safe(key,'star')}.png`;
  const accessory = (kind, key) => key === 'signature' ? `${pack}animals/${species(kind)}/accessories/signature.png` : `${pack}accessories/common/${safe(key,'bow')}.png`;
  const currency = n => `${pack}currency/lemon-${[1,2,3,4].includes(Number(n)) ? Number(n) : 1}.png`;
  const tree = key => `${pack}garden/trees/${safe(key,'oak')}.png`;
  const plant = n => `${pack}garden/plants/${[0,1,2].includes(Number(n)) ? Number(n) : 0}.png`;
  const flora = key => /^plant-[0-2]$/.test(key) ? plant(Number(key.slice(-1))) : `${pack}backgrounds/flora/${safe(key,'wildflower')}.png`;
  const fauna = key => `${pack}backgrounds/fauna/${safe(key,'butterfly')}.png`;
  const layer = key => `${pack}backgrounds/layers/${safe(key,'cloud')}.png`;
  const href = path => `${path}?v=${version}`;
  BP.art = Object.freeze({version,pack,restingKinds,illustratedFlightKinds,illustratedWalkKinds,blinkKinds,expressionKinds,careKinds,portrait,pose,landscape,object,icon,accessory,currency,tree,plant,flora,fauna,layer,href});
})(window.BP = window.BP || {});
