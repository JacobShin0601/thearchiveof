import test from 'node:test';
import assert from 'node:assert/strict';
import { reliabilityMetrics } from '../src/lib/agent-reliability.mjs';

test('repeated-trial simulator computes its displayed example and complementary risk', () => {
  const m = reliabilityMetrics(.95, 20);
  assert.ok(Math.abs(m.all - .3584859224085419) < 1e-12);
  assert.ok(Math.abs(m.atLeastOneFailure + m.all - 1) < 1e-12);
  assert.ok(Math.abs(m.expectedFailures - 1) < 1e-12);
});

test('simulator handles boundaries and rejects invalid configurations', () => {
  assert.deepEqual(reliabilityMetrics(1, 100), { all: 1, atLeastOneFailure: 0, expectedFailures: 0 });
  assert.equal(reliabilityMetrics(.8, 1).all, .8);
  assert.ok(reliabilityMetrics(.8, 100).all < reliabilityMetrics(.8, 1).all);
  assert.throws(() => reliabilityMetrics(1.1, 2), RangeError);
  assert.throws(() => reliabilityMetrics(.9, 0), RangeError);
  assert.throws(() => reliabilityMetrics(.9, 1.5), RangeError);
});
