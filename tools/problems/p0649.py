"""649. Dota2 Senate"""

PROBLEM = dict(
    num=649,
    slug='dota2-senate',
    title='Dota2 Senate',
    diff='Medium',
    topic='Queue',
    spec=r"""
Senators from parties `R` and `D` act in order, round after round. Each active senator bans one opponent from all future rounds. When only
one party has active senators, it wins. Return `"Radiant"` or `"Dire"`.

**Example**
```
"RD" → "Radiant",   "RDD" → "Dire"
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static Dota2Senate solution;

static void predicts(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.predictPartyVictory(s));
}

TEST(predictsTable) {
    predicts("RD", "Radiant");
    predicts("RDD", "Dire");
    predicts("DDRRR", "Dire");
    predicts("RRDDD", "Radiant");
}
""",
    versions=[
        dict(
            name='Strike out the next opponent',
            idea='Go around the circle and remove the next active opponent each time.',
            approach=r"""
**Direct simulation.** Each active senator bans the opponent who would act next, because this one is the most dangerous. If no opponent is found, the own party has won.

* Time: **O(n²)** — a search around the circle for each ban.
* Space: **O(n)** — the marks.
""",
            code=r"""
class Dota2Senate {
public:
    std::string predictPartyVictory(const std::string& senate) {
        int n = std::ssize(senate);
        std::vector<bool> banned(n);
        for (int i = 0;; i = (i + 1) % n) {
            if (banned[i]) continue;
            int j = (i + 1) % n;
            while (j != i && (banned[j] || senate[j] == senate[i])) j = (j + 1) % n;
            if (j == i) return senate[i] == 'R' ? std::string("Radiant") : "Dire";
            banned[j] = true;
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const n = s.length, B = {}; A.step('R is Radiant, D is Dire.', A.chars('senate', s)); for (let i = 0; ; i = (i + 1) % n) { if (B[i]) continue; let j = (i + 1) % n; while (j !== i && (B[j] || s[j] === s[i])) j = (j + 1) % n; const w = s[i] === 'R' ? 'Radiant' : 'Dire'; if (j === i) { A.step(`${s[i]} at ${i} finds no opponent.`, A.chars('senate', s, { hl: { ...B, [i]: 'ok' } })); A.step(`${w} wins.`, A.text('Result', w, 'ok')); return; } B[j] = 'bad'; A.step(`${s[i]} at ${i} bans ${s[j]} at ${j}.`, A.chars('senate', s, { hl: { ...B, [i]: 'cur' } })); }
}
A.scenario('Dire wins', '"RDD"', () => run('RDD'));
A.scenario('Longer senate', '"DDRRR"', () => run('DDRRR'));
""",
        ),
        dict(
            name='Two queues by turn order',
            idea='Two queues of senator positions; the earlier senator bans the other and goes to the back of the line (index + n).',
            approach=r"""
**Queues of turn indices.** Queue the positions of each party. Compare the fronts: the earlier one bans the other (who is dropped) and
re-enters its queue at `index + n`, i.e. in the next round.

* Time: **O(n)** — each ban removes one senator.
* Space: **O(n)** — the queues.
""",
            code=r"""
class Dota2Senate {
public:
    std::string predictPartyVictory(const std::string& senate) {
        int n = std::ssize(senate);
        std::queue<int> r;
        std::queue<int> d;
        for (int i = 0; i < n; ++i) {
            if (senate[i] == 'R') r.push(i);
            else d.push(i);
        }
        while (!r.empty() && !d.empty()) {
            int a = r.front();
            r.pop();
            int b = d.front();
            d.pop();
            if (a < b) r.push(a + n);
            else d.push(b + n);
        }
        return r.empty() ? std::string("Dire") : "Radiant";
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, r = [], d = [];
  [...s].forEach((c, i) => (c === 'R' ? r : d).push(i));
  A.step('Queue each party’s senators by turn. The earlier senator bans the other and returns for the next round.', A.chars('senate', s), A.arr('R turns', r), A.arr('D turns', d));
  while (r.length && d.length) {
    const a = r.shift(), b = d.shift();
    if (a < b) { r.push(a + n); A.step(`R at turn ${a} acts before D at turn ${b}: D is banned. R returns at turn ${a + n}.`, A.arr('R turns', r, { hl: { [r.length - 1]: 'ok' } }), A.arr('D turns', d)); }
    else { d.push(b + n); A.step(`D at turn ${b} acts before R at turn ${a}: R is banned. D returns at turn ${b + n}.`, A.arr('R turns', r), A.arr('D turns', d, { hl: { [d.length - 1]: 'ok' } })); }
  }
  A.step(`${r.length ? 'Radiant' : 'Dire'} wins.`, A.text('Result', r.length ? 'Radiant' : 'Dire', 'ok'));
}
A.scenario('Dire wins', 'senate = "RDD"', () => run('RDD'));
A.scenario('Longer', 'senate = "DDRRR"', () => run('DDRRR'));
""",
        ),
    ],
)
