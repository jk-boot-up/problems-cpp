"""752. Open the Lock"""

PROBLEM = dict(
    num=752,
    slug='open-the-lock',
    title='Open the Lock',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
A lock has 4 wheels with digits 0–9; one move turns one wheel one step up or down (wrapping 9 ↔ 0). It starts at `"0000"`. Some
combinations are **deadends** that jam the lock. Return the fewest moves to reach `target`, or `-1`.

**Example**
```
deadends = ["0201","0101","0102","1212","2002"], target = "0202" → 6
deadends = ["8888"], target = "0009" → 1
```

**Constraints**
* `1 <= deadends.length <= 500`; all strings have 4 digits
""",
    test=r"""
static OpenTheLock solution;

TEST(examples) {
    expectEqual(6, solution.openLock({"0201", "0101", "0102", "1212", "2002"}, "0202"));
    expectEqual(1, solution.openLock({"8888"}, "0009"));
    expectEqual(-1, solution.openLock({"8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"}, "8888"));
    expectEqual(-1, solution.openLock({"0000"}, "8888"));
    expectEqual(0, solution.openLock({"1111"}, "0000"));
    expectEqual(20, solution.openLock({}, "5555"));
}
""",
    versions=[
        dict(
            name='BFS over combinations',
            idea='Each of the 10,000 combinations is a node with 8 neighbours; BFS from 0000 avoiding dead ends.',
            approach=r"""
**Shortest path.** BFS from `"0000"` level by level. From each combination generate the 8 one-move neighbours, skipping deadends and
anything already seen (both kept in a `MyHashSet`). The level at which `target` appears is the answer. If `"0000"` itself is a deadend,
nothing is reachable.

* Time: **O(10⁴ · 8 · 4)** — every combination at most once, 8 neighbours of 4 characters.
* Space: **O(10⁴)** — the visited set and queue.
""",
            code=r"""
class OpenTheLock {
public:
    int openLock(const std::vector<std::string>& deadends, const std::string& target) {
        MyHashSet<std::string> blocked;
        for (const std::string& d : deadends) blocked.insert(d);
        if (blocked.contains("0000")) return -1;
        MyHashSet<std::string> seen;
        std::queue<std::string> queue;
        queue.push("0000");
        seen.insert("0000");
        for (int moves = 0; !queue.empty(); ++moves) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::string cur = std::move(queue.front());
                queue.pop();
                if (cur == target) return moves;
                std::string c = cur;
                for (int w = 0; w < 4; ++w) {
                    char orig = c[w];
                    for (int delta : std::vector<int>{1, 9}) {
                        c[w] = static_cast<char>('0' + (orig - '0' + delta) % 10);
                        std::string next = c;
                        if (!blocked.contains(next) && seen.insert(next)) queue.push(next);
                    }
                    c[w] = orig;
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(dead, target) {
  const blocked = new Set(dead), seen = new Set(['0000']); let q = ['0000'];
  A.step(`Start at 0000. Each move turns one wheel up or down. Avoid ${dead.join(', ')}.`, A.arr('deadends', dead, { hl: Object.fromEntries(dead.map((_, i) => [i, 'bad'])) }), A.arr('level 0', q));
  for (let moves = 0; q.length; moves++) {
    if (q.includes(target)) { A.step(`${target} is on level ${moves}.`, A.arr(`level ${moves}`, q.length > 12 ? [...q.slice(0, 11), '…'] : q, { hl: { [Math.min(q.indexOf(target), 11)]: 'ok' } }), A.text('Result', moves, 'ok')); return; }
    const next = [];
    q.forEach(cur => { for (let w = 0; w < 4; w++) for (const d of [1, 9]) { const c = [...cur]; c[w] = String((+c[w] + d) % 10); const s = c.join(''); if (!blocked.has(s) && !seen.has(s)) { seen.add(s); next.push(s); } } });
    q = next;
    const show = q.length > 12 ? [...q.slice(0, 11), '…'] : q;
    A.step(`Level ${moves + 1}: ${q.length} new combination${q.length === 1 ? '' : 's'} (deadends and repeats skipped).`, A.arr(`level ${moves + 1}`, show, { hl: Object.fromEntries(show.map((s, i) => [i, s === target ? 'ok' : 'cur'])) }), A.vars({ visited: seen.size }));
  }
  A.step('The queue emptied without reaching the target.', A.text('Result', -1, 'bad'));
}
A.scenario('Example', 'target 0202', () => run(['0201', '0101', '0102', '1212', '2002'], '0202'));
A.scenario('One move', 'target 0009', () => run(['8888'], '0009'));
""",
        ),
        dict(
            name='Search from both ends',
            idea='Two searches meet in the middle and see far fewer combinations.',
            approach=r"""
**Bidirectional BFS.** Keep one ring of combinations around `0000` and one around the target. In each round, turn the smaller ring one step further. If a new combination lies in the other ring, the ways meet. Two small circles cover less area than one large circle.

* Time: **O(10⁴ · 8 · 4)** — in the worst case as before; usually only a small part of it.
* Space: **O(10⁴)** — visited combinations.
""",
            code=r"""
class OpenTheLock {
public:
    int openLock(const std::vector<std::string>& deadends, const std::string& target) {
        MyHashSet<std::string> closed;
        for (const std::string& d : deadends) closed.insert(d);
        if (closed.contains("0000") || closed.contains(target)) return -1;
        if (target == "0000") return 0;
        MyHashSet<std::string> near;
        MyHashSet<std::string> far;
        near.insert("0000");
        far.insert(target);
        for (int turns = 1; !near.empty() && !far.empty(); ++turns) {
            if (std::ssize(near) > std::ssize(far)) {
                MyHashSet<std::string> t = near;
                near = far;
                far = t;
            }
            MyHashSet<std::string> next;
            for (const std::string& lock : near) {
                closed.insert(lock);
                for (int i = 0; i < 4; ++i) {
                    for (int d : std::vector<int>{1, 9}) {
                        char digit = static_cast<char>('0' + (lock[i] - '0' + d) % 10);
                        std::string turned = lock.substr(0, i) + digit + lock.substr(i + 1);
                        if (far.contains(turned)) return turns;
                        if (!closed.contains(turned)) next.insert(turned);
                    }
                }
            }
            near = next;
        }
        return -1;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(D, t) {
  const C = new Set(D); let N = new Set(['0000']), F = new Set([t]), nm = 'start', fm = 'target'; const short = S => { const a = [...S]; return a.length > 6 ? [...a.slice(0, 6), `… ${a.length - 6} more`] : a; }; const V = () => [A.arr(`ring from the ${nm}`, short(N), { noIdx: true }), A.arr(`ring from the ${fm}`, short(F), { noIdx: true })]; A.step('One search begins at 0000, the other at the target.', A.arr('deadends', D, { noIdx: true }), V()); for (let k = 1; N.size && F.size; k++) { if (N.size > F.size) { [N, F] = [F, N]; [nm, fm] = [fm, nm]; A.step(`The ring from the ${nm} is smaller: continue there.`, V(), A.vars({ turns: k - 1 })); } const X = new Set(); let hit = null; for (const l of N) { C.add(l); for (let i = 0; i < 4 && !hit; i++) for (const d of [1, 9]) { const q = l.slice(0, i) + (+l[i] + d) % 10 + l.slice(i + 1); if (F.has(q)) { hit = [l, q]; break; } if (!C.has(q)) X.add(q); } if (hit) break; } if (hit) { A.step(`Turn ${hit[0]} to ${hit[1]}: it is in the other ring.`, V(), A.vars({ turns: k })); A.step(`${k} turn${k === 1 ? '' : 's'}.`, A.text('Result', k, 'ok')); return; } N = X; A.step(`After ${k} turn${k === 1 ? '' : 's'} in total, this ring has ${N.size} combination${N.size === 1 ? '' : 's'}.`, V(), A.vars({ turns: k })); } A.step('One ring is empty: the ways never meet.', A.text('Result', -1, 'bad'));
}
A.scenario('Way around dead ends', 'target 0202', () => run(['0201', '0101', '0102', '1212', '2002'], '0202'));
A.scenario('Target is walled in', 'target 8888', () => run(['8887', '8889', '8878', '8898', '8788', '8988', '7888', '9888'], '8888'));
""",
        ),
    ],
)
