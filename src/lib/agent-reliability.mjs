/** Independent, equal-probability trials; expected failures also hold without independence. */
export function reliabilityMetrics(successProbability, runs) {
  if (!Number.isFinite(successProbability) || successProbability < 0 || successProbability > 1 || !Number.isInteger(runs) || runs < 1) throw new RangeError('Expected p in [0,1] and a positive integer number of runs');
  const all = successProbability ** runs;
  return { all, atLeastOneFailure: 1 - all, expectedFailures: runs * (1 - successProbability) };
}
