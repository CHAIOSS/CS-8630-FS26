"""'How to read this' panels, one per chart. Each runs right after its chart and reuses that cell's data."""
G = {}

G[1] = r'''fig, ax = reading_panel("Chart 1 · Kepler's third law", [
 ("Each tick is 10× the last", "Log axes space numbers by ratio, not difference: 0.1 → 1 → 10 → 100. Equal steps on the page mean equal multiplications."),
 ("Earth is the anchor", "1 AU from the Sun and 1 year per orbit: the point (1, 1). Read every other planet relative to it."),
 ("The slope is the law", "From Earth, go 10× farther out and the year gets 10^1.5 ≈ 31.6× longer. On log axes, rise ÷ run is the exponent: 1.5."),
 ("Straight line = power law", "If the points curved, T would not be a fixed power of a. They don't curve, from Mercury all the way out to Pluto."),
])
ax.loglog(planets.a_AU, planets.T_yr, "o", color=MUTED, ms=7)
aa = np.logspace(-0.6, 1.75, 50); ax.loglog(aa, aa**1.5, color=MUTED, lw=1, ls="--")
ax.plot([1, 10, 10], [1, 1, 10**1.5], color=ACCENT, lw=2)
ax.text(3.16, 0.7, "run: ×10", color=ACCENT, fontsize=9, ha="center")
ax.text(11.5, 4.5, "rise: ×31.6", color=ACCENT, fontsize=9)
ax.set_ylim(0.1, 600)
badge(ax, 3.16, 0.13, 1, 0, 0); badge(ax, 1, 1, 2, -22, 16); badge(ax, 10, 10**0.75, 3, 30, 14); badge(ax, 39.48, 247.9, 4, -26, 8)
ax.set(xlabel="distance from the Sun (AU, log)", ylabel="orbital period (years, log)")
plt.show()'''

G[2] = r'''fig, ax = reading_panel("Chart 2 · the fan of fate", [
 ("One line = one person flipping a coin", "Heads steps up, tails steps down. The orange line is a single walker, picked at random."),
 ("Darkness = how many walkers are there", "Faint lines stack up, so dark regions are where most walkers are at that moment."),
 ("Four times the time, twice the spread", f"At 250 flips the 95% band is ±{2*np.sqrt(250):.0f}. At 1,000 flips (4× longer) it is only ±{2*np.sqrt(1000):.0f} (2× wider). That's the √t law."),
 ("Why it matters", "Pure luck produces long runs away from zero. A trend in noisy data has to escape this fan before it means anything."),
])
for w in walks[:150]:
    ax.plot(t, w, color=INK, alpha=0.05, lw=0.6)
ax.plot(t, walks[5], color=ACCENT, lw=1.6)
for sgn in (1, -1):
    ax.plot(t, sgn * 2 * np.sqrt(t), color=MUTED, lw=1.2)
for tv in (250, 1000):
    ax.annotate("", (tv, 2*np.sqrt(tv)), (tv, -2*np.sqrt(tv)), arrowprops=dict(arrowstyle="<->", color=ACCENT, lw=1.5))
    ax.text(tv - 14, 2*np.sqrt(tv) + 5, f"±{2*np.sqrt(tv):.0f}", color=ACCENT, fontsize=9, ha="right")
badge(ax, 700, walks[5][699], 1, 0, 22); badge(ax, 520, 0, 2, 0, -38); badge(ax, 1000, 0, 3, -22, 0)
ax.set(xlim=(0, 1060), ylim=(-100, 100), xlabel="flips (time)", ylabel="position (heads − tails)")
plt.show()'''

G[3] = r'''fig, ax = reading_panel("Chart 3 · Simpson's paradox", [
 ("Look inside one color first", "Each color is one age group (shown here: the 30s). Within it, more exercise goes with LOWER cholesterol, so the solid line slopes down."),
 ("Now look at the dashed line", "Pool everyone and fit one line: it slopes UP. The same data now seems to say exercise raises cholesterol."),
 ("The hidden variable moves both axes", "The orange dots are the five group centers. Older groups sit up and to the right: here, older people exercise more AND have higher cholesterol. Age makes the pooled slope, not exercise."),
 ("The rule", "When the pooled trend and every subgroup trend disagree, find the variable that defines the groups before you believe either one."),
])
cents = []
for g in range(5):
    xg, yg = X[g*60:(g+1)*60], Y[g*60:(g+1)*60]
    ax.scatter(xg, yg, s=10, color=CAT[1] if g == 1 else "#C9D2D8", linewidths=0)
    cents.append((xg.mean(), yg.mean()))
x1, y1 = X[60:120], Y[60:120]; bg = np.polyfit(x1, y1, 1); xs = np.linspace(x1.min(), x1.max(), 5)
ax.plot(xs, np.polyval(bg, xs), color=CAT[1], lw=2.4)
xs = np.linspace(X.min(), X.max(), 5); ax.plot(xs, np.polyval(b, xs), color=INK, ls="--", lw=1.6)
cx, cy = zip(*cents); ax.plot(cx, cy, "o-", color=ACCENT, ms=7, lw=1, zorder=4)
badge(ax, xs[0] + 0.4, np.polyval(bg, xs[0] + 0.4) if False else cents[1][1] - 14, 1, 0, 0)
badge(ax, X.max() - 0.6, np.polyval(b, X.max() - 0.6), 2, 18, -18); badge(ax, *cents[3], 3, -24, 22)
ax.set(xlabel="exercise (hours per week)", ylabel="cholesterol (mg/dL)")
plt.show()'''

G[4] = r'''def settle(rv, warm=600, keep=64):
    x = 0.5
    for _ in range(warm): x = rv * x * (1 - x)
    out = []
    for _ in range(keep): x = rv * x * (1 - x); out.append(x)
    return np.unique(np.round(out, 4))
fig, ax = reading_panel("Chart 4 · the logistic map", [
 ("Each vertical slice is its own experiment", "Pick a growth rate r, run x → r·x·(1−x) for 600 steps, then plot every value it visits afterward. One column = one r."),
 ("One dot: it settles", "At r = 2.8 the value converges to a single number and stays there."),
 ("Two dots, then four: it oscillates", "At r = 3.2 it alternates between two values forever. At r = 3.5 it cycles through four. Each doubling arrives sooner than the last."),
 ("A smear: chaos", "At r = 3.9 it never repeats, so the column fills with every value it wanders through."),
 ("A gap in the smear: order returns", "Near r = 3.835 the chaos collapses into a clean 3-value cycle, then breaks up again."),
])
ax.plot(np.ravel(R)[::3], np.ravel(Xs)[::3], ",", color="#C9D2D8", alpha=0.6)
ax.axvline(3.2, color=ACCENT, lw=0.8, ls=":")
for rv in (2.8, 3.2, 3.5, 3.9, 3.835):
    v = settle(rv)
    ax.scatter(np.full(len(v), rv), v, s=18 if len(v) < 10 else 3, color=ACCENT, zorder=3)
badge(ax, 3.2, 0.06, 1, -20, 0)
badge(ax, 2.8, settle(2.8).max(), 2, 0, 22); badge(ax, 3.2, settle(3.2).max(), 3, -14, 20)
badge(ax, 3.5, settle(3.5).max(), 3, 0, 22); badge(ax, 3.9, 0.08, 4, 18, 0); badge(ax, 3.835, settle(3.835).max(), 5, -20, 16)
ax.set(xlim=(2.5, 4.0), ylim=(0, 1), xlabel="growth rate r", ylabel="long-run value of x"); ax.grid(False)
plt.show()'''

G[5] = r'''traj = [27]
while traj[-1] != 1:
    m = traj[-1]; traj.append(m // 2 if m % 2 == 0 else 3 * m + 1)
run = next((i for i in range(12000, N - 5) if len(set(steps[i:i + 5])) == 1), 12000)
fig, ax = reading_panel("Chart 5 · Collatz", [
 ("One dot = one starting number", f"Start at n, apply the rule until you hit 1, and the dot's height is the number of steps. n = 27 needs {steps[27]} steps and climbs as high as {max(traj):,} on the way (inset)."),
 ("Short horizontal strokes: neighbors agree", f"Runs of consecutive numbers often need exactly the same count. For example, n = {run:,} to {run + 4:,} all take {steps[run]} steps."),
 ("The floor is the powers of 2", f"16,384 = 2^14 halves straight down: {steps[16384]} steps. Nothing beats halving every time, so no dot falls below the orange curve log₂(n)."),
 ("No gaps along x", "Every n from 1 to 30,000 has a dot, which means every one of them reached 1. Nobody has proved this holds for ALL n."),
])
ax.scatter(nn, steps[1:], s=1, color="#C9D2D8", linewidths=0)
lx = np.arange(1, N + 1); ax.plot(lx, np.log2(lx), color=ACCENT, lw=1.4)
ax.scatter([27, 16384], [steps[27], steps[16384]], s=40, color=ACCENT, zorder=3)
ax.plot(range(run, run + 5), steps[run:run + 5], color=ACCENT, lw=3)
badge(ax, 27, steps[27], 1, 20, 14); badge(ax, run + 2, steps[run], 2, 0, 20); badge(ax, 16384, steps[16384], 3, 0, -20)
ins = ax.inset_axes([0.5, 0.67, 0.47, 0.3]); ins.plot(traj, color=INK, lw=1); ins.set_yscale("log")
ins.set_title("n = 27's path to 1", fontsize=8, loc="left"); ins.tick_params(labelsize=7); ins.grid(False)
ax.set(xlabel="starting number n", ylabel="steps to reach 1")
plt.show()'''

G[6] = r'''P100 = [(p, 100 - p) for p in range(2, 51) if sieve[p] and sieve[100 - p]]
i100 = int(np.where(n == 100)[0][0])
fig, ax = reading_panel("Chart 6 · Goldbach's comet", [
 ("One dot = one even number", f"Its height counts the ways to split it into two primes. 100 has {len(P100)}: " + ", ".join(f"{p}+{q}" for p, q in P100) + "."),
 ("The comet widens as n grows", "Bigger numbers have more primes below them, so there are more ways to pair up. The tail fans out instead of thinning."),
 ("Two bands, not one cloud", "Even numbers divisible by 3 (orange) get roughly twice as many pairs as their neighbors (blue). The coloring turns a texture into an explanation."),
 ("The bottom edge never touches zero", "A dot at y = 0 would disprove Goldbach's conjecture (1742). None appears, here or in any range ever checked."),
])
m = n <= 3000
for mask, col in [((n % 3 != 0) & m, CAT[0]), ((n % 3 == 0) & m, CAT[1])]:
    ax.scatter(n[mask], ways[mask], s=7, color=col, alpha=0.75, linewidths=0)
ax.scatter([100], [ways[i100]], s=70, facecolor="none", edgecolor=INK, lw=1.6, zorder=3)
j = int(np.where(n == 2400)[0][0])
badge(ax, 100, ways[i100], 1, 16, 24); badge(ax, 2900, ways[(n > 2850) & m].max(), 2, -10, 18)
badge(ax, 2400, ways[j], 3, -20, 14); badge(ax, 2402, ways[j + 1], 3, 16, -16); badge(ax, 150, 1, 4, 18, -4)
ax.set_title("zoomed to n ≤ 3,000", fontsize=9, color=MUTED, weight="normal")
ax.set(xlabel="even number n", ylabel="ways to write n as p + q")
plt.show()'''

G[7] = r'''fig, ax = reading_panel("Chart 7 · the butterfly effect", [
 ("Two runs of the same equations", "This chart (the right panel above) tracks the distance between two simulations whose starting points differ by 0.000000001."),
 ("Flat start: the twins agree", "For the first ~12 time units the gap stays near its tiny starting size. You couldn't tell the runs apart."),
 ("Straight climb: exponential growth", f"On a log y-axis each gridline is 100×. A straight line means the gap multiplies by a fixed factor per unit of time (×e about every {1/lam:.1f} units)."),
 ("The ceiling: the forecast is worthless", "The gap stops growing once it's as big as the attractor itself. From there on, the two runs are unrelated points on the butterfly."),
 ("The left panel: where the runs wander", "Each lobe is a regime. The path flips between lobes at moments no one can predict far ahead. That is the weather."),
])
ax.semilogy(tt, d, color=INK, lw=1)
ax.semilogy(tt[fit], np.exp(np.polyval(np.polyfit(tt[fit], np.log(d[fit]), 1), tt[fit])), color=ACCENT, lw=2.2)
badge(ax, 6, d[int(6 / 0.005)], 2, 0, 24)
badge(ax, tt[fit].mean(), np.exp(np.log(d[fit]).mean()), 3, -28, 12)
badge(ax, 46, np.median(d[-2500:]), 4, 0, -26)
ax.set(xlabel="time", ylabel="distance between twin runs (log)")
plt.show()'''

G[8] = r'''fig, ax = reading_panel("Chart 8 · the Mandelbrot set", [
 ("Every pixel is a number c", "Read the axes like a map: x is the real part, y the imaginary part. The pixel at (−1, 0) is c = −1."),
 ("Test it: start at 0 and repeat z → z² + c", "For c = −1 you get 0, −1, 0, −1, … It bounces forever and never escapes, so the pixel is dark."),
 ("For c = 0.5 it runs away", "0, 0.5, 0.75, 1.06, 1.63, 3.15, … Once it passes 2 it's gone for good. It escaped fast, so the pixel is light."),
 ("Color = how fast it escaped", "Dark = still bounded after 120 steps. The lighter the pixel, the sooner it fled. A log color scale keeps the slow-escaping edge visible."),
 ("The boundary is the interesting part", "Zoom in anywhere on the edge (e.g. near −0.75 + 0.1i) and new spirals and tiny copies appear. It never ends."),
])
ax.imshow(np.log1p(it), extent=[re[0], re[-1], im[0], im[-1]], origin="lower", cmap=SEQ, aspect="equal", alpha=0.55)
ax.scatter([-1, 0.5], [0, 0], s=36, color=ACCENT, zorder=5); ax.grid(False)
badge(ax, -1, 0, 2, 0, 28); badge(ax, 0.5, 0, 3, 0, 28); badge(ax, -0.75, 0.1, 5, -34, 34); badge(ax, -2.1, -0.9, 1, 0, 0)
ax.set(xlabel="real part of c", ylabel="imaginary part of c")
plt.show()'''

G[9] = r'''seq = a[:12]
fig, ax = reading_panel("Chart 9 · Recamán's sequence (first 11 steps)", [
 ("Start at 0. Step n is a jump of size n", "Step 1 jumps 1, step 2 jumps 2, step 3 jumps 3, … The jumps only get bigger."),
 ("Back if you can, forward if you must", "Jump backward if the landing spot is positive and unvisited. Otherwise jump forward. " + " → ".join(map(str, seq)) + " …"),
 ("Each arc is one jump", "An arc connects where you were to where you landed. Its width is the jump size, and its height (the y-axis) is half of that."),
 ("Above, below, above, …", "Arcs alternate sides only so they don't pile up: the side means nothing. Color means time: light = early, dark = late."),
])
for k in range(1, len(seq)):
    x0, x1 = seq[k - 1], seq[k]; c0, rr = (x0 + x1) / 2, abs(x1 - x0) / 2; up = k % 2 == 0
    ax.add_patch(Arc((c0, 0), 2 * rr, 2 * rr, theta1=0 if up else 180, theta2=180 if up else 360,
                     color=SEQ(0.35 + 0.6 * k / len(seq)), lw=2))
    if k >= 4:
        ax.text(c0, (rr + 0.4) if up else -(rr + 0.4), f"{'−' if x1 < x0 else '+'}{k}", ha="center",
                va="bottom" if up else "top", fontsize=8.5, color=INK)
ax.scatter(seq, np.zeros(len(seq)), s=20, color=INK, zorder=3)
ax.axhline(0, color=MUTED, lw=0.6); ax.set_xticks(sorted(set(seq)))
ax.set_xlim(-1, max(seq) + 1); ax.set_ylim(-7, 7); ax.set_aspect("equal")
badge(ax, 0.5, 0, 1, -6, 26); badge(ax, 4, 2, 2, 0, 22); badge(ax, 16.5, -3.5, 3, 0, -22)
ax.set(xlabel="value (the number line)", ylabel="arc radius")
plt.show()'''

G[10] = r'''show = [2019, 2020, 2021]; ys_ = {}
fig, ax = reading_panel("Chart 10 · Unknown Pleasures (three years shown)", [
 ("One line = one year, on its own baseline", "The year label marks where the line would sit on a perfectly average day for THAT year (dotted)."),
 ("Above the baseline = busier than usual", "Height is a ratio, not a count. The summer bump on 2019's line means its summer weeks ran well above 2019's own average."),
 ("The 2020 spike", f"May 31, 2020: {int(ALL['2020'].max()):,} reports, {ALL['2020'].max()/ALL['2020'].mean():.1f}× that year's daily average, during the unrest after George Floyd's murder."),
 ("Lines hide what's behind them", "Each ridge is filled white, so the 2020 spike blocks the 2019 line behind it. That occlusion is what keeps 22 lines from turning into spaghetti."),
 ("Compare shapes, not levels", "Each year is divided by its own average. You can compare summer swells across years, but not total crime. That's the trade."),
])
for i, yr in enumerate(show):
    s = ALL[str(yr)].iloc[:365]; v = (s.rolling(7, center=True, min_periods=1).mean() / s.mean()).to_numpy()
    base = (len(show) - 1 - i) * gap; xs = np.arange(1, len(v) + 1); yv = base + (v - 1) * H; ys_[yr] = (base, yv)
    ax.axhline(base, color=MUTED, lw=0.8, ls=":", zorder=i * 2)
    ax.fill_between(xs, -5, yv, color="white", zorder=i * 2)
    ax.plot(xs, yv, color=ACCENT if yr == 2020 else INK, lw=1.5, zorder=i * 2 + 1)
ax.set_yticks([ys_[y][0] for y in show], show)
pk = int(np.argmax(ys_[2020][1]))
badge(ax, 8, ys_[2021][0], 1, 0, -20); badge(ax, 200, ys_[2019][1][199], 2, 0, 22)
badge(ax, pk + 1, ys_[2020][1][pk], 3, 26, 0); badge(ax, pk - 4, ys_[2019][0] + 0.15, 4, -30, 16)
month_starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335]
ax.set_xticks(month_starts, list("JFMAMJJASOND")); ax.set_xlim(1, 365); ax.set_ylim(-0.9, 2.6); ax.grid(False)
ax.set(xlabel="day of year")
plt.show()'''

G[11] = r'''fig, ax = reading_panel("Chart 11 · today vs tomorrow (zoomed)", [
 ("One gray speck = one pair of days", "x = how busy today was, y = how busy tomorrow was, both relative to the surrounding month (1.0 = typical)."),
 ("The diagonal = tomorrow repeats today", "Above the dotted line, tomorrow was busier than today. Below it, quieter."),
 ("The gray cloud is noise", "Most days land within about ±10% of typical, in every direction. That spread is bigger than the weekly effect."),
 ("The loop is the week", "Each colored point is the MEDIAN for one weekday pair. Thu→Fri sits high (Friday is busy) and Sat→Sun sits low (Sunday is quiet). Follow the loop to walk through the week."),
])
ax.hexbin(df.today, df.tomorrow, gridsize=36, extent=(0.85, 1.15, 0.85, 1.15), cmap=gray, mincnt=1, linewidths=0, alpha=0.7)
ax.plot([0.85, 1.15], [0.85, 1.15], color=MUTED, ls=":", lw=0.9)
ax.plot(cent.today.values[loop], cent.tomorrow.values[loop], color=INK, lw=1.4, zorder=3)
for d_ in range(7):
    ax.scatter(cent.today[d_], cent.tomorrow[d_], s=90, color=CAT[d_], edgecolor="white", lw=1.5, zorder=4)
ax.set(xlim=(0.85, 1.15), ylim=(0.85, 1.15), xlabel="today ÷ 29-day median", ylabel="tomorrow ÷ 29-day median"); ax.set_aspect("equal")
badge(ax, 0.88, 0.92, 1, 0, 0); badge(ax, 1.12, 1.12, 2, -22, 4); badge(ax, 1.09, 0.89, 3, 0, 0)
badge(ax, cent.today[3], cent.tomorrow[3], 4, -24, 14)
plt.show()'''

G[12] = r'''t0 = "THEFT"; ys0 = [y for y in YEARS if y in arrest[t0] and arrest[t0][y][1] > 0]
vx0 = np.array([arrest[t0][y][1] for y in ys0], float); ry0 = np.array([arrest[t0][y][0] / arrest[t0][y][1] * 100 for y in ys0])
fig, ax = reading_panel("Chart 12 · comet chart (theft only)", [
 ("Follow one comet", f"This is theft alone. Each year from {ys0[0]} to {ys0[-1]} is a point, and the line joins the years in order."),
 ("The tail is the past", f"Faint and thin = early. In {ys0[0]}, theft had {vx0[0]:,.0f} reports, and {ry0[0]:.0f}% of them recorded an arrest."),
 ("The head is now", f"The bold dot is {ys0[-1]}: {vx0[-1]:,.0f} reports, {ry0[-1]:.1f}% with an arrest."),
 ("Direction is the story", "Moving left = fewer reports. Moving down = a smaller share ending in arrest. Theft moved down and left: reported less AND cleared less often."),
 ("Log axes compare ratios", "Equal distances mean equal multiplications. That's why one chart can hold comets for crimes of very different sizes."),
])
pts = np.column_stack([vx0, ry0]); segs = np.stack([pts[:-1], pts[1:]], 1)
rgba = np.array([to_rgba(CAT[0], a_) for a_ in np.linspace(0.12, 1, len(segs))])
ax.add_collection(LineCollection(segs, colors=rgba, linewidths=np.linspace(0.8, 3.4, len(segs))))
ax.scatter(vx0[-1], ry0[-1], s=80, color=CAT[0], edgecolor="white", lw=1.5, zorder=3)
ax.set_xscale("log"); ax.set_yscale("log"); ax.autoscale_view()
ax.set_xlim(vx0.min() * 0.8, vx0.max() * 1.25); ax.set_ylim(ry0.min() * 0.7, ry0.max() * 1.4)
ax.yaxis.set_minor_formatter(NullFormatter())
badge(ax, vx0[len(vx0) // 2], ry0[len(ry0) // 2], 1, 0, 26); badge(ax, vx0[0], ry0[0], 2, 22, 16)
badge(ax, vx0[-1], ry0[-1], 3, -24, -14)
ax.annotate("", xy=(vx0.min() * 0.95, ry0.min() * 0.8), xytext=(vx0.min() * 1.6, ry0.min() * 0.8 * 1.25),
            arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.6))
badge(ax, vx0.min() * 1.25, ry0.min() * 0.88, 4, 18, 14)
ax.set(xlabel="reports per year (log)", ylabel="% with an arrest (log)")
plt.show()'''

G[13] = r'''s0 = mseries("THEFT"); lv = s0.rolling(12).mean(); yy = (lv / lv.shift(12) - 1) * 100
d0 = pd.DataFrame({"lvl": lv, "yoy": yy}).dropna(); lo_i = d0.yoy.idxmin()
fig, ax = reading_panel("Chart 13 · phase portraits (theft only)", [
 ("x = how much; y = how fast it's changing", "x is the 12-month average of monthly reports. y is the % change from a year earlier, which makes it the x-axis's own speed."),
 ("The rule: below zero moves left, above zero moves right", "A shrinking series MUST travel left and a growing one MUST travel right. Distance from the dotted line is the speed."),
 ("2003 → 2019: a slow slide", f"Theft hugs −5% to −10% for years, drifting from about {d0.lvl.iloc[0]:,.0f} to {d0.lvl['2019-12-01']:,.0f} reports a month."),
 ("2020: the crash", f"The pandemic drives it down to {d0.yoy.min():.0f}% in {lo_i:%b %Y}, the lowest point, at about {d0.lvl[lo_i]:,.0f} a month."),
 ("2021–22: the rebound, and a base effect", f"It swings up to {d0.yoy.iloc[-1]:+.0f}%, but against a collapsed year. 2022 theft is still far below 2003."),
])
pts = d0.to_numpy(); segs = np.stack([pts[:-1], pts[1:]], 1)
ax.add_collection(LineCollection(segs, colors=SEQ(np.linspace(0.25, 1, len(segs))), linewidths=1.8))
ax.autoscale(); ax.axhline(0, color=MUTED, lw=0.9, ls=":")
ax.text(d0.lvl.max() * 0.97, -3, "← shrinking: must move left", color=MUTED, fontsize=8.5, ha="right", va="top")
ax.text(d0.lvl.min() * 1.03, 3, "growing: must move right →", color=MUTED, fontsize=8.5, ha="left", va="bottom")
badge(ax, d0.lvl.max() * 0.9, 0, 2, 0, 26)
badge(ax, *d0.loc["2010-06-01"], 3, 0, -24); badge(ax, d0.lvl[lo_i], d0.yoy[lo_i], 4, 24, 0)
badge(ax, *d0.iloc[-1], 5, 24, 0)
ax.set(xlabel="12-month average (reports/month)", ylabel="year-over-year change (%)")
plt.show()'''

G[14] = r'''mx = ty.season_amp.median(); T_ = ty.set_index("type")
fig, ax = reading_panel("Chart 14 · a crime typology", [
 ("One bubble = one crime type", "Bubble area is total reports. That's context, not the point."),
 ("x = how much it follows the seasons", f"Battery's busiest and quietest months differ by about {T_.season_amp['Battery']:.0f}% of a typical month. Far right = strongly seasonal; far left = indifferent to weather."),
 ("y = how much it changed in 20 years", "0 = the same in 2020–22 as in 2001–03. −50 = half as many reports. +100 = doubled."),
 ("The quadrants are the typology", "The corner a type lands in is its category. The dividing lines here are the median seasonal swing and zero change."),
 ("A real catch", "The first draft showed sexual assault at −100%. That was a 2019 category rename, not a trend. Check the categories before you trust a change."),
])
ax.scatter(ty.season_amp, ty.change, s=np.sqrt(ty.total) / 3, color="#C9D2D8", edgecolor="white", lw=1)
ax.axvline(mx, color=MUTED, lw=0.9, ls=":"); ax.axhline(0, color=MUTED, lw=0.9)
yl = ax.get_ylim(); xl = ax.get_xlim()
for (qx, qy, ha, va, lab) in [(xl[1], yl[1], "right", "top", "seasonal · growing"), (xl[0], yl[1], "left", "top", "steady · growing"),
                              (xl[1], yl[0], "right", "bottom", "seasonal · shrinking"), (xl[0], yl[0], "left", "bottom", "steady · shrinking")]:
    ax.text(qx, qy, lab, ha=ha, va=va, fontsize=9, color=ACCENT, weight="bold")
for nm in ("Battery", "Theft"):
    ax.scatter(T_.season_amp[nm], T_.change[nm], s=np.sqrt(T_.total[nm]) / 3, color=CAT[0], edgecolor="white", lw=1.2, zorder=3)
    ax.annotate(nm, (T_.season_amp[nm], T_.change[nm]), xytext=(8, -12), textcoords="offset points", fontsize=8.5)
badge(ax, T_.season_amp["Theft"], T_.change["Theft"], 1, -26, 16); badge(ax, T_.season_amp["Battery"], T_.change["Battery"], 2, 22, 18)
badge(ax, xl[0] + (xl[1] - xl[0]) * 0.3, 0, 3, 0, 18)
ax.set(xlabel="seasonal swing (% of a typical month)", ylabel="change, 2001–03 → 2020–22 (%)")
plt.show()'''

G[15] = r'''pN, pB = HW["NARCOTICS"].sum(0), HW["BURGLARY"].sum(0); H_ = hr.set_index("type")
clock = lambda h: f"{int(round(h)) % 12 or 12} {'am' if round(h) % 24 < 12 else 'pm'}"
fig, ax = reading_panel("Chart 15 · peak hour and sharpness", [
 ("Why not just average the hours?", "Clock hours wrap around. The plain average of 11 pm and 1 am is noon, which is wrong. Treat hours as directions on a clock and the average is midnight, which is right. That's circular statistics."),
 ("x = the peak hour", f"Where the averaged clock hand points. Narcotics averages {clock(H_.peak_hour['Narcotics'])}. The axis wraps: the right edge is the left edge."),
 ("y = how sharply it peaks (R)", f"The length of that averaged hand. Narcotics (R = {H_.R['Narcotics']:.2f}) is reported in a tighter window than burglary (R = {H_.R['Burglary']:.2f}), which is spread across the day."),
 ("This panel shows the two clocks behind those dots", "Each curve is the share of reports falling in each hour. A tall, narrow hump gives a high R, a flat line gives R near 0 (dotted), and the vertical lines mark each type's x value."),
])
ax.plot(range(24), pN / pN.sum() * 100, color=CAT[2], lw=2.4, label=f"Narcotics (R = {H_.R['Narcotics']:.2f})")
ax.plot(range(24), pB / pB.sum() * 100, color=CAT[6], lw=2.4, label=f"Burglary (R = {H_.R['Burglary']:.2f})")
ax.axhline(100 / 24, color=MUTED, lw=1, ls=":"); ax.text(0.3, 100 / 24 + 0.12, "perfectly flat: R = 0", color=MUTED, fontsize=8.5)
for nm, col in (("Narcotics", CAT[2]), ("Burglary", CAT[6])):
    ax.axvline(H_.peak_hour[nm], color=col, lw=1, ls="--")
ax.legend(loc="upper left", fontsize=9)
ax.set_xticks([0, 6, 12, 18, 23], ["midnight", "6am", "noon", "6pm", "11pm"]); ax.set_xlim(0, 23)
badge(ax, H_.peak_hour["Narcotics"], ax.get_ylim()[1] * 0.92, 2, 22, 0); badge(ax, 19.5, pN[19] / pN.sum() * 100, 3, 18, 12)
ax.set(xlabel="hour of report", ylabel="share of that type's reports (%)")
plt.show()'''

G[16] = r'''big = (e1 + e3) >= 400
ib = np.unravel_index(np.nanargmax(np.where(big, val, np.nan)), val.shape)
iw = np.unravel_index(np.nanargmin(np.where(big, val, np.nan)), val.shape)
cell = lambda ij: (LON0 + (ij[1] + 0.5) * (LON1 - LON0) / 200, LAT0 + (ij[0] + 0.5) * (LAT1 - LAT0) / 200)
pct = lambda e, ij: e[ij] / e.sum() * 100
fig, ax = reading_panel("Chart 16 · where crime moved", [
 ("Each square is a ~200 m cell of the city", "The axes are real longitude and latitude, and Lake Michigan is the empty right edge."),
 ("Color compares SHARES, not counts", "Crime fell almost everywhere, so the question is different: did this cell's slice of the citywide total grow or shrink?"),
 ("Orange = gained share", f"This cell held {pct(e1, ib):.2f}% of the city's mapped reports in 2001–08 and {pct(e3, ib):.2f}% in 2017–23. Its share grew ×{pct(e3, ib) / pct(e1, ib):.1f}."),
 ("Blue = lost share", f"This cell went from {pct(e1, iw):.2f}% to {pct(e3, iw):.2f}% of the city's reports."),
 ("Gray = same share; white = too few reports", "Cells with fewer than 40 reports across both eras are hidden rather than guessed."),
])
ax.imshow(val, origin="lower", extent=[LON0, LON1, LAT0, LAT1], cmap=DIV, norm=TwoSlopeNorm(0, -2, 2),
          aspect=1 / np.cos(np.radians(41.84)), interpolation="nearest", alpha=0.7); ax.grid(False)
badge(ax, *cell(ib), 3, 30, 20); badge(ax, *cell(iw), 4, -30, -20); badge(ax, -87.58, 41.98, 1, 0, 0)
ax.set(xlabel="longitude", ylabel="latitude")
plt.show()'''

G[17] = r'''col_i = int(np.argmin(np.abs(np.array(T) - 2010.5)))
j7, j35 = int(np.argmin(np.abs(periods - 7))), int(np.argmin(np.abs(periods - 3.5)))
fig, ax = reading_panel("Chart 17 · a spectrogram", [
 ("This panel is ONE column of the spectrogram, turned sideways", f"It's the year centered on {T[col_i]:.1f}, with rhythm length on x and strength on y. The spectrogram stacks {len(T)} of these columns side by side."),
 ("A peak = a rhythm that repeats", "The tall peak at 7 days is the week: crime rises and falls on a weekly cycle."),
 ("The echo at 3.5 days", "The weekly pattern isn't a smooth wave. Friday spikes and Sunday dips, and any lopsided cycle also leaves energy at half its period. So 3.5 days is the week's echo, not a separate habit."),
 ("Back on the spectrogram", "Each column like this becomes a vertical strip of color, dark where the peaks are. A dark band running all 22 years means the weekly rhythm never went away."),
])
ax.plot(periods, P[:, col_i], color=INK, lw=1.8, marker="o", ms=3)
ax.set_xscale("log"); ax.set_xticks([2, 3.5, 7, 10], ["2", "3.5", "7", "10"]); ax.xaxis.set_minor_formatter(NullFormatter())
ax.axhline(0, color=MUTED, lw=0.8, ls=":")
badge(ax, periods[j7], P[j7, col_i], 2, 0, 22); badge(ax, periods[j35], P[j35, col_i], 3, 0, 22)
ax.set(xlabel="rhythm length (days, log)", ylabel="strength vs. that year's median (log₂)")
plt.show()'''

G[18] = r'''it_ = int(np.argmax(tx_s[ok])); bx, by = tx_s[ok][it_], hy_s[ok][it_]
ih_ = int(np.argmax(hy_s[ok])); hx2, hy2 = tx_s[ok][ih_], hy_s[ok][ih_]
fig, ax = reading_panel("Chart 18 · two Chicagos", [
 ("One dot = one police beat", f"Beat {kk[it_]} has the most theft: {bx:.2f}% of all the city's thefts but only {by:.2f}% of its homicides. Beat {kk[ih_]} has the most homicide: {hy2:.2f}% of homicides, {hx2:.2f}% of thefts."),
 ("The diagonal = same share of both", "A beat on the dashed line holds the same slice of the city's theft as of its homicide. Above the line is homicide-heavy; below is theft-heavy."),
 ("Log axes: each gridline is 10×", "That spreads out the many small beats, so 0.01% to 0.1% gets as much room as 0.1% to 1%."),
 ("No tilt = no relationship", f"If theft-heavy beats were also homicide-heavy, the cloud would tilt along the diagonal. It doesn't (r = {r:.2f}), so knowing one share tells you nothing about the other."),
 ("The bottom rows are whole numbers", "Beats with exactly 1, 2, or 3 homicides in 22 years line up as horizontal rows."),
])
ax.plot([lo_, hi_], [lo_, hi_], color=MUTED, lw=1, ls="--")
ax.scatter(tx_s[ok], hy_s[ok], s=18, color="#C9D2D8", linewidths=0)
ax.scatter([bx, hx2], [by, hy2], s=60, color=CAT[0], edgecolor="white", lw=1.4, zorder=3)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(lo_, hi_); ax.set_ylim(lo_, hi_); ax.set_aspect("equal")
badge(ax, bx, by, 1, 18, -16); badge(ax, hx2, hy2, 1, -22, 10); badge(ax, lo_ * 4, lo_ * 4, 2, -18, 14)
badge(ax, np.median(tx_s[ok]), hy_s[ok].min(), 5, 30, 10)
ax.set(xlabel="share of thefts (%, log)", ylabel="share of homicides (%, log)")
plt.show()'''

G[19] = r'''fd = first_digits(fams["monthly counts per type"]); obs = np.array([(fd == i).mean() for i in d]) * 100
fig, ax = reading_panel("Chart 19 · Benford's law", [
 ("The gray curve is the prediction", "In counts that span many sizes, about 30.1% start with 1, 17.6% with 2, and so on, down to only 4.6% starting with 9."),
 ("Each dot is what was observed", f"For example, {obs[0]:.1f}% of the monthly counts start with 1, and {obs[-1]:.1f}% start with 9."),
 ("On the curve = conforms; off = look closer", "Auditors use this to flag invented numbers, because people who make up figures spread their digits too evenly."),
 ("Why it happens (the strip below)", "On a log scale from 1 to 10, the stretch where numbers start with 1 (1 to 2) takes 30.1% of the length, and the 9 stretch takes only 4.6%. Anything that grows by multiplying spends its time in proportion to those widths."),
])
ax.plot(d, benford, color=MUTED, lw=6, alpha=0.35, solid_capstyle="round")
ax.plot(d, obs, "o", ms=9, color=CAT[1], markeredgecolor="white", markeredgewidth=1.5)
badge(ax, 1, benford[0], 1, 26, 14); badge(ax, 1, obs[0], 2, 26, 4)
ins = ax.inset_axes([0.28, 0.5, 0.68, 0.16])
for k in range(1, 10):
    ins.barh(0, np.log10(k + 1) - np.log10(k), left=np.log10(k), color=SEQ(0.25 + 0.07 * k), edgecolor="white")
    ins.text((np.log10(k) + np.log10(k + 1)) / 2, 0, str(k), ha="center", va="center", fontsize=8, color="white" if k > 3 else INK)
ins.set_xlim(0, 1); ins.set_yticks([]); ins.set_xticks([0, 1], ["1", "10"]); ins.tick_params(labelsize=7); ins.grid(False)
ins.set_title("a log scale from 1 to 10: each digit's share of the length", fontsize=8, loc="left")
badge(ax, 9.3, 33, 4, 0, 0)
ax.set_xticks(d); ax.set(xlabel="leading digit", ylabel="share with that leading digit (%)", ylim=(0, 42))
plt.show()'''

G[20] = r'''fig, ax = reading_panel("Chart 20 · the week's DNA", [
 ("One line = one weekday, across 22 years", "For each year, add up all reports and ask what share fell on Mondays, on Tuesdays, and so on. The seven shares add up to 100%."),
 ("The dotted line is 'no weekly rhythm'", "If every day of the week were alike, each would hold 1/7 = 14.29%."),
 ("Friday stays on top", f"Friday holds about 15% of each year's reports and was the busiest day in {fri_top} of 22 years."),
 ("Sunday is the story", f"Sunday climbs from {sun0:.1f}% (2001–05) to {sun1:.1f}% (2018–22). Sunday now gets about {(sun1 / sun0 - 1) * 100:.0f}% more of the week's crime than it used to."),
 ("Mind the zoomed y-axis", "The axis spans only about 2 percentage points so small differences show. For comparing shares that's honest, and the dotted line keeps the scale anchored."),
])
ax.axhline(100 / 7, color=MUTED, lw=1, ls=":")
for d_ in range(7):
    if d_ not in emph:
        ax.plot(sh.index, sh[d_], color="#DDE2E6", lw=1)
for d_, col in emph.items():
    ax.plot(sh.index, sh[d_], color=col, lw=2.6)
ax.text(2022.3, sh[4].iloc[-1], "Fri", fontsize=9.5, weight="bold", va="center"); ax.text(2022.3, sh[6].iloc[-1], "Sun", fontsize=9.5, weight="bold", va="center")
badge(ax, 2003, sh.loc[2003, 2], 1, 0, 22); badge(ax, 2020.5, 100 / 7, 2, 0, -18)
badge(ax, 2010, sh.loc[2010, 4], 3, 0, 18); badge(ax, 2003, sh.loc[2003, 6], 4, 0, -20)
ax.set_xlim(2001, 2023.6); ax.set(xlabel="year", ylabel="share of the year's reports (%)")
plt.show()'''
