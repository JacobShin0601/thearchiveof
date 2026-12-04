/** Hypothetical decision support. Times in minutes, monetary values in KRW. */
export const defaults = Object.freeze({volume:20000, eligible:100, adoption:60, baseline:30, review:5, fallback:30, success:85, wage:50000, variable:1500, realization:40, initial:50000000, fixed:30000000});

export function calculate(input) {
  for (const key of Object.keys(defaults)) {
    const value = input[key];
    if (typeof value !== 'number' || !Number.isFinite(value) || value < 0) throw new RangeError(`Invalid ${key}`);
  }
  for (const key of ['eligible','adoption','success','realization']) if (input[key] > 100) throw new RangeError(`Invalid ${key}`);
  const n = input.volume*input.eligible/100*input.adoption/100;
  const perTask = (input.baseline-input.review-(1-input.success/100)*input.fallback)/60;
  const netHours = n*perTask;
  const potential = netHours*input.wage;
  const recurring = input.fixed+n*input.variable;
  const total = input.initial+recurring;
  if (![n, perTask, netHours, potential, recurring, total].every(Number.isFinite)) throw new RangeError('Calculation exceeds numeric range');
  // A capacity deficit is not necessarily an incremental cash outlay. Show it
  // separately; no financial ROI is inferred unless incremental labor is known.
  const benefit = potential >= 0 ? potential*input.realization/100 : null;
  const net = benefit === null ? null : benefit-total;
  const operatingNet = benefit === null ? null : benefit-recurring;
  return {n, netHours, fte:netHours/1920, potential, benefit, recurring, total, net,
    roi: total > 0 && net !== null ? net/total : null,
    operatingNet, paybackMonths: operatingNet > 0 ? 12*input.initial/operatingNet : null,
    breakEven: potential > 0 ? total/potential : null};
}

/** Five year incremental cash scenario, year-end discounting; no automatic tax. */
export function cashScenario(base, adoptions, rate, otherBenefit, extraLabor) {
  if (!Array.isArray(adoptions) || adoptions.length !== 5 || !Number.isFinite(rate) || rate <= -1 || !Number.isFinite(otherBenefit) || otherBenefit < 0 || !Number.isFinite(extraLabor) || extraLabor < 0) throw new RangeError('Invalid cash scenario');
  const flows = adoptions.map(adoption => {
    const r = calculate({...base, adoption});
    return Math.max(0,r.potential)*base.realization/100 + otherBenefit-extraLabor-r.recurring;
  });
  const npv = -base.initial+flows.reduce((sum,flow,i)=>sum+flow/(1+rate)**(i+1),0);
  if (![npv,...flows].every(Number.isFinite)) throw new RangeError('Calculation exceeds numeric range');
  return {flows,npv};
}
