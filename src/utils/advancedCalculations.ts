export function linearRegression(data: [number, number][]) {
  const n = data.length;
  if (n === 0) return { slope: 0, intercept: 0, rSquared: 0 };

  let sumX = 0, sumY = 0, sumXY = 0, sumXX = 0, sumYY = 0;
  for (let i = 0; i < n; i++) {
    const [x, y] = data[i];
    sumX += x;
    sumY += y;
    sumXY += x * y;
    sumXX += x * x;
    sumYY += y * y;
  }

  const denominator = n * sumXX - sumX * sumX;
  if (denominator === 0) return { slope: 0, intercept: sumY / n, rSquared: 0 };

  const slope = (n * sumXY - sumX * sumY) / denominator;
  const intercept = (sumY - slope * sumX) / n;

  // Calculate R-squared
  const meanY = sumY / n;
  let ssTot = 0, ssRes = 0;
  for (let i = 0; i < n; i++) {
    const [x, y] = data[i];
    const yPred = slope * x + intercept;
    ssTot += (y - meanY) ** 2;
    ssRes += (y - yPred) ** 2;
  }
  const rSquared = ssTot === 0 ? 1 : 1 - (ssRes / ssTot);

  return { slope, intercept, rSquared };
}

export function oneWayANOVA(groups: number[][]) {
  const k = groups.length;
  let n = 0;
  let grandSum = 0;

  const groupStats = groups.map(g => {
    let sum = 0;
    for (let i = 0; i < g.length; i++) sum += g[i];
    const mean = sum / g.length;
    n += g.length;
    grandSum += sum;
    return { sum, mean, count: g.length, data: g };
  });

  const grandMean = grandSum / n;

  let sst = 0; // Total Sum of Squares
  let ssb = 0; // Between-group Sum of Squares
  let ssw = 0; // Within-group Sum of Squares

  for (let i = 0; i < k; i++) {
    const g = groupStats[i];
    ssb += g.count * Math.pow(g.mean - grandMean, 2);
    for (let j = 0; j < g.count; j++) {
      const val = g.data[j];
      sst += Math.pow(val - grandMean, 2);
      ssw += Math.pow(val - g.mean, 2);
    }
  }

  const dfb = k - 1;
  const dfw = n - k;
  const msb = dfb > 0 ? ssb / dfb : 0;
  const msw = dfw > 0 ? ssw / dfw : 0;
  const fValue = msw > 0 ? msb / msw : 0;

  return { fValue, dfb, dfw, ssb, ssw, sst, msb, msw };
}

export function fft(real: Float64Array, imag: Float64Array): { real: Float64Array, imag: Float64Array } {
  const n = real.length;
  if (n <= 1) return { real: new Float64Array(real), imag: new Float64Array(imag) };

  // Ensure n is a power of 2
  if ((n & (n - 1)) !== 0) {
    // Pad to next power of 2
    const nextPow2 = Math.pow(2, Math.ceil(Math.log2(n)));
    const paddedReal = new Float64Array(nextPow2);
    const paddedImag = new Float64Array(nextPow2);
    paddedReal.set(real);
    paddedImag.set(imag);
    return fft(paddedReal, paddedImag);
  }

  const outReal = new Float64Array(n);
  const outImag = new Float64Array(n);
  
  // Bit-reversal permutation
  const shift = 1 + Math.clz32(n) - 1; // 32 - log2(n)
  for (let i = 0; i < n; i++) {
    // Reverse bits of i
    let j = 0;
    let temp = i;
    for (let b = 0; b < Math.log2(n); b++) {
      j = (j << 1) | (temp & 1);
      temp >>= 1;
    }
    outReal[j] = real[i];
    outImag[j] = imag[i];
  }

  // Cooley-Tukey decimation-in-time radix-2 FFT
  for (let size = 2; size <= n; size *= 2) {
    const halfSize = size / 2;
    const theta = -2 * Math.PI / size;
    const wReal = Math.cos(theta);
    const wImag = Math.sin(theta);

    for (let i = 0; i < n; i += size) {
      let uReal = 1;
      let uImag = 0;
      for (let j = 0; j < halfSize; j++) {
        const evenIndex = i + j;
        const oddIndex = i + j + halfSize;

        const tReal = uReal * outReal[oddIndex] - uImag * outImag[oddIndex];
        const tImag = uReal * outImag[oddIndex] + uImag * outReal[oddIndex];

        outReal[oddIndex] = outReal[evenIndex] - tReal;
        outImag[oddIndex] = outImag[evenIndex] - tImag;
        outReal[evenIndex] += tReal;
        outImag[evenIndex] += tImag;

        const nextUReal = uReal * wReal - uImag * wImag;
        const nextUImag = uReal * wImag + uImag * wReal;
        uReal = nextUReal;
        uImag = nextUImag;
      }
    }
  }

  return { real: outReal, imag: outImag };
}

export function solveODE_RK4(
  f: (t: number, y: Float64Array) => Float64Array,
  t0: number,
  y0: Float64Array,
  tEnd: number,
  stepSize: number
): { t: Float64Array, y: Float64Array[] } {
  const steps = Math.ceil((tEnd - t0) / stepSize);
  const t = new Float64Array(steps + 1);
  const y = new Array<Float64Array>(steps + 1);

  t[0] = t0;
  y[0] = new Float64Array(y0);

  const numEqs = y0.length;
  const k1 = new Float64Array(numEqs);
  const k2 = new Float64Array(numEqs);
  const k3 = new Float64Array(numEqs);
  const k4 = new Float64Array(numEqs);
  const tempY = new Float64Array(numEqs);

  let currentT = t0;
  let currentY = y[0];

  for (let i = 1; i <= steps; i++) {
    const h = Math.min(stepSize, tEnd - currentT);

    const f1 = f(currentT, currentY);
    for (let j = 0; j < numEqs; j++) {
      k1[j] = f1[j];
      tempY[j] = currentY[j] + (h / 2) * k1[j];
    }

    const f2 = f(currentT + h / 2, tempY);
    for (let j = 0; j < numEqs; j++) {
      k2[j] = f2[j];
      tempY[j] = currentY[j] + (h / 2) * k2[j];
    }

    const f3 = f(currentT + h / 2, tempY);
    for (let j = 0; j < numEqs; j++) {
      k3[j] = f3[j];
      tempY[j] = currentY[j] + h * k3[j];
    }

    const f4 = f(currentT + h, tempY);
    for (let j = 0; j < numEqs; j++) {
      k4[j] = f4[j];
    }

    const nextY = new Float64Array(numEqs);
    for (let j = 0; j < numEqs; j++) {
      nextY[j] = currentY[j] + (h / 6) * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]);
    }

    currentT += h;
    currentY = nextY;

    t[i] = currentT;
    y[i] = currentY;
  }

  return { t, y };
}
