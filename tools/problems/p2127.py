"""2127. Maximum Employees to Be Invited to a Meeting"""

PROBLEM = dict(
    num=2127,
    slug='maximum-employees-to-be-invited-to-a-meeting',
    title='Maximum Employees to Be Invited to a Meeting',
    diff='Hard',
    topic='Graph General',
    spec=r"""
Employee `i` only comes if seated next to `favorite[i]` at one round table. Return the largest number of employees that can be invited.

**Example**
```
[2,2,1,2]   → 3
[1,2,0]     → 3
[3,0,1,4,1] → 4
```

**Constraints**
* `2 <= n <= 10^5`, `favorite[i] != i`
""",
    test=r"""
static MaximumInvitations solution;

TEST(examples) {
    expectEqual(3, solution.maximumInvitations({2, 2, 1, 2}));
    expectEqual(3, solution.maximumInvitations({1, 2, 0}));
    expectEqual(4, solution.maximumInvitations({3, 0, 1, 4, 1}));
    expectEqual(6, solution.maximumInvitations({1, 0, 0, 2, 1, 4, 7, 8, 9, 6, 7, 10, 8}));
    expectEqual(4, solution.maximumInvitations({1, 0, 3, 2}));
}
""",
    versions=[
        dict(
            name='Follow the chain from every person',
            idea='Walk along the favourites from everybody until someone repeats.',
            approach=r"""
**Simulation of walks.** A walk that returns to its start gives a cycle length. A walk that ends in a mutual pair gives a chain; keep the longest one for each partner. This costs a full walk per person.

* Time: **O(n²)** — `n` walks of up to `n` steps.
* Space: **O(n)** — visit marks and chain lengths.
""",
            code=r"""
class MaximumInvitations {
public:
    int maximumInvitations(const std::vector<int>& favorite) {
        int n = std::ssize(favorite), longest = 0, pairs = 0;
        std::vector<int> chain(n);
        std::vector<int> seenBy(n);
        for (int start = 0; start < n; ++start) {
            int at = start, steps = 0;
            while (seenBy[at] != start + 1 && favorite[favorite[at]] != at) {
                seenBy[at] = start + 1;
                at = favorite[at];
                ++steps;
            }
            if (favorite[favorite[at]] == at) chain[at] = std::max(chain[at], steps + 1);
            else if (at == start) longest = std::max(longest, steps);
        }
        for (int length : chain) pairs += length;
        return std::max(longest, pairs);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(F) {
  const n = F.length, N = F.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 145 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = F.map((f, i) => [i, f]), c = F.map(() => 0); let L = 0; A.step('Follow the favourites from each person.', A.graph('arrows to the favourite person', N, E, { directed: true })); for (let s = 0; s < n; s++) { let a = s; const w = []; while (!w.includes(a) && F[F[a]] !== a) { w.push(a); a = F[a]; } let t; if (F[F[a]] === a) { c[a] = Math.max(c[a], w.length + 1); t = `ends in the pair ${a} and ${F[a]}; the row at ${a} has ${c[a]} people`; } else if (a === s) { L = Math.max(L, w.length); t = `returns after ${w.length} steps: a cycle`; } else t = `runs into a cycle at ${a}, but ${s} is not on it`; A.step(`From ${s}: ${t}.`, A.graph('arrows to the favourite person', N, E, { directed: true, hl: { ...Object.fromEntries(w.map(x => [x, 'sel'])), [a]: 'ok', [s]: 'cur' } }), A.arr('row length', c), A.vars({ 'longest cycle': L })); } const P = c.reduce((x, y) => x + y); A.step(`max(${L}, ${P}) = ${Math.max(L, P)}.`, A.text('Result', Math.max(L, P), 'ok'));
}
A.scenario('A pair with chains', '[1,0,0,2,1]', () => run([1, 0, 0, 2, 1]));
A.scenario('Cycle of four', '[3,0,1,4,1]', () => run([3, 0, 1, 4, 1]));
""",
        ),
        dict(
            name='Long cycles or pairs with chains',
            idea='Either one whole cycle fills the table, or many pairs who like each other, each with a chain on both sides.',
            approach=r"""
**Every component has one cycle.** In a cycle of three or more, everybody's two neighbours are fixed, so nobody else fits and it takes the whole table. In a cycle of two, each partner still has a free side, where the longest chain of admirers can sit; such groups can be placed side by side. First remove the nodes outside cycles in topological order, which computes the chain lengths. The answer is the longer of the longest cycle and the sum of all pairs with chains.

* Time: **O(n)** — each node is removed or visited in a cycle once.
* Space: **O(n)** — in-degrees, chain lengths and queue.
""",
            code=r"""
class MaximumInvitations {
public:
    int maximumInvitations(const std::vector<int>& favorite) {
        int n = std::ssize(favorite);
        std::vector<int> fans(n);
        std::vector<int> chain(n);
        for (int f : favorite) ++fans[f];
        std::queue<int> queue;
        for (int i = 0; i < n; ++i)
            if (fans[i] == 0) queue.push(i);
        while (!queue.empty()) {
            int i = queue.front();
            queue.pop();
            int f = favorite[i];
            fans[i] = -1;  // not on a cycle
            chain[f] = std::max(chain[f], chain[i] + 1);
            if (--fans[f] == 0) queue.push(f);
        }
        int longest = 0, pairs = 0;
        for (int i = 0; i < n; ++i) {
            int length = 0;
            for (int j = i; fans[j] > 0; j = favorite[j]) {
                fans[j] = -1;
                ++length;
            }
            if (length == 2) pairs += 2 + chain[i] + chain[favorite[i]];
            else longest = std::max(longest, length);
        }
        return std::max(longest, pairs);
    }
};
""",
            trace=r"""
function run(F) {
  const n = F.length, N = F.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 145 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = F.map((f, i) => [i, f]), d = F.map((_, i) => F.filter(x => x === i).length), c = F.map(() => 0); const V = h => [A.graph('arrows to the favourite person', N, E, { directed: true, hl: { ...Object.fromEntries(d.map((x, i) => [i, x < 0 ? 'sel' : ''])), ...h } }), A.arr('longest chain to', c)]; A.step('Everybody points to their favourite.', V({})); const Q = d.map((_, i) => i).filter(i => !d[i]); while (Q.length) { const i = Q.shift(), f = F[i]; d[i] = -1; c[f] = Math.max(c[f], c[i] + 1); if (!--d[f]) Q.push(f); A.step(`Nobody (left) likes ${i}: remove it. The chain to ${f} now has length ${c[f]}.`, V({ [i]: 'cur', [f]: 'alt' })); } let L = 0, P = 0; for (let i = 0; i < n; i++) { const z = []; for (let j = i; d[j] > 0; j = F[j]) { d[j] = -1; z.push(j); } if (!z.length) continue; const h = Object.fromEntries(z.map(j => [j, 'ok'])); if (z.length === 2) { const s = 2 + c[i] + c[F[i]]; P += s; A.step(`Pair ${z.join(' and ')}: 2 + ${c[i]} + ${c[F[i]]} = ${s} people sit in a row.`, V(h), A.vars({ pairs: P, 'longest cycle': L })); } else { L = Math.max(L, z.length); A.step(`A cycle of ${z.length} would fill the whole table.`, V(h), A.vars({ pairs: P, 'longest cycle': L })); } } A.step(`max(${L}, ${P}) = ${Math.max(L, P)}.`, A.text('Result', Math.max(L, P), 'ok'));
}
A.scenario('Cycle of four', '[3,0,1,4,1]', () => run([3, 0, 1, 4, 1]));
A.scenario('A pair with chains', '[1,0,0,2,1]', () => run([1, 0, 0, 2, 1]));
A.scenario('Pair beats cycle', '7 people', () => run([1, 0, 0, 1, 5, 6, 4]));
""",
        ),
    ],
)
