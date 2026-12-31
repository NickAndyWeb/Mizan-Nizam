/* Simulated annealing for a keyboard layout. Called by optimize.py, which writes the problem on stdin:
   n; U[n] plain presses and S[n] Shift presses of each letter; B[n][n] letter pairs; cost[n] of each key;
   same[n][n] same-finger keys; near[n][n] neighbouring keys; shift penalty; families (count, then size and letters);
   iterations, seed, start and end temperature, family penalty; 1 + a starting layout, or 0.
   Output: effort per letter, number of split families, key of each letter. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#define N 64

static int n, nf, size[32], fam[32][8], near_[N][N];
static double U[N], S[N], B[N][N], W[N][N], cost[N], same[N][N], pen, total;
static unsigned long long state;

static double rnd(void) {
  state ^= state << 13; state ^= state >> 7; state ^= state << 17;
  return (state >> 11) * (1.0 / 9007199254740992.0);
}

static double effort(const int *pos) {
  double c = 0;
  for (int i = 0; i < n; i++) c += (U[i] + S[i]) * cost[pos[i]] + pen * S[i];
  for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
      if (i != j) c += B[i][j] * same[pos[i]][pos[j]];
  return c;
}

/* families whose letters do not form one connected group of keys */
static int split(const int *pos) {
  int count = 0;
  for (int f = 0; f < nf; f++) {
    int seen[8] = {1}, stack[8] = {0}, top = 1, reached = 1;
    while (top) {
      int a = stack[--top];
      for (int b = 0; b < size[f]; b++)
        if (!seen[b] && near_[pos[fam[f][a]]][pos[fam[f][b]]]) { seen[b] = 1; reached++; stack[top++] = b; }
    }
    count += reached < size[f];
  }
  return count;
}

static double num(void) {
  double x;
  if (scanf("%lf", &x) != 1) { fputs("bad input\n", stderr); exit(1); }
  return x;
}

int main(void) {
  int pos[N], best_pos[N];
  n = (int)num();
  if (n < 2 || n > N) return 1;
  for (int i = 0; i < n; i++) U[i] = num();
  for (int i = 0; i < n; i++) S[i] = num();
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) B[i][j] = num();
  for (int i = 0; i < n; i++) cost[i] = num();
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) same[i][j] = num();
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) near_[i][j] = (int)num();
  pen = num();
  nf = (int)num();
  for (int f = 0; f < nf; f++) { size[f] = (int)num(); for (int j = 0; j < size[f]; j++) fam[f][j] = (int)num(); }
  long steps = (long)num();
  state = (unsigned long long)num() * 2654435761ULL + 88172645463325252ULL;
  double t0 = num(), t1 = num(), lam = num();
  for (int i = 0; i < n; i++) total += U[i] + S[i];
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) W[i][j] = B[i][j] + B[j][i];

  for (int i = 0; i < n; i++) pos[i] = i;
  for (int i = n - 1; i > 0; i--) { int j = (int)(rnd() * (i + 1)), t = pos[i]; pos[i] = pos[j]; pos[j] = t; }
  if ((int)num()) for (int i = 0; i < n; i++) pos[i] = (int)num();

  double cur = effort(pos), t = t0 * total, ratio = pow(t1 / t0, 1.0 / (double)steps);
  int broken = split(pos);
  double best = cur + lam * total * broken;
  for (int i = 0; i < n; i++) best_pos[i] = pos[i];
  for (long step = 0; step < steps; step++, t *= ratio) {
    int i = (int)(rnd() * n), j = (int)(rnd() * n);
    if (i == j) continue;
    int a = pos[i], b = pos[j];
    double d = (U[i] + S[i] - U[j] - S[j]) * (cost[b] - cost[a]);
    for (int k = 0; k < n; k++)
      if (k != i && k != j) d += (W[i][k] - W[j][k]) * (same[b][pos[k]] - same[a][pos[k]]);
    pos[i] = b; pos[j] = a;
    int broken2 = nf ? split(pos) : 0;
    double all = d + lam * total * (broken2 - broken);
    if (all <= 0 || rnd() < exp(-all / t)) {
      cur += d; broken = broken2;
      if (cur + lam * total * broken < best) {
        best = cur + lam * total * broken;
        for (int k = 0; k < n; k++) best_pos[k] = pos[k];
      }
    } else { pos[i] = a; pos[j] = b; }
  }
  printf("%.6f %d\n", effort(best_pos) / total, split(best_pos));
  for (int i = 0; i < n; i++) printf("%d ", best_pos[i]);
  printf("\n");
  return 0;
}
