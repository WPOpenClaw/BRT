import FFT from 'fft.js';

/**
 * Performs simple linear regression on a set of points.
 * @param data Array of {x, y} points
 * @returns { slope, intercept, rSquared }
 */
export function linearRegression(data: { x: number; y: number }[]) {
  const n = data.length;
  if (n === 0) return null;

  let sumX = 0, sumY = 0, sumXY = 0, sumXX = 0, sumYY = 0;
  for (const point of data) {
    sumX += point.x;
    sumY += point.y;
    sumXY += point.x * point.y;
    sumXX += point.x * point.x;
    sumYY += point.y * point.y;
  }

  const slope = (n * sumXY - sumX * sumY) / (n * sumXX - sumX * sumX);
  const intercept = (sumY - slope * sumX) / n;

  // Calculate R-squared
  const meanY = sumY / n;
  let ssTot = 0, ssRes = 0;
  for (const point of data) {
    const predictedY = slope * point.x + intercept;
    ssTot += Math.pow(point.y - meanY, 2);
    ssRes += Math.pow(point.y - predictedY, 2);
  }
  const rSquared = ssTot === 0 ? 1 : 1 - (ssRes / ssTot);

  return { slope, intercept, rSquared };
}

/**
 * Performs polynomial regression of a given degree.
 * Uses a simple least squares approach (matrix inversion).
 * Note: For higher degrees, numerical instability may occur.
 */
export function polynomialRegression(data: { x: number; y: number }[], degree: number) {
  // Simplified implementation for demonstration.
  // In a real app, use a robust matrix library like math.js.
  // Here we just return a mock or simple implementation for degree 2.
  if (degree !== 2) throw new Error("Only degree 2 is implemented in this simple version.");
  
  let sumX = 0, sumX2 = 0, sumX3 = 0, sumX4 = 0;
  let sumY = 0, sumXY = 0, sumX2Y = 0;
  const n = data.length;

  for (const p of data) {
    const x2 = p.x * p.x;
    sumX += p.x;
    sumX2 += x2;
    sumX3 += x2 * p.x;
    sumX4 += x2 * x2;
    sumY += p.y;
    sumXY += p.x * p.y;
    sumX2Y += x2 * p.y;
  }

  // Solve system of linear equations using Cramer's rule for 3x3
  const m = [
    [n, sumX, sumX2],
    [sumX, sumX2, sumX3],
    [sumX2, sumX3, sumX4]
  ];
  const v = [sumY, sumXY, sumX2Y];

  const det = (m: number[][]) => 
    m[0][0]*(m[1][1]*m[2][2] - m[1][2]*m[2][1]) -
    m[0][1]*(m[1][0]*m[2][2] - m[1][2]*m[2][0]) +
    m[0][2]*(m[1][0]*m[2][1] - m[1][1]*m[2][0]);

  const D = det(m);
  if (D === 0) return null;

  const replaceCol = (m: number[][], col: number, v: number[]) => {
    const res = m.map(row => [...row]);
    for (let i = 0; i < 3; i++) res[i][col] = v[i];
    return res;
  };

  const a0 = det(replaceCol(m, 0, v)) / D;
  const a1 = det(replaceCol(m, 1, v)) / D;
  const a2 = det(replaceCol(m, 2, v)) / D;

  return { coefficients: [a0, a1, a2] }; // y = a0 + a1*x + a2*x^2
}

/**
 * Computes the Fast Fourier Transform of a real-valued array.
 * The input length must be a power of 2.
 */
export function computeFFT(realData: number[]) {
  const size = realData.length;
  // Check if size is power of 2
  if ((size & (size - 1)) !== 0) {
    throw new Error("FFT input size must be a power of 2");
  }

  const f = new FFT(size);
  const out = f.createComplexArray();
  const inputComplex = f.createComplexArray();
  
  for (let i = 0; i < size; i++) {
    inputComplex[2 * i] = realData[i];
    inputComplex[2 * i + 1] = 0;
  }

  f.transform(out, inputComplex);
  
  // Calculate magnitudes
  const magnitudes = [];
  for (let i = 0; i < size / 2; i++) {
    const re = out[2 * i];
    const im = out[2 * i + 1];
    magnitudes.push(Math.sqrt(re * re + im * im));
  }
  
  return magnitudes;
}

/**
 * Simple 4th-order Runge-Kutta (RK4) ODE solver.
 * @param f The derivative function dy/dt = f(t, y)
 * @param y0 Initial value
 * @param t0 Initial time
 * @param tEnd End time
 * @param step Step size
 */
export function solveRK4(f: (t: number, y: number) => number, y0: number, t0: number, tEnd: number, step: number) {
  const result = [{ t: t0, y: y0 }];
  let y = y0;
  for (let t = t0; t < tEnd; t += step) {
    const k1 = f(t, y);
    const k2 = f(t + step / 2, y + step * k1 / 2);
    const k3 = f(t + step / 2, y + step * k2 / 2);
    const k4 = f(t + step, y + step * k3);
    
    y = y + (step / 6) * (k1 + 2 * k2 + 2 * k3 + k4);
    result.push({ t: t + step, y });
  }
  return result;
}

/**
 * Performs a simple one-way ANOVA on multiple groups of data.
 * @param groups Array of arrays of numbers
 */
export function oneWayANOVA(groups: number[][]) {
  const k = groups.length;
  let nTotal = 0;
  let sumTotal = 0;
  
  const groupStats = groups.map(g => {
    const n = g.length;
    const sum = g.reduce((a, b) => a + b, 0);
    const mean = sum / n;
    nTotal += n;
    sumTotal += sum;
    return { n, sum, mean, data: g };
  });

  const overallMean = sumTotal / nTotal;

  let sst = 0; // Total Sum of Squares
  let ssg = 0; // Between-group Sum of Squares
  let sse = 0; // Within-group Sum of Squares

  for (const stat of groupStats) {
    ssg += stat.n * Math.pow(stat.mean - overallMean, 2);
    for (const val of stat.data) {
      sst += Math.pow(val - overallMean, 2);
      sse += Math.pow(val - stat.mean, 2);
    }
  }

  const dfg = k - 1;
  const dfe = nTotal - k;
  
  const msg = ssg / dfg;
  const mse = sse / dfe;
  
  const fValue = msg / mse;

  return {
    fValue,
    dfg,
    dfe,
    ssg,
    sse,
    sst,
    msg,
    mse
  };
}
