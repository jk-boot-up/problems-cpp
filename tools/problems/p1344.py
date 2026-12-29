"""1344. Angle Between Hands of a Clock"""

PROBLEM = dict(
    num=1344,
    slug='angle-between-hands-of-a-clock',
    title='Angle Between Hands of a Clock',
    diff='Medium',
    topic='Math',
    spec=r"""
Given `hour` (1–12) and `minutes` (0–59), return the smaller angle in degrees between the hour and minute hands.

**Example**
```
hour = 12, minutes = 30 → 165
hour = 3,  minutes = 30 → 75
hour = 3,  minutes = 15 → 7.5
```

**Constraints**
* answers within `10^-5` are accepted
""",
    test=r"""
static ClockAngle solution;

TEST(examples) {
    expectNear(165.0, solution.angleClock(12, 30), 1e-5);
    expectNear(75.0, solution.angleClock(3, 30), 1e-5);
    expectNear(7.5, solution.angleClock(3, 15), 1e-5);
    expectNear(0.0, solution.angleClock(12, 0), 1e-5);
    expectNear(76.5, solution.angleClock(1, 57), 1e-5);
}
""",
    versions=[
        dict(
            name='Move the clock minute by minute',
            idea='Start both hands at 12 and turn them until the time is reached.',
            approach=r"""
**Simulation in half degrees.** Per minute, the minute hand moves 12 half degrees and the hour hand 1 half degree; a full turn has 720. Using whole numbers avoids rounding. After `60 · hour + minutes` steps, compare both positions.

* Time: **O(1)** — at most 779 steps.
* Space: **O(1)**
""",
            code=r"""
class ClockAngle {
public:
    double angleClock(int hour, int minutes) {
        int minuteHand = 0, hourHand = 0;  // in half degrees
        for (int i = 0; i < 60 * hour + minutes; ++i) {
            minuteHand = (minuteHand + 12) % 720;
            hourHand = (hourHand + 1) % 720;
        }
        int diff = std::abs(hourHand - minuteHand);
        return std::min(diff, 720 - diff) / 2.0;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(h, m) {
  const P = (d, r) => ({ x: 150 + r * Math.sin(d * Math.PI / 180), y: 130 - r * Math.cos(d * Math.PI / 180) }), V = t => A.graph('clock', [{ id: 'c', label: '·', x: 150, y: 130 }, { id: 'M', ...P(t * 6 % 360, 95) }, { id: 'H', ...P(t / 2 % 360, 55) }], [['c', 'M'], ['c', 'H']], { hl: { M: 'cur', H: 'alt' } }), W = t => A.vars({ minutes: t, 'minute hand': t * 12 % 720, 'hour hand': t % 720 }); A.step('Both hands begin at 12. Positions are counted in half degrees.', V(0), W(0)); for (let k = 1; k <= h; k++) A.step(`After ${k} hour${k > 1 ? 's' : ''}: the minute hand is back at 12.`, V(60 * k), W(60 * k)); const T = 60 * h + m; for (let q = 15; q < m; q += 15) A.step(`${q} minutes later.`, V(60 * h + q), W(60 * h + q)); A.step(`The time ${h}:${String(m).padStart(2, '0')} is reached.`, V(T), W(T)); const d = Math.abs(T % 720 - T * 12 % 720), r = Math.min(d, 720 - d); A.step(`${d} or ${720 - d} half degrees: the smaller one is ${r}.`, A.vars({ difference: d, 'other way': 720 - d })); A.step(`${r / 2} degrees.`, A.text('Result', r / 2, 'ok'));
}
A.scenario('Quarter past three', '3:15', () => run(3, 15));
A.scenario('Half past twelve', '12:30', () => run(12, 30));
""",
        ),
        dict(
            name='Position of each hand',
            idea="Compute both angles from 12 o'clock and take the smaller way around.",
            approach=r"""
**Degrees per minute.** The minute hand moves 6° per minute. The hour hand moves 30° per hour plus 0.5° per minute. The difference `d` and `360 - d` are the two angles between the hands; return the smaller one.

* Time: **O(1)** — a few operations.
* Space: **O(1)**
""",
            code=r"""
class ClockAngle {
public:
    double angleClock(int hour, int minutes) {
        double minuteHand = minutes * 6, hourHand = hour % 12 * 30 + minutes * 0.5;
        double diff = std::abs(hourHand - minuteHand);
        return std::min(diff, 360 - diff);
    }
};
""",
            trace=r"""
function run(h, m) {
  const P = (d, r) => ({ x: 150 + r * Math.sin(d * Math.PI / 180), y: 130 - r * Math.cos(d * Math.PI / 180) }), hh = h % 12 * 30 + m / 2, mm = m * 6; const nodes = [{ id: 'c', label: '·', x: 150, y: 130 }], E = [];
  A.step(`The time is ${h}:${String(m).padStart(2, '0')}. Measure both hands from 12 o'clock.`, A.graph('clock', nodes.concat({ id: '12', x: 150, y: 20 }), []));
  nodes.push({ id: 'M', ...P(mm, 95) }); E.push(['c', 'M']); A.step(`Minute hand: ${m} × 6 = ${mm} degrees.`, A.graph('clock', nodes, E, { hl: { M: 'cur' } }), A.vars({ 'minute hand': mm }));
  nodes.push({ id: 'H', ...P(hh, 58) }); E.push(['c', 'H']); A.step(`Hour hand: ${h % 12} × 30 + ${m} × 0.5 = ${hh} degrees.`, A.graph('clock', nodes, E, { hl: { H: 'alt' } }), A.vars({ 'minute hand': mm, 'hour hand': hh }));
  const d = Math.abs(hh - mm); A.step(`The difference is ${d}; the other way around is ${360 - d}.`, A.graph('clock', nodes, E, { hl: { H: 'alt', M: 'cur' } }), A.vars({ difference: d, 'other way': 360 - d })); A.step(`The smaller angle is ${Math.min(d, 360 - d)} degrees.`, A.text('Result', Math.min(d, 360 - d), 'ok'));
}
A.scenario('Half past twelve', '12:30', () => run(12, 30));
A.scenario('Not zero at quarter past three', '3:15', () => run(3, 15));
A.scenario('The other way is shorter', '11:05', () => run(11, 5));
""",
        ),
    ],
)
