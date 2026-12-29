"""1718. Construct the Lexicographically Largest Valid Sequence"""

PROBLEM = dict(
    num=1718,
    slug='construct-the-lexicographically-largest-valid-sequence',
    title='Construct the Lexicographically Largest Valid Sequence',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Build a sequence from the numbers `1 … n`: 1 occurs once, every other number `i` occurs twice at the distance `i`. Return the lexicographically largest one.

**Example**
```
n = 3 → [3,1,2,3,2]
n = 5 → [5,3,1,4,3,5,2,4,2]
```

**Constraints**
* `1 <= n <= 20`
""",
    test=r"""
static DistancedSequence solution;

TEST(examples) {
    expectEqual({3, 1, 2, 3, 2}, solution.constructDistancedSequence(3));
    expectEqual({5, 3, 1, 4, 3, 5, 2, 4, 2}, solution.constructDistancedSequence(5));
    expectEqual({1}, solution.constructDistancedSequence(1));
    expectEqual({2, 1, 2}, solution.constructDistancedSequence(2));
}
""",
    versions=[
        dict(
            name='Generate all and compare',
            idea='Place each number at every possible position and keep the largest sequence.',
            approach=r"""
**Exhaustive search.** Go through the numbers from `n` down to 1 and try all positions for each. Every solution is compared with the best one. This is only useful for small `n`.

* Time: **O((2n)^n)** — up to `2n` positions for each number.
* Space: **O(n)** — two sequences and the recursion.
""",
            code=r"""
class DistancedSequence {
    std::vector<int> best;

public:
    std::vector<int> constructDistancedSequence(int n) {
        best.assign(2 * n - 1, 0);
        std::vector<int> sequence(2 * n - 1);
        place(sequence, n);
        return best;
    }

private:
    void place(std::vector<int>& sequence, int x) {
        if (x == 0) {
            best = std::max(best, sequence);  // vectors compare element by element
            return;
        }
        int distance = x == 1 ? 0 : x;
        for (int i = 0; i + distance < std::ssize(sequence); ++i) {
            if (sequence[i] != 0 || sequence[i + distance] != 0) continue;
            sequence[i] = sequence[i + distance] = x;
            place(sequence, x - 1);
            sequence[i] = sequence[i + distance] = 0;
        }
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  const S = new Array(2 * n - 1).fill(''); let b = null, c = 0; A.step('Place the numbers from large to small, at all positions.', A.arr('sequence', S)); const f = x => { if (!x) { c++; const w = !b || S.some((v, i) => v > b[i] && S.slice(0, i).every((y, j) => y === b[j])); if (w) b = S.slice(); A.step(`Complete sequence${w ? ', the largest so far' : ', not larger'}.`, A.arr('sequence', S, { hl: Object.fromEntries(S.map((_, i) => [i, w ? 'ok' : 'sel'])) }), A.arr('best', b), A.vars({ solutions: c })); return; } const d = x === 1 ? 0 : x; let any = false; for (let i = 0; i + d < S.length; i++) { if (S[i] !== '' || S[i + d] !== '') continue; any = true; S[i] = S[i + d] = x; if (x > 1) A.step(`${x} at the places ${i} and ${i + d}.`, A.arr('sequence', S, { hl: { [i]: 'cur', [i + d]: 'cur' } })); f(x - 1); S[i] = S[i + d] = ''; } if (!any) A.step(`There is no position for ${x}.`, A.arr('sequence', S)); }; f(n); A.step('This is the largest sequence.', A.arr('Result', b));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
""",
        ),
        dict(
            name='Largest number first',
            idea='Fill the places from left to right and always try the largest unused number first.',
            approach=r"""
**Backtracking in the right order.** The sequence has `2n - 1` places. At the first free place, try the numbers from `n` down to 1. A number `i > 1` also needs the place `i` further to the right. Because larger numbers are tried first, the first complete sequence is the largest one.

* Time: **O(n!)** — in the worst case; in practice, the first solution is found quickly.
* Space: **O(n)** — sequence, marks and recursion.
""",
            code=r"""
class DistancedSequence {
public:
    std::vector<int> constructDistancedSequence(int n) {
        std::vector<int> sequence(2 * n - 1);
        std::vector<bool> used(n + 1);
        fill(sequence, used, 0);
        return sequence;
    }

private:
    bool fill(std::vector<int>& sequence, std::vector<bool>& used, int place) {
        while (place < std::ssize(sequence) && sequence[place] != 0) ++place;
        if (place == std::ssize(sequence)) return true;
        for (int x = std::ssize(used) - 1; x > 0; --x) {
            int partner = x == 1 ? place : place + x;
            if (used[x] || partner >= std::ssize(sequence) || sequence[partner] != 0) continue;
            used[x] = true;
            sequence[place] = sequence[partner] = x;
            if (fill(sequence, used, place + 1)) return true;
            sequence[place] = sequence[partner] = 0;
            used[x] = false;
        }
        return false;
    }
};
""",
            trace=r"""
function run(n) {
  const S = new Array(2 * n - 1).fill(''), U = new Set(); A.step(`${2 * n - 1} places for the numbers 1 to ${n}.`, A.arr('sequence', S)); const f = p => { while (p < S.length && S[p] !== '') p++; if (p === S.length) return true; for (let x = n; x; x--) { const q = x === 1 ? p : p + x; if (U.has(x) || q >= S.length || S[q] !== '') continue; U.add(x); S[p] = S[q] = x; A.step(x === 1 ? `Place ${p}: 1 occurs only once.` : `Put ${x} at the places ${p} and ${q}.`, A.arr('sequence', S, { hl: { [p]: 'ok', [q]: 'ok' } }), A.arr('used', [...U], { noIdx: true })); if (f(p + 1)) return true; S[p] = S[q] = ''; U.delete(x); A.step(`This leads nowhere: take ${x} back.`, A.arr('sequence', S, { hl: { [p]: 'bad', [q]: 'bad' } }), A.arr('used', [...U], { noIdx: true })); } return false; }; f(0); A.step('Every place is filled.', A.arr('sequence', S)); A.step('This is the largest sequence.', A.arr('Result', S));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
A.scenario('Going back is needed', 'n = 5', () => run(5));
""",
        ),
    ],
)
