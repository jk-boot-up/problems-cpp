"""321. Create Maximum Number"""

PROBLEM = dict(
    num=321,
    slug='create-maximum-number',
    title='Create Maximum Number',
    diff='Hard',
    topic='Monotonic Stack',
    spec=r"""
`nums1` and `nums2` hold the digits of two numbers. Create the largest number with `k` digits taken from both, keeping the order of digits within each array. Return its digits.

**Example**
```
[3,4,6,5], [9,1,2,5,8,3], k = 5 → [9,8,6,5,3]
[6,7], [6,0,4], k = 5           → [6,7,6,0,4]
[3,9], [8,9], k = 3             → [9,8,9]
```

**Constraints**
* `1 <= m, n <= 500`, `1 <= k <= m + n`
""",
    test=r"""
static CreateMaximumNumber solution;

TEST(examples) {
    expectEqual({9, 8, 6, 5, 3}, solution.maxNumber({3, 4, 6, 5}, {9, 1, 2, 5, 8, 3}, 5));
    expectEqual({6, 7, 6, 0, 4}, solution.maxNumber({6, 7}, {6, 0, 4}, 5));
    expectEqual({9, 8, 9}, solution.maxNumber({3, 9}, {8, 9}, 3));
    expectEqual({0}, solution.maxNumber({0}, {0}, 1));
}
""",
    versions=[
        dict(
            name='Try all selections',
            idea='At every step, take any later digit from one of the arrays.',
            approach=r"""
**Recursion.** The largest number is the best over all next digits, from either array, followed by the best continuation. Only the largest possible next digit can be right, but it may occur in several places, and all of them are tried.

* Time: **O(2^(m + n))** — many equal digits lead to many branches.
* Space: **O(k)** — recursion depth and the current digits.
""",
            code=r"""
class CreateMaximumNumber {
    std::vector<int> best;

public:
    std::vector<int> maxNumber(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        best.clear();
        std::vector<int> out(k);
        pick(nums1, 0, nums2, 0, out, 0);
        return best;
    }

private:
    void pick(const std::vector<int>& a, int i, const std::vector<int>& b, int j, std::vector<int>& out, int size) {
        int k = std::ssize(out);
        if (size == k) {
            best = std::max(best, out);  // vectors compare element by element
            return;
        }
        int spare = std::ssize(a) - i + std::ssize(b) - j - (k - size), top = -1;
        for (int x = i; x < std::ssize(a) && x - i <= spare; ++x) top = std::max(top, a[x]);
        for (int x = j; x < std::ssize(b) && x - j <= spare; ++x) top = std::max(top, b[x]);
        out[size] = top;
        for (int x = i; x < std::ssize(a) && x - i <= spare; ++x) {
            if (a[x] == top) pick(a, x + 1, b, j, out, size + 1);
        }
        for (int x = j; x < std::ssize(b) && x - j <= spare; ++x) {
            if (b[x] == top) pick(a, i, b, x + 1, out, size + 1);
        }
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, b, k) {
  let best = ''; A.step('The next digit must be the largest that leaves enough digits.', A.arr('nums1', a), A.arr('nums2', b)); (function f(i, j, o, ha, hb) { if (o.length === k) { const w = o > best; if (w) best = o; A.step(`Complete: ${o}${w ? ', the largest so far' : ''}.`, A.arr('nums1', a, { hl: ha }), A.arr('nums2', b, { hl: hb }), A.vars({ best })); return; } const sp = a.length - i + b.length - j - (k - o.length), c = []; for (let x = i; x < a.length && x - i <= sp; x++) c.push([a[x], 0, x]); for (let x = j; x < b.length && x - j <= sp; x++) c.push([b[x], 1, x]); const t = Math.max(...c.map(x => x[0])), g = c.filter(x => x[0] === t); A.step(`After "${o}": the largest possible digit is ${t}, in ${g.length} place${g.length > 1 ? 's' : ''}.`, A.arr('nums1', a, { hl: ha }), A.arr('nums2', b, { hl: hb }), A.vars({ digits: o || '–' })); g.forEach(([, s, x]) => (s ? f(i, x + 1, o + t, ha, { ...hb, [x]: 'ok' }) : f(x + 1, j, o + t, { ...ha, [x]: 'ok' }, hb))); })(0, 0, '', {}, {}); A.step(`Largest number: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two nines', '[3,9] and [8,9], k = 3', () => run([3, 9], [8, 9], 3));
""",
        ),
        dict(
            name='Best subsequences, then merge',
            idea='Decide how many digits come from each array, take the largest subsequence of each, and merge them.',
            approach=r"""
**Three parts.** For every split `i + (k - i)`: the largest subsequence of a given length comes from a falling stack that may only drop as many digits as can be spared. When merging, always take from the array whose *remaining* digits are larger as a whole, because on ties the later digits decide. Keep the largest result.

* Time: **O(k · (m + n + k²))** — for each split two stacks and a merge whose comparisons can take O(k) each.
* Space: **O(m + n + k)** — the subsequences and the result.
""",
            code=r"""
class CreateMaximumNumber {
public:
    std::vector<int> maxNumber(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        std::vector<int> best(k);
        for (int i = std::max(0, k - static_cast<int>(nums2.size())); i <= std::min(k, static_cast<int>(nums1.size()));
             ++i) {
            std::vector<int> c = merge(largest(nums1, i), largest(nums2, k - i));
            if (greater(c, 0, best, 0)) best = c;
        }
        return best;
    }

private:
    /** The largest subsequence of length size. */
    std::vector<int> largest(const std::vector<int>& a, int size) {
        std::vector<int> stack(size);
        int top = 0, spare = std::ssize(a) - size;
        for (int x : a) {
            while (top > 0 && spare > 0 && stack[top - 1] < x) {
                --top;
                --spare;
            }
            if (top < size) stack[top++] = x;
            else --spare;
        }
        return stack;
    }

    std::vector<int> merge(const std::vector<int>& a, const std::vector<int>& b) {
        std::vector<int> out(a.size() + b.size());
        for (int k = 0, i = 0, j = 0; k < std::ssize(out); ++k) out[k] = greater(a, i, b, j) ? a[i++] : b[j++];
        return out;
    }

    bool greater(const std::vector<int>& a, int i, const std::vector<int>& b, int j) {
        while (i < std::ssize(a) && j < std::ssize(b) && a[i] == b[j]) {
            ++i;
            ++j;
        }
        return j == std::ssize(b) || (i < std::ssize(a) && a[i] > b[j]);
    }
};
""",
            trace=r"""
function run(a, b, k) {
  const L = (x, s) => { const st = []; let sp = x.length - s; for (const v of x) { while (st.length && sp > 0 && st.at(-1) < v) { st.pop(); sp--; } if (st.length < s) st.push(v); else sp--; } return st; }; const S = x => x.map(v => String.fromCharCode(65 + v)).join(''), M = (p, q) => { const o = []; p = p.slice(); q = q.slice(); while (p.length || q.length) o.push((S(p) > S(q) ? p : q).shift()); return o; }; let best = []; A.step(`Choose ${k} digits. Try each way to divide them between the arrays.`, A.arr('nums1', a), A.arr('nums2', b)); for (let i = Math.max(0, k - b.length); i <= Math.min(k, a.length); i++) { const p = L(a, i), q = L(b, k - i); A.step(`${i} from nums1 and ${k - i} from nums2: the largest subsequences.`, A.arr(`largest ${i} of nums1`, p), A.arr(`largest ${k - i} of nums2`, q)); const m = M(p, q), w = S(m) > S(best); if (w) best = m; A.step(`Merged: ${m.join('')}${w ? ', the largest so far' : ', not larger'}.`, A.arr('merged', m, { hl: w ? Object.fromEntries(m.map((_, z) => [z, 'ok'])) : {} }), A.arr('best', best)); } A.step(`Largest number: ${best.join('')}.`, A.arr('Result', best));
}
A.scenario('LeetCode example', 'k = 5', () => run([3, 4, 6, 5], [9, 1, 2, 5, 8, 3], 5));
A.scenario('Ties while merging', '[6,7] and [6,0,4]', () => run([6, 7], [6, 0, 4], 5));
""",
        ),
    ],
)
