"""2197. Replace Non-Coprime Numbers in Array"""

PROBLEM = dict(
    num=2197,
    slug='replace-non-coprime-numbers-in-array',
    title='Replace Non-Coprime Numbers in Array',
    diff='Hard',
    topic='Stack',
    spec=r"""
As long as two neighbours have a common divisor greater than 1, replace them by their least common multiple. The order does not change the result. Return the final array.

**Example**
```
[6,4,3,2,7,6,2] → [12,7,6]
[2,2,1,1,3,3,3] → [2,1,1,3]
```

**Constraints**
* `1 <= n <= 10^5`; final values are at most `10^8`
""",
    test=r"""
static ReplaceNonCoprimes solution;

TEST(examples) {
    expectEqual({12, 7, 6}, solution.replaceNonCoprimes({6, 4, 3, 2, 7, 6, 2}));
    expectEqual({2, 1, 1, 3}, solution.replaceNonCoprimes({2, 2, 1, 1, 3, 3, 3}));
    expectEqual({5}, solution.replaceNonCoprimes({5}));
    expectEqual({60}, solution.replaceNonCoprimes({4, 3, 5, 60}));
}
""",
    versions=[
        dict(
            name='Search from the beginning',
            idea='Look for a pair, replace it, and start again.',
            approach=r"""
**Simulation.** After each replacement, the search begins at the start of the list.

* Time: **O(n² · log V)** — up to `n` merges with one search each.
* Space: **O(n)** — the list.
""",
            code=r"""
class ReplaceNonCoprimes {
public:
    std::vector<int> replaceNonCoprimes(const std::vector<int>& nums) {
        std::vector<int> list = nums;
        for (int i = 0; i + 1 < std::ssize(list); ++i) {
            int gcd = std::gcd(list[i], list[i + 1]);
            if (gcd == 1) continue;
            list[i] = list[i] / gcd * list[i + 1];
            list.erase(list.begin() + i + 1);
            i = -1;  // start over
        }
        return list;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); const g = (x, y) => (y ? g(y, x % y) : x); let c = 0; A.step('Search the first pair with a common divisor.', A.arr('list', a)); for (let i = 0; i + 1 < a.length; i++) { c++; const d = g(a[i], a[i + 1]); if (d === 1) continue; const l = a[i] / d * a[i + 1]; A.step(`${a[i]} and ${a[i + 1]} share ${d}: replace them by ${l}.`, A.arr('list', a, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.vars({ 'tested pairs': c })); a.splice(i, 2, l); A.step('Search again from the beginning.', A.arr('list', a, { hl: { [i]: 'ok' } }), A.vars({ 'tested pairs': c })); i = -1; } A.step('No pair is left.', A.arr('Result', a));
}
A.scenario('Several merges', '7 numbers', () => run([6, 4, 3, 2, 7, 6, 2]));
""",
        ),
        dict(
            name='Merge with the stack top',
            idea='After each merge, the new value may also fit to the number before it, so keep merging with the stack.',
            approach=r"""
**Finished part on a stack.** The stack never holds two neighbours that could be merged. For a new number: while it has a common divisor with the top, remove the top and continue with the LCM. Then push. Dividing before multiplying keeps the values small.

* Time: **O(n log V)** — each number is pushed and popped at most once; `log V` for Euclid's algorithm.
* Space: **O(n)** — the stack.
""",
            code=r"""
class ReplaceNonCoprimes {
public:
    std::vector<int> replaceNonCoprimes(const std::vector<int>& nums) {
        std::vector<int> stack;
        for (int x : nums) {
            while (!stack.empty()) {
                int gcd = this->gcd(stack.back(), x);
                if (gcd == 1) break;
                x = stack.back() / gcd * x;
                stack.pop_back();
            }
            stack.push_back(x);
        }
        return stack;
    }

private:
    int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
""",
            trace=r"""
function run(a) {
  const S = [], g = (x, y) => (y ? g(y, x % y) : x); A.step('The stack holds the finished part.', A.arr('nums', a), A.arr('stack', S, { noIdx: true })); a.forEach((x, i) => { let v = x; while (S.length) { const t = S.at(-1), d = g(t, v); if (d === 1) break; S.pop(); const l = t / d * v; A.step(`${t} and ${v} share the divisor ${d}: replace them by ${l}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('stack', [...S, l], { noIdx: true, hl: { [S.length]: 'alt' } })); v = l; } S.push(v); A.step(`Push ${v}${S.length > 1 ? `; it has no common divisor with ${S.at(-2)}` : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('stack', S, { noIdx: true, hl: { [S.length - 1]: 'ok' } })); }); A.step('Nothing can be merged any more.', A.arr('Result', S));
}
A.scenario('Several merges', '7 numbers', () => run([6, 4, 3, 2, 7, 6, 2]));
A.scenario('One number absorbs all', '4 numbers', () => run([4, 3, 5, 60]));
""",
        ),
    ],
)
