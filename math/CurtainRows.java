/* CurtainRows.java : the free end of the curtain, row by row (NOTES.md, section 14). Drift (4,0): the line stands upright and moves 4 columns to the right per cycle, the end is on top.
   A list "u0 d1 u0 d-1" belongs to a row line: in one cycle the ant goes up through the line in column 0, comes back down in column 1, goes up in column 0, comes down in column -1. The next cycle is the same, 4 columns further.
   java CurtainRows.java N W        all chains of rows from "nothing above" downwards on white ground: at most N upward crossings per line, window of W columns, any number of rows
   java CurtainRows.java N W 1      the same, but one row may have one black square per cycle (control: 6 10 1 finds the known fed end and the complete curtain in seconds)
   java CurtainRows.java next "u0 d1 u0 d-1"     is there any row below this list at all? exact, no limit on crossings or width
   java CurtainRows.java test       random rows made directly from the rule: does the machine find all of them? */
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
public class CurtainRows {
    static final int DR = 4;
    static int[] parse(String s) { String[] p = s.trim().split("\\s+"); int[] w = new int[p.length]; for (int i = 0; i < w.length; i++) w[i] = Integer.parseInt(p[i].substring(1)); return w; }
    static String str(int[] w) { if (w.length == 0) return "(nothing)"; StringBuilder s = new StringBuilder(); for (int i = 0; i < w.length; i++) s.append(i > 0 ? " " : "").append(i % 2 == 0 ? "u" : "d").append(w[i]); return s.toString(); }
    static String key(int[] w) { StringBuilder s = new StringBuilder(); for (int v : w) s.append((char) (v + 500)); return s.toString(); }
    static int[] list(String k) { int[] w = new int[k.length()]; for (int i = 0; i < w.length; i++) w[i] = k.charAt(i) - 500; return w; }
    /** the same list whatever the first crossing of the cycle and the origin are */
    static int[] canon(int[] w) { int m = w.length / 2; int[] best = m == 0 ? w : null; for (int r = 0; r < m; r++) { int[] z = new int[2 * m]; for (int k = 0; k < m; k++) { int q = (r + k) % m, add = (r + k >= m ? DR : 0) - w[2 * r]; z[2 * k] = w[2 * q] + add; z[2 * k + 1] = w[2 * q + 1] + add; } if (best == null || Arrays.compare(z, best) < 0) best = z; } return best; }

    /** One row as a machine. A visit: square x entered vertically with colour v, square h left vertically with colour c, up = leaves upwards, ab = came from above.
        Earlier visits of a square are those of the same class (mod 4) with a larger column, or in the same column earlier in the cycle; so the colours in every class have to alternate, starting white. */
    static class Machine {
        final int N, W; long nodes; boolean closes; List<int[]> out; private HashSet<String> outk; private HashSet<Long> memo;
        private static final int MX = 64; private final int[][] X = new int[MX][MX], V = new int[MX][MX], H = new int[MX][MX], C = new int[MX][MX]; private final boolean[][] Up = new boolean[MX][MX], Ab = new boolean[MX][MX];
        private int par, foodCl, m; private boolean foodV; private int[] a, b; private final int[] ch = new int[MX], id = new int[MX];
        Machine(int N, int W) { this.N = N; this.W = W; }
        /** all lists below a row with the list w above it. food: class of squares that starts black (0,1: entered vertically, 2,3: horizontally), -1 none. closes: nothing is needed from below */
        List<int[]> step(int[] w, int food) {
            m = w.length / 2; out = new ArrayList<>(); outk = new HashSet<>(); memo = new HashSet<>(); closes = false; par = m > 0 ? Math.floorMod(w[1], 2) : 0; foodCl = -99;
            if (food >= 0) { foodV = food < 2; int o = m > 0 ? w[1] : 0; foodCl = Math.floorMod(foodV ? o + 2 * food : o + 1 + 2 * (food - 2), DR); }
            a = new int[m + 1]; b = new int[m + 1]; for (int k = 0; k < m; k++) { a[k] = w[2 * k]; b[k] = w[2 * k + 1]; }
            if (m == 0) { put(0, 0, 0, 0, 1, 0, false, false); dfs(0, 1, 1); } else { a[m] = a[0] + DR; types(0, 0); } return out; }
        /** after excursion k the ant either goes straight up again (0) or leaves downwards (1..4: colours of the two crossing visits) */
        private void types(int k, int down) {
            if (down > N) return;
            if (k == m) { int T = 0; for (int q = 0; q < m; q++) { int pre = ch[(q + m - 1) % m]; if (pre > 0) { int v = (pre - 1) >> 1; put(0, T++, v == 0 ? a[q] - 1 : a[q] + 1, v, a[q], 1 - v, true, false); }
                    if (ch[q] == 0) { int v = a[q + 1] == b[q] - 1 ? 0 : 1; put(0, T++, b[q], v, a[q + 1], v, true, true); } else { int v = (ch[q] - 1) & 1; put(0, T++, b[q], v, v == 0 ? b[q] - 1 : b[q] + 1, 1 - v, false, true); } }
                if (down == 0) { if (errors(0, T, 0) + errors(0, T, 1) == 0) closes = true; } else dfs(0, T, down); return; }
            if (Math.abs(a[k + 1] - b[k]) == 1) { ch[k] = 0; types(k + 1, down); } for (int c = 1; c <= 4; c++) { ch[k] = c; types(k + 1, down + 1); } }
        private void put(int d, int i, int x, int v, int h, int c, boolean up, boolean ab) { X[d][i] = x; V[d][i] = v; H[d][i] = h; C[d][i] = c; Up[d][i] = up; Ab[d][i] = ab; }
        private int collect(int d, int T, int kind, int cl) { int[] P = kind == 0 ? X[d] : H[d]; int n = 0; for (int i = 0; i < T; i++) if (Math.floorMod(P[i], DR) == cl) { int j = n++; while (j > 0 && P[id[j - 1]] < P[i]) { id[j] = id[j - 1]; j--; } id[j] = i; } return n; }
        private int errors(int d, int T, int kind) { int e = 0; int[] col = kind == 0 ? V[d] : C[d]; for (int cl = (kind + par) & 1; cl < DR; cl += 2) { int n = collect(d, T, kind, cl), want = foodCl == cl && foodV == (kind == 0) ? 1 : 0; for (int z = 0; z < n; z++) { if (col[id[z]] != want) { e++; want = col[id[z]]; } want ^= 1; } } return e; }
        /** adds visits from below that turn back at once until all colours alternate; each of them repairs at most one error of either kind */
        private void dfs(int d, int T, int n) {
            nodes++; int eV = errors(d, T, 0), eH = errors(d, T, 1); if (n + Math.max(eV, eH) > N) return; int mn = 999, mx = -999; long h = 1469598103934665603L;
            for (int i = 0; i < T; i++) { int x = X[d][i], y = H[d][i]; mn = Math.min(mn, Math.min(x, y)); mx = Math.max(mx, Math.max(x, y)); h = (h ^ (x * 64 + V[d][i] + (Up[d][i] ? 2 : 0) + (Ab[d][i] ? 4 : 0) + 4096)) * 1099511628211L; h ^= h >>> 29; }
            if (mx - mn > W || !memo.add(h)) return;
            for (int kind = 0; kind < 2; kind++) if ((kind == 0 ? eV : eH) > 0) for (int cl = (kind + par) & 1; cl < DR; cl += 2) { int c = collect(d, T, kind, cl), want = foodCl == cl && foodV == (kind == 0) ? 1 : 0; int[] col = kind == 0 ? V[d] : C[d], P = kind == 0 ? X[d] : H[d];
                for (int z = 0; z < c; z++) { int i0 = id[z]; if (col[i0] == want) { want ^= 1; continue; } int ip = z == 0 ? -1 : id[z - 1], pp = z == 0 ? mn + W + DR : P[ip], pc = P[i0];   // first error: a visit of colour "want" is missing between ip and i0
                    for (int p = pc; p <= pp; p += DR) { int x = kind == 0 ? p : want == 0 ? p - 1 : p + 1, y = want == 0 ? x + 1 : x - 1; if (Math.max(mx, Math.max(x, y)) - Math.min(mn, Math.min(x, y)) > W) continue; for (int i = 1; i <= T; i++) { if (Up[d][i - 1]) continue; if (p == pc && i > i0) break; if (z > 0 && p == pp && i <= ip) continue; insert(d, T, i, x, want, y); dfs(d + 1, T + 1, n + 1); } } return; } }
            emit(d, T); if (n < N) for (int x = mx - W - 1; x <= mn + W + 1; x++) if (Math.floorMod(x, 2) == par) for (int v = 0; v < 2; v++) { int y = v == 0 ? x + 1 : x - 1; if (Math.max(mx, Math.max(x, y)) - Math.min(mn, Math.min(x, y)) > W) continue; for (int i = 1; i <= T; i++) if (!Up[d][i - 1]) { insert(d, T, i, x, v, y); dfs(d + 1, T + 1, n + 1); } } }
        private void insert(int d, int T, int i, int x, int v, int y) { int e = d + 1; for (int j = 0, k = 0; j < T; j++, k++) { if (j == i) k++; put(e, k, X[d][j], V[d][j], H[d][j], C[d][j], Up[d][j], Ab[d][j]); } put(e, i, x, v, y, v, false, false); }
        private void emit(int d, int T) { int st = -1; for (int i = 0; i < T && st < 0; i++) if (!Ab[d][i]) st = i; int[] z = new int[2 * T]; int c = 0; for (int k = 0; k < T; k++) { int i = (st + k) % T, add = st + k >= T ? DR : 0; if (!Ab[d][i]) z[c++] = X[d][i] + add; if (!Up[d][i]) z[c++] = H[d][i] + add; } int[] r = canon(Arrays.copyOf(z, c)); if (outk.add(key(r))) out.add(r); } }

    /** Exact decision by the particle picture: heights before each crossing satisfy inequalities; a row exists if and only if they have a solution for some choice of types. */
    static class Exact {
        static final int NEG = -1000000; int q, m, best, par; int[] ty = new int[64], bo = new int[64], a, b, ch = new int[32]; boolean[] free = new boolean[64];
        static boolean raise(int[] x, int i, int v) { if (i < 0 || i >= x.length || v <= x[i] || v < NEG / 2) return false; x[i] = v; return true; }
        static int effect(int t, int l, int b) { return t == 2 ? (l == b ? -2 : 0) : (l == b ? -2 : l < b ? -4 : 0) * (t == 1 ? -1 : 1); }   // 0 two new particles at (b,b+1), 1 two vanish, 2 one hops from b to b+1
        int solve(int minp, int maxp) { int R = maxp + 14, lo = minp - 14, L = R + 7 - lo; int[][] h = new int[q][L]; for (int[] x : h) for (int l = 0; l < L; l++) x[l] = l + lo >= R ? (Math.floorMod(l + lo, 2) == par ? 1 : 0) : NEG;
            for (int it = 0, ch = 1; ch > 0; it++) { ch = 0; if (it > 400) return -1; for (int i = 0; i < q; i++) { int[] x = h[i]; int c = bo[i] - lo, t = ty[i]; if (raise(x, t == 0 ? c - 1 : c, (t == 0 ? x[c] : x[c - 1]) + 1)) ch++; if (raise(x, t == 1 ? c + 1 : c, (t == 1 ? x[c] : x[c + 1]) + 1)) ch++;
                    for (int l = 1; l < L; l++) if (raise(x, l, x[l - 1] - 1)) ch++; for (int l = L - 2; l >= 0; l--) if (raise(x, l, x[l + 1] - 1)) ch++;
                    int j = (i + 1) % q, sh = i + 1 == q ? DR : 0; int[] y = h[j]; for (int l = sh; l < L; l++) { int e = effect(t, l, c); if (x[l] > NEG / 2 && raise(y, l - sh, x[l] + e)) ch++; if (!free[j] && y[l - sh] > NEG / 2 && raise(x, l, y[l - sh] - e)) ch++; } }
                for (int[] x : h) if (x[R - lo] > 1 || x[R - lo + 1] > 1) return -1; }
            int g = 0; for (int i = 0; i < q; i++) { int j = (i + 1) % q, sh = i + 1 == q ? DR : 0; if (free[j]) for (int l = 4; l < L - 6; l++) if (h[j][l - sh] > NEG / 2 && h[i][l] > NEG / 2) g += (h[j][l - sh] - h[i][l] - effect(ty[i], l, bo[i] - lo)) / 2; } return g; }
        /** smallest number of upward crossings of the line below the next row, -1 if there is no such row */
        int next(int[] w) { m = w.length / 2; a = new int[m + 1]; b = new int[m]; int mn = 99999, mx = -99999; for (int k = 0; k < m; k++) { a[k] = w[2 * k]; b[k] = w[2 * k + 1]; mn = Math.min(mn, Math.min(a[k], b[k])); mx = Math.max(mx, Math.max(a[k], b[k])); } a[m] = a[0] + DR; par = Math.floorMod(a[0], 2); best = -1; rec(0, 0, mn - 2, mx + 2 + DR); return best; }
        private void rec(int k, int charge, int mn, int mx) { if (k == m) { if (charge != 0) return; int down = 0; q = 0; for (int i = 0; i < m; i++) { if (ch[i] == 0) { ty[q] = 2; bo[q] = Math.min(a[i + 1], b[i]); free[q++] = false; } else { down++; int d = (ch[i] - 1) & 1, u = (ch[i] - 1) >> 1; ty[q] = d; bo[q] = d == 0 ? b[i] - 1 : b[i]; free[q++] = false; ty[q] = u; bo[q] = u == 0 ? a[i + 1] - 1 : a[i + 1]; free[q++] = true; } } if (down == 0) return; int g = solve(mn, mx); if (g >= 0 && (best < 0 || g + down < best)) best = g + down; return; }
            if (Math.abs(a[k + 1] - b[k]) == 1) { ch[k] = 0; rec(k + 1, charge, mn, mx); } for (int c = 1; c <= 4; c++) { ch[k] = c; rec(k + 1, charge + (((c - 1) & 1) == 0 ? 1 : -1) + ((c - 1) >> 1 == 0 ? 1 : -1), mn, mx); } } }

    static void search(int N, int W, int food) throws Exception {
        long T0 = System.nanoTime(); int TH = Math.max(1, Math.min(8, Runtime.getRuntime().availableProcessors() / 2)); String[] line = {key(canon(parse("u1 d2 u1 d0 u1 d2 u3 d2"))), key(canon(parse("u0 d1 u0 d-1 u0 d3 u2 d3")))};   // the running line, two kinds of rows in turn
        ConcurrentHashMap<String, String> from = new ConcurrentHashMap<>(); ConcurrentHashMap<String, Integer> row = new ConcurrentHashMap<>(); from.put("0", ""); row.put("0", 0); List<String> cur = List.of("0"); AtomicInteger back = new AtomicInteger(); ConcurrentLinkedQueue<String> closed = new ConcurrentLinkedQueue<>(); boolean told = false; long total = 1; StringBuilder s = new StringBuilder("1");
        for (int d = 1; !cur.isEmpty(); d++) { final int dd = d; final List<String> c = cur; ConcurrentLinkedQueue<String> nx = new ConcurrentLinkedQueue<>(); AtomicInteger at = new AtomicInteger(); Thread[] th = new Thread[TH];
            for (int q = 0; q < TH; q++) { th[q] = new Thread(() -> { Machine f = new Machine(N, W); int j; while ((j = at.getAndIncrement()) < c.size()) { String k = c.get(j); int used = k.charAt(0) - '0'; for (int fo = -1; fo < (used < food ? 4 : 0); fo++) { int u2 = used + (fo >= 0 ? 1 : 0); for (int[] z : f.step(list(k.substring(1)), fo)) { String k2 = u2 + key(z); Integer r = row.putIfAbsent(k2, dd); if (r == null) { from.put(k2, (fo >= 0 ? "*" : " ") + k); nx.add(k2); } else if (r < dd) back.incrementAndGet(); } if (f.closes) closed.add(u2 + (fo >= 0 ? "*" : " ") + k); } } }); th[q].start(); } for (Thread t : th) t.join();
            cur = new ArrayList<>(nx); total += cur.size(); s.append(", ").append(cur.size());
            if (!told) for (int fl = 0; fl <= food; fl++) for (String l : line) if (!told && from.containsKey(fl + l)) { told = true; System.out.println("THE RUNNING LINE IS REACHED with " + fl + " black squares per cycle:"); chain(from, fl + l); } }
        System.out.printf("at most %d crossings, window %d columns: lists per row line from the top: %s; total %d; links back to an earlier line %d; running line %s; closed highways %d; complete, %.1f s%n", N, W, s, total, back.get(), told ? "reached" : "not reached", closed.size(), (System.nanoTime() - T0) / 1e9);
        if (!closed.isEmpty()) { String k = closed.stream().min(Comparator.comparingInt(z -> depth(from, z.substring(2)))).get(); System.out.println("a complete highway of drift (4,0) with " + k.charAt(0) + " black squares per cycle:"); chain(from, k.substring(2)); System.out.println("      (nothing below)"); } }
    static int depth(Map<String, String> from, String k) { int n = 0; while (!from.get(k).isEmpty()) { k = from.get(k).substring(1); n++; } return n; }
    static void chain(Map<String, String> from, String k) { ArrayList<String> L = new ArrayList<>(); while (true) { String p = from.get(k); L.add("      " + str(list(k.substring(1))) + (p.startsWith("*") ? "      <- one black square per cycle in the row above this line" : "")); if (p.isEmpty()) break; k = p.substring(1); } Collections.reverse(L); L.forEach(System.out::println); }

    /** random periodic rows, colours by counting earlier visits, compared with the machine */
    static void test() { Random R = new Random(1); Machine f = new Machine(6, 14); int n = 0, miss = 0; Set<String> seen = new HashSet<>(); long T0 = System.nanoTime(); while ((System.nanoTime() - T0) / 1e9 < 20) { int T = 2 + R.nextInt(8); int[] x = new int[T], v = new int[T], h = new int[T]; for (int i = 0; i < T; i++) x[i] = 2 * (R.nextInt(5) - 2) + (R.nextInt(3) == 0 ? 4 * (R.nextInt(3) - 1) : 0); for (int i = 0; i < T; i++) v[i] = earlier(x, i) & 1;
            for (int g = 0; g < 1 << T; g++) { boolean ok = true, any = false; for (int i = 0; i < T; i++) h[i] = x[i] + ((v[i] == 0) == ((g >> i & 1) == 0) ? 1 : -1); boolean[] up = new boolean[T]; for (int i = 0; i < T; i++) { int c = earlier(h, i) & 1; up[i] = h[i] > x[i] ? c == 1 : c == 0; if (up[i] != ((g >> ((i + 1) % T) & 1) == 1)) { ok = false; break; } any |= up[i]; } if (!ok || !any) continue;   // bit of g: comes from above
                int st = -1, su = -1, below = 0; for (int i = 0; i < T; i++) { if ((g >> i & 1) == 0) { below++; if (st < 0) st = i; } if (up[i] && su < 0) su = i; } if (below == 0 || below > 6 || Arrays.stream(x).max().getAsInt() - Arrays.stream(x).min().getAsInt() > 8) continue;
                ArrayList<Integer> A = new ArrayList<>(), B = new ArrayList<>(); for (int k = 0; k < T; k++) { int i = st + k, add = i >= T ? DR : 0; i %= T; if ((g >> i & 1) == 0) B.add(x[i] + add); if (!up[i]) B.add(h[i] + add); i = su + k; add = i >= T ? DR : 0; if (up[i % T]) { A.add(h[i % T] + add); A.add(x[(i + 1) % T] + (i + 1 >= T ? DR : 0)); } }
                int[] wa = canon(A.stream().mapToInt(z -> z).toArray()), wb = canon(B.stream().mapToInt(z -> z).toArray()); if (!seen.add(key(wa) + "|" + key(wb))) continue; n++; boolean hit = false; for (int[] z : f.step(wa, -1)) hit |= Arrays.equals(z, wb); if (!hit) miss++; } } System.out.println("random rows made directly from the rule: " + n + ", not found by the machine: " + miss); }
    static int earlier(int[] p, int i) { int n = 0; for (int j = 0; j < p.length; j++) if (Math.floorMod(p[j] - p[i], DR) == 0 && (p[j] > p[i] || (p[j] == p[i] && j < i))) n++; return n; }
    public static void main(String[] z) throws Exception { if (z.length > 0 && z[0].equals("test")) test(); else if (z.length > 1 && z[0].equals("next")) { int r = new Exact().next(parse(z[1])); System.out.println(r < 0 ? "no row can stand below this list" : "a row below exists, its lower line needs at least " + r + " crossings"); } else search(z.length > 0 ? Integer.parseInt(z[0]) : 6, z.length > 1 ? Integer.parseInt(z[1]) : 10, z.length > 2 ? Integer.parseInt(z[2]) : 0); }
}
