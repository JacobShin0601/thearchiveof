export type Inputs = { volume:number; eligible:number; adoption:number; baseline:number; review:number; fallback:number; success:number; wage:number; variable:number; realization:number; initial:number; fixed:number };
export const defaults: Readonly<Inputs>;
export function calculate(input: Inputs): {n:number; netHours:number; fte:number; potential:number; benefit:number|null; recurring:number; total:number; net:number|null; roi:number|null; operatingNet:number|null; paybackMonths:number|null; breakEven:number|null};
