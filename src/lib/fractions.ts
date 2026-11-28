const WORDS: [number, string][] = [
  [1 / 10, "a tenth"],
  [1 / 5, "a fifth"],
  [1 / 4, "a quarter"],
  [1 / 3, "a third"],
  [1 / 2, "half"],
  [2 / 3, "two thirds"],
  [3 / 4, "three quarters"],
  [9 / 10, "nine tenths"],
];

/** "a quarter", "two thirds" for a fraction, or "45%" for one without a word */
export function fractionText(fraction: number): string {
  return WORDS.find(([f]) => Math.abs(f - fraction) < 0.001)?.[1] ?? `${Math.round(fraction * 100)}%`;
}

/** How many of `count` a fraction allows, rounding up as Glory Hallelujah! asks ("round all fractions up") */
export function shareOf(count: number, fraction: number): number {
  return Math.ceil(count * fraction - 1e-9);
}
