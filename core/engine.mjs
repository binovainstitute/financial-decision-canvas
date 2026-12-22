/**
 * Binova Financial Decision Canvas - Core 5-Gate Evaluation Engine (v1.0.0)
 * Copyright 2026 Binova Institute (PT Inovasi Berdampak Besar)
 * Licensed under the Apache License, Version 2.0 (see LICENSE-CODE-APACHE-2.0.txt & NOTICE)
 * https://binovainstitute.com/financial-decision-canvas/
 */

/**
 * Evaluate a business decision using the 5-Number Quick Estimation Mode.
 * @param {Object} input
 * @param {number} input.cashBalance - Saldo kas bebas saat ini (IDR)
 * @param {number} input.monthlyFixedCost - Biaya tetap bulanan / burn operasional wajib (IDR)
 * @param {number} input.monthlyRevenue - Rata-rata omzet bulanan (IDR)
 * @param {number} input.grossMarginPct - Margin laba kotor dalam persen (0-100), misal 40 untuk 40%
 * @param {number} input.investmentCost - Nilai rencana belanja / ekspansi (IDR)
 * @param {boolean} [input.isOneWayDoor=true] - Apakah keputusan sulit dibatalkan (Pintu 1 Arah)?
 * @param {number} [input.expectedMonthlyNetLift=0] - Tambahan laba bersih bulanan yang diharapkan (IDR, opsional)
 * @param {boolean} [input.cashFromReceivablesOnly=false] - Apakah kenaikan kas terakhir terutama dari tarik piutang?
 */
export function evaluateFinancialDecision(input) {
  const {
    cashBalance,
    monthlyFixedCost,
    monthlyRevenue,
    grossMarginPct,
    investmentCost,
    isOneWayDoor = true,
    expectedMonthlyNetLift = 0,
    cashFromReceivablesOnly = false,
  } = input;

  if (monthlyFixedCost <= 0) {
    throw new Error("monthlyFixedCost harus lebih besar dari 0.");
  }
  if (grossMarginPct <= 0 || grossMarginPct > 100) {
    throw new Error("grossMarginPct harus berada di rentang 1 hingga 100.");
  }

  const marginRatio = grossMarginPct / 100;
  const cashAfterDecision = cashBalance - investmentCost;
  const runwayMonthsAfter = cashAfterDecision / monthlyFixedCost;

  // Gerbang 1: Napas Kas Minimal 3 Bulan setelah keluar uang
  const gate1Pass = runwayMonthsAfter >= 3.0;

  // Gerbang 2: Titik Impas & Ruang Aman Penjualan (Margin of Safety >= 20%)
  const breakEvenRevenue = monthlyFixedCost / marginRatio;
  const marginOfSafetyPct =
    monthlyRevenue > 0 ? ((monthlyRevenue - breakEvenRevenue) / monthlyRevenue) * 100 : -100;
  const gate2Pass = marginOfSafetyPct >= 20;

  // Gerbang 3: Kualitas Laba Tunai (Deteksi Jebakan Kas Semu)
  const monthlyGrossProfit = monthlyRevenue * marginRatio;
  const estimatedOperatingProfit = monthlyGrossProfit - monthlyFixedCost;
  const gate3Pass = estimatedOperatingProfit > 0 && !cashFromReceivablesOnly;

  // Gerbang 4: Imbal Hasil Modal / Payback (<= 18 bulan jika ada proyeksi lift)
  const paybackMonths =
    expectedMonthlyNetLift > 0 ? investmentCost / expectedMonthlyNetLift : null;
  const gate4Pass = paybackMonths === null ? investmentCost <= cashBalance * 0.35 : paybackMonths <= 18;

  // Gerbang 5: Klasifikasi Risiko Pintu (Pintu 1 Arah butuh syarat lebih ketat)
  const gate5Pass = !isOneWayDoor || (gate1Pass && gate3Pass);

  const gates = [
    {
      gate: 1,
      name: "Napas Kas Pasca-Keputusan",
      pass: gate1Pass,
      metric: `${runwayMonthsAfter.toFixed(1)} bulan`,
      threshold: ">= 3,0 bulan",
    },
    {
      gate: 2,
      name: "Titik Impas & Ruang Aman Penjualan",
      pass: gate2Pass,
      metric: `${marginOfSafetyPct.toFixed(1)}%`,
      threshold: ">= 20,0%",
    },
    {
      gate: 3,
      name: "Kualitas Laba Tunai (Anti Kas Semu)",
      pass: gate3Pass,
      metric: cashFromReceivablesOnly ? "Waspada Kas Piutang" : estimatedOperatingProfit > 0 ? "Laba Positif" : "Rugi Operasional",
      threshold: "Laba positif & bukan kas piutang semata",
    },
    {
      gate: 4,
      name: "Beban Belanja & Balik Modal",
      pass: gate4Pass,
      metric: paybackMonths !== null ? `${paybackMonths.toFixed(1)} bulan` : `${((investmentCost / Math.max(1, cashBalance)) * 100).toFixed(1)}% dari kas`,
      threshold: paybackMonths !== null ? "<= 18 bulan" : "<= 35% dari saldo kas",
    },
    {
      gate: 5,
      name: "Tipe Pintu Keputusan",
      pass: gate5Pass,
      metric: isOneWayDoor ? "Pintu 1 Arah (Sulit Dibatalkan)" : "Pintu 2 Arah (Bisa Diuji Kecil)",
      threshold: "Pintu 1 Arah wajib lolos Gerbang 1 & 3",
    },
  ];

  const passedCount = gates.filter((g) => g.pass).length;

  let verdict = "TUNDA / TOLAK";
  let summary = "Risiko kebocoran kas terlalu tinggi. Tunda belanja dan perbaiki napas kas atau margin terlebih dahulu.";

  if (!gate1Pass || !gate3Pass) {
    verdict = "TUNDA / TOLAK";
    summary = cashFromReceivablesOnly
      ? "Terdeteksi sinyal jebakan kas semu (kas dari piutang). Jangan dipakai untuk ekspansi permanen."
      : "Napas kas pasca-keputusan di bawah 3 bulan atau operasi belum menghasilkan laba sehat.";
  } else if (passedCount === 5) {
    verdict = "LANJUT";
    summary = "Kelima gerbang lolos. Rencana keputusan berada di zona aman untuk dieksekusi.";
  } else {
    verdict = "UJI KECIL (PINTU 2 ARAH)";
    summary = "Fondasi kas cukup, tetapi ada gerbang yang perlu diperkuat. Pecah rencana menjadi uji coba kecil berisiko rendah.";
  }

  return {
    verdict,
    passedCount,
    totalGates: 5,
    summary,
    metrics: {
      cashAfterDecision,
      runwayMonthsAfter: Number(runwayMonthsAfter.toFixed(2)),
      breakEvenRevenue: Math.round(breakEvenRevenue),
      marginOfSafetyPct: Number(marginOfSafetyPct.toFixed(2)),
      estimatedOperatingProfit: Math.round(estimatedOperatingProfit),
      paybackMonths: paybackMonths !== null ? Number(paybackMonths.toFixed(2)) : null,
    },
    gates,
    attribution: "Financial Decision Canvas oleh Binova Institute (https://binovainstitute.com/financial-decision-canvas/)",
  };
}
