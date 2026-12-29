"""433. Minimum Genetic Mutation"""

PROBLEM = dict(
    num=433,
    slug='minimum-genetic-mutation',
    title='Minimum Genetic Mutation',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
A gene is an 8-character string over `A, C, G, T`. A mutation changes one character, and every intermediate gene must be in `bank`.
Return the minimum number of mutations from `startGene` to `endGene`, or `-1` if impossible. `startGene` may not be in the bank.

**Example**
```
Input:  startGene = "AACCGGTT", endGene = "AAACGGTA", bank = ["AACCGGTA","AACCGCTA","AAACGGTA"]
Output: 2
```

**Constraints**
* `0 <= bank.length <= 10`; all strings have length 8.
""",
    test=r"""
static MinimumGeneticMutation solution;

TEST(one) { expectEqual(1, solution.minMutation("AACCGGTT", "AACCGGTA", {"AACCGGTA"})); }

TEST(two) { expectEqual(2, solution.minMutation("AACCGGTT", "AAACGGTA", {"AACCGGTA", "AACCGCTA", "AAACGGTA"})); }

TEST(impossible) {
    expectEqual(-1, solution.minMutation("AAAAAAAA", "CCCCCCCC", {"AAAAAAAC", "CCCCCCCC"}));
    expectEqual(-1, solution.minMutation("AACCGGTT", "AACCGGTA", {}));
}
""",
    versions=[
        dict(
            name='Try all ways',
            idea='Follow each chain of mutations through the bank with backtracking.',
            approach=r"""
**Depth-first search.** From the current gene, continue with every unused bank gene that differs in one letter. Afterwards, release the gene again. The shortest chain is known only after all chains have been tried.

* Time: **O(B! · L)** — in the worst case all orders of the `B` bank genes, each compared in `L` letters.
* Space: **O(B)** — marks and recursion depth.
""",
            code=r"""
class MinimumGeneticMutation {
public:
    int minMutation(const std::string& startGene, const std::string& endGene, const std::vector<std::string>& bank) {
        std::vector<bool> used(bank.size());
        int steps = search(startGene, endGene, bank, used);
        return steps > std::ssize(bank) ? -1 : steps;
    }

private:
    int search(const std::string& gene, const std::string& goal, const std::vector<std::string>& bank,
               std::vector<bool>& used) {
        if (gene == goal) return 0;
        int best = std::ssize(bank) + 1;
        for (int i = 0; i < std::ssize(bank); ++i) {
            if (used[i] || !oneApart(gene, bank[i])) continue;
            used[i] = true;
            best = std::min(best, 1 + search(bank[i], goal, bank, used));
            used[i] = false;
        }
        return best;
    }

    bool oneApart(const std::string& a, const std::string& b) {
        int different = 0;
        for (int i = 0; i < std::ssize(a); ++i)
            if (a[i] != b[i]) ++different;
        return different == 1;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s, e, B) {
  const D = (a, b) => [...a].filter((c, i) => c !== b[i]).length; let m = Infinity; A.step(`From ${s} to ${e}.`, A.arr('bank', B)); const f = (g, P) => { if (g === e) { m = Math.min(m, P.length - 1); A.step(`Goal reached in ${P.length - 1} step${P.length === 2 ? '' : 's'}.`, A.arr('bank', B, { hl: Object.fromEntries(P.slice(1).map(p => [B.indexOf(p), 'ok'])) }), A.stack('chain', P), A.vars({ best: m })); return; } const N = B.map((b, i) => i).filter(i => !P.includes(B[i]) && D(g, B[i]) === 1); A.step(N.length ? `${g}: ${N.length} possible mutation${N.length > 1 ? 's' : ''}.` : `${g}: dead end, go back.`, A.arr('bank', B, { hl: { ...Object.fromEntries(P.slice(1).map(p => [B.indexOf(p), 'sel'])), ...Object.fromEntries(N.map(i => [i, 'cur'])) } }), A.stack('chain', P)); N.forEach(i => f(B[i], [...P, B[i]])); }; f(s, [s]); const r = m === Infinity ? -1 : m; A.step(r < 0 ? 'No chain reaches the goal.' : `The shortest chain has ${r} step${r === 1 ? '' : 's'}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Two mutations', 'AACCGGTT → AAACGGTA', () => run('AACCGGTT', 'AAACGGTA', ['AACCGGTA', 'AACCGCTA', 'AAACGGTA']));
A.scenario('Unreachable', 'AAAAAAAA → CCCCCCCC', () => run('AAAAAAAA', 'CCCCCCCC', ['AAAAAAAC', 'CCCCCCCC']));
""",
        ),
        dict(
            name='BFS over gene strings',
            idea='Genes are nodes; one-letter changes that land in the bank are edges; BFS gives the fewest mutations.',
            approach=r"""
**BFS.** Put the bank in a `MyHashSet`. From each gene, try all `8 × 3` single-letter changes; any change that is in the bank and not
yet visited joins the next level.

* Time: **O(B·L·4)** — each bank gene is expanded once, trying 4 letters at each of L = 8 positions.
* Space: **O(B)** — the bank set and the queue.
""",
            code=r"""
class MinimumGeneticMutation {
public:
    int minMutation(const std::string& startGene, const std::string& endGene, const std::vector<std::string>& bank) {
        MyHashSet<std::string> valid;
        for (const std::string& g : bank) valid.insert(g);
        if (!valid.contains(endGene)) return -1;
        MyHashSet<std::string> seen;
        seen.insert(startGene);
        std::queue<std::string> queue;
        queue.push(startGene);
        for (int steps = 0; !queue.empty(); ++steps) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::string g = std::move(queue.front());
                queue.pop();
                if (g == endGene) return steps;
                std::string chars = g;
                for (int i = 0; i < std::ssize(chars); ++i) {
                    char original = chars[i];
                    for (char c : std::string("ACGT")) {
                        chars[i] = c;
                        std::string next = chars;
                        if (valid.contains(next) && seen.insert(next)) queue.push(next);
                    }
                    chars[i] = original;
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(start, end, bank) {
  const valid = new Set(bank), seen = new Set([start]);
  const nodes = [start, ...bank.filter(b => b !== start)].map(g => ({ id: g, label: g.slice(0, 4) + '…' }));
  const diff1 = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
  const all = [start, ...bank];
  const edges = []; all.forEach((a, i) => all.forEach((b, j) => i < j && diff1(a, b) && edges.push([a, b])));
  A.step('Genes are nodes; genes one letter apart are connected. Only genes in the bank may be used.', A.graph('mutation graph', nodes, edges, { hl: { [start]: 'cur', [end]: 'alt' } }), A.hashTable('bank (MyHashSet)', valid));
  let q = [start], steps = 0;
  while (q.length) {
    if (q.includes(end)) { A.step(`Reached ${end} after ${steps} mutation${steps === 1 ? '' : 's'}.`, A.graph('mutation graph', nodes, edges, { hl: Object.fromEntries([...seen].map(g => [g, g === end ? 'ok' : 'sel'])) }), A.text('Result', steps, 'ok')); return; }
    const nq = [];
    for (const g of q) for (let i = 0; i < 8; i++) for (const c of 'ACGT') { const nx = g.slice(0, i) + c + g.slice(i + 1); if (valid.has(nx) && !seen.has(nx)) { seen.add(nx); nq.push(nx); } }
    steps++;
    A.step(nq.length ? `Mutation ${steps}: one letter away, in the bank and unseen: ${nq.join(', ')}.` : 'No new genes can be reached.', A.graph('mutation graph', nodes, edges, { hl: Object.fromEntries([...seen].map(g => [g, nq.includes(g) ? 'cur' : 'sel'])) }), A.arr('level', nq));
    q = nq;
  }
  A.step('The target cannot be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('Two mutations', 'AACCGGTT → AAACGGTA', () => run('AACCGGTT', 'AAACGGTA', ['AACCGGTA', 'AACCGCTA', 'AAACGGTA']));
""",
        ),
    ],
)
