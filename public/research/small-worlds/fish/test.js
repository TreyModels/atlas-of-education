const assert = require('node:assert/strict');
const m = require('./model.js');

for (const observed of [true, false]) {
  for (const upstream of [true, false]) {
    const x = m.simulate({ observed, upstream });
    const c = x.count;
    assert.equal(c.noChain + c.return + c.hold + c.dispose + c.river, x.params.n);
    assert.equal(c.alive + c.trauma + c.cold + c.predation + c.other, c.river);
    assert.equal(x.curve.at(-1), c.alive);
    assert(x.curve.every((v, i) => i === 0 || v <= x.curve[i - 1]));
    const f = Object.values(x.funnel);
    assert(f.every((v, i) => i === 0 || v <= f[i - 1]));
    assert.equal(f.at(-1), x.params.n - c.noChain);
    assert(c.bridgeAlive >= c.alive && c.bridgeAlive <= c.river);
  }
}

const z = m.simulate({ n: 100, upstream: false, attack: 0, coldRate: 0, other: 0, trauma: 0 });
assert.equal(z.count.alive, z.count.river);
assert.equal(m.simulate({ n: 100, riverKnown: false }).count.river, 0);
assert.equal(m.simulate({ n: 100, firstLoss: 0 }).count.noChain, 100);
assert(m.simulate({ nativeAssumption: 0 }).count.river < m.simulate({ nativeAssumption: 1 }).count.river);
assert.deepEqual(m.simulate({ n: 50 }), m.simulate({ n: 50 }));
assert(m.simulate({ n: 50, upstream: false, sensoryRadius: 12 }).example.path.length >= 1);
console.log('All model checks passed');

const t = require('./toy-models');
assert(Math.abs(t.buyer().reduce((a, x) => a + x.p, 0) - 1) < 1e-12);
assert.equal(t.buyer().find(x => x.name === 'Shrimp colony').p, 0);
assert(t.assurance({ research: true }).purchase < t.assurance().purchase);
assert(t.aquarium({ volume: 20 }).at(-1).waste < t.aquarium({ volume: 0.6 }).at(-1).waste);
assert.equal(Object.values(t.escape()).reduce((a, b) => a + b, 0), 2000);
assert(t.retail({ reserve: 0, traffic: 1 }).some(x => x.closed));
console.log('Standalone lab checks passed');

assert(t.jar({ ph: 7.8 }).at(-1).nh3 > t.jar({ ph: 6.6 }).at(-1).nh3);
assert(t.jar({ volume: 20, biofilter: 0.8 }).at(-1).nh3 < 0.02);
assert(t.toilet().at(-1).surv < 0.01);
