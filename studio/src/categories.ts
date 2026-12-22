// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
export const categories = [
  ['crypto', 'Kripto'], ['stock', 'Hisseler'], ['etf', 'ETF'], ['index', 'Endeksler'],
  ['forex', 'Döviz'], ['futures', 'Vadeliler'], ['bonds', 'Tahvil getirileri'], ['options', 'Opsiyonlar'], ['archive', 'Arşiv'],
] as const;

export type Category = (typeof categories)[number][0];
