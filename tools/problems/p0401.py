"""401. Binary Watch"""

PROBLEM = dict(
    num=401,
    slug='binary-watch',
    title='Binary Watch',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
A binary watch shows the hour (0–11) with 4 lamps and the minute (0–59) with 6 lamps. Return all times with exactly `turnedOn` lamps on, in any order. The hour has no leading zero, the minute always two digits.

**Example**
```
turnedOn = 1 → ["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
turnedOn = 9 → []
```

**Constraints**
* `0 <= turnedOn <= 10`
""",
    test=r"""
static BinaryWatch solution;

TEST(examples) {
    expectEqual(std::set<std::string>{"0:01", "0:02", "0:04", "0:08", "0:16", "0:32", "1:00", "2:00", "4:00", "8:00"},
                asSet(solution.readBinaryWatch(1)));
    expectEqual({}, solution.readBinaryWatch(9));
    expectEqual({"0:00"}, solution.readBinaryWatch(0));
    expectEqual(44, std::ssize(solution.readBinaryWatch(2)));
}
""",
    versions=[
        dict(
            name='Choose the lamps',
            idea='Switch on lamps one by one and keep only valid times.',
            approach=r"""
**Backtracking.** The ten lamps stand for the values 8, 4, 2, 1 hours and 32 … 1 minutes. Go through them in order, so that each selection appears once. As soon as the hour exceeds 11 or the minute 59, stop.

* Time: **O(1)** — at most `2^10` selections.
* Space: **O(1)** — recursion depth of at most ten.
""",
            code=r"""
class BinaryWatch {
    inline static const std::vector<int> LAMPS = {8, 4, 2, 1, 32, 16, 8, 4, 2, 1};

public:
    std::vector<std::string> readBinaryWatch(int turnedOn) {
        std::vector<std::string> out;
        choose(0, turnedOn, 0, 0, out);
        return out;
    }

private:
    void choose(int from, int left, int hour, int minute, std::vector<std::string>& out) {
        if (hour > 11 || minute > 59) return;
        if (left == 0) {
            out.push_back(std::to_string(hour) + (minute < 10 ? ":0" : ":") + std::to_string(minute));
            return;
        }
        for (int i = from; i < std::ssize(LAMPS); ++i) {
            if (i < 4) choose(i + 1, left - 1, hour + LAMPS[i], minute, out);
            else choose(i + 1, left - 1, hour, minute + LAMPS[i], out);
        }
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(k) {
  const L = [8, 4, 2, 1, 32, 16, 8, 4, 2, 1], O = []; let n = 0, w = 0; A.step('Four lamps for the hour, six for the minute.', A.arr('lamps', L, { hl: { 0: 'alt', 1: 'alt', 2: 'alt', 3: 'alt' } })); const f = (s, l, h, m) => { const b = h > 11 || m > 59; if (b || !l) { if (b) w++; else n++; const t = `${h}:${String(m).padStart(2, '0')}`; if (n + w <= 40) A.step(b ? `${h > 11 ? `Hour ${h}` : `Minute ${m}`} is not possible.` : `${t} is a valid time.`, A.arr('lamps', L, { hl: Object.fromEntries(O.map(i => [i, b ? 'bad' : 'ok'])) }), A.vars({ found: n })); return; } for (let i = s; i < 10; i++) { O.push(i); f(i + 1, l - 1, h + (i < 4 ? L[i] : 0), m + (i < 4 ? 0 : L[i])); O.pop(); } }; f(0, k, 0, 0); A.step(`${n} times in total.`, A.text('Result', `${n} times`, 'ok'));
}
A.scenario('One lamp', 'turnedOn = 1', () => run(1));
A.scenario('Two lamps, beginning of the search', 'turnedOn = 2', () => run(2));
""",
        ),
        dict(
            name='Test every time',
            idea='There are only 720 times; count the bits of hour and minute for each one.',
            approach=r"""
**Turn the question around.** Instead of choosing lamps and checking whether they show a valid time, go through all valid times and count their lamps with `std::popcount`.

* Time: **O(1)** — always 720 times.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class BinaryWatch {
public:
    std::vector<std::string> readBinaryWatch(int turnedOn) {
        std::vector<std::string> out;
        for (int h = 0; h < 12; ++h)
            for (int m = 0; m < 60; ++m)
                if (std::popcount(static_cast<unsigned>(h)) + std::popcount(static_cast<unsigned>(m)) == turnedOn)
                    out.push_back(std::to_string(h) + (m < 10 ? std::string(":0") : ":") + std::to_string(m));
        return out;
    }
};
""",
            trace=r"""
function run(k) {
  const B = x => [...x.toString(2)].filter(c => c === '1').length, R = []; let n = 0; A.step(`Look for all times with ${k} lamp${k === 1 ? '' : 's'}.`, A.vars({ 'lamps on': k })); for (let h = 0; h < 12; h++) { const F = []; for (let m = 0; m < 60; m++) { n++; if (B(h) + B(m) === k) F.push(`${h}:${String(m).padStart(2, '0')}`); } R.push(...F); const L = [...h.toString(2).padStart(4, '0')]; A.step(`Hour ${h} has ${B(h)} lamp${B(h) === 1 ? '' : 's'}: ${F.length ? `${F.length} fitting minute${F.length > 1 ? 's' : ''}` : 'no fitting minute'}.`, A.chars('hour lamps 8 4 2 1', L, { hl: Object.fromEntries(L.map((c, i) => [i, c === '1' ? 'ok' : ''])) }), F.length ? A.arr('times', F, { noIdx: true }) : A.arr('times', [], { noIdx: true }), A.vars({ tested: n, found: R.length })); } A.step(`${R.length} times.`, A.text('Result', R.length ? `${R.length} times` : 'none', R.length ? 'ok' : 'bad'));
}
A.scenario('One lamp', 'turnedOn = 1', () => run(1));
A.scenario('Eight lamps', 'turnedOn = 8', () => run(8));
""",
        ),
    ],
)
