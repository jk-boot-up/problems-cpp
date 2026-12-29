"""3191. Minimum Operations to Make Binary Array Elements Equal to One I"""

PROBLEM = dict(
    num=3191,
    slug='minimum-operations-to-make-binary-array-elements-equal-to-one-i',
    title='Minimum Operations to Make Binary Array Elements Equal to One I',
    diff='Medium',
    topic='Greedy',
    spec=r"""
One operation flips three consecutive elements of a binary array. Return the fewest operations that make all elements 1, or -1.

**Example**
```
[0,1,1,1,0,0] → 3
[0,1,1,1]     → -1
```

**Constraints**
* `3 <= nums.length <= 10^5`
""",
    test=r"""
static FlipThreeToOnes solution;

TEST(examples) {
    expectEqual(3, solution.minOperations({0, 1, 1, 1, 0, 0}));
    expectEqual(-1, solution.minOperations({0, 1, 1, 1}));
    expectEqual(0, solution.minOperations({1, 1, 1}));
    expectEqual(1, solution.minOperations({0, 0, 0}));
}
""",
    versions=[
        dict(
            name='Flip in a copy',
            idea='Carry out each forced operation and check the last two elements.',
            approach=r"""
**Simulation.** For every index that leaves room for a group, flip three elements if the value is 0. In the end, the last two elements must be 1.

* Time: **O(n)** — at most three changes per index.
* Space: **O(n)** — the copy.
""",
            code=r"""
class FlipThreeToOnes {
public:
    int minOperations(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int operations = 0, n = std::ssize(a);
        for (int i = 0; i + 2 < n; ++i) {
            if (a[i] == 1) continue;
            for (int j = i; j < i + 3; ++j) a[j] ^= 1;
            ++operations;
        }
        return a[n - 2] == 1 && a[n - 1] == 1 ? operations : -1;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); let c = 0; const n = a.length; A.step('Flip the group at every 0, from left to right.', A.arr('nums', a)); for (let i = 0; i + 2 < n; i++) { if (a[i]) { A.step(`Index ${i} is 1.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.vars({ operations: c })); continue; } for (let j = i; j < i + 3; j++) a[j] ^= 1; c++; A.step(`Index ${i} was 0: flip ${i} to ${i + 2}.`, A.arr('nums', a, { hl: { [i]: 'cur', [i + 1]: 'cur', [i + 2]: 'cur' } }), A.vars({ operations: c })); } const o = a[n - 2] && a[n - 1]; A.step(o ? 'The last two are 1 as well.' : 'One of the last two is still 0.', A.arr('nums', a, { hl: { [n - 2]: a[n - 2] ? 'ok' : 'bad', [n - 1]: a[n - 1] ? 'ok' : 'bad' } })); A.step(o ? `${c} operations.` : 'Impossible.', A.text('Result', o ? c : -1, o ? 'ok' : 'bad'));
}
A.scenario('Possible', '[0,1,1,1,0,0]', () => run([0, 1, 1, 1, 0, 0]));
A.scenario('Impossible', '[0,1,1,1]', () => run([0, 1, 1, 1]));
""",
        ),
        dict(
            name='Carry the active flips',
            idea='From left to right there is no choice: a 0 must be flipped by the group that starts there.',
            approach=r"""
**Greedy without changing the array.** The first element can only be changed by the first group, and so on. Whether index `i` is flipped by earlier groups depends only on the two groups starting at `i - 1` and `i - 2`. Keep these as two bits. If the current value is 0, a new group starts here, which must still fit into the array.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two bits.
""",
            code=r"""
class FlipThreeToOnes {
public:
    int minOperations(const std::vector<int>& nums) {
        int operations = 0, last = 0, beforeLast = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int now = 1 ^ nums[i] ^ last ^ beforeLast;  // 1 if a group has to start here
            if (now == 1 && i + 2 >= std::ssize(nums)) return -1;
            operations += now;
            beforeLast = last;
            last = now;
        }
        return operations;
    }
};
""",
            trace=r"""
function run(a) {
  let c = 0, p = 0, q = 0; const S = a.map(() => ''); A.step('Go from left to right and remember only the last two decisions.', A.arr('nums', a), A.arr('group starts here', S)); for (let i = 0; i < a.length; i++) { const v = a[i] ^ p ^ q, f = v ^ 1; if (f && i + 2 >= a.length) { A.step(`Index ${i} is 0 now, but no group of three fits here.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.arr('group starts here', S)); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } c += f; S[i] = f; A.step(`Index ${i}: ${a[i]} after ${p + q} flip${p + q === 1 ? '' : 's'} is ${v}. ${f ? 'Start a group here.' : 'Nothing to do.'}`, A.arr('nums', a, { hl: { [i]: f ? 'cur' : 'ok' } }), A.arr('group starts here', S, { hl: { [i]: f ? 'cur' : '', [i - 1]: 'sel', [i - 2]: 'sel' } }), A.vars({ operations: c })); q = p; p = f; } A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('Possible', '[0,1,1,1,0,0]', () => run([0, 1, 1, 1, 0, 0]));
A.scenario('Impossible', '[0,1,1,1]', () => run([0, 1, 1, 1]));
""",
        ),
    ],
)
