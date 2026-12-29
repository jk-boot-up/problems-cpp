"""201. Bitwise AND of Numbers Range"""

PROBLEM = dict(
    num=201,
    slug='bitwise-and-of-numbers-range',
    title='Bitwise AND of Numbers Range',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return the bitwise AND of all integers in the inclusive range `[left, right]`.

**Example**
```
[5, 7] → 4,   [0, 0] → 0,   [1, 2147483647] → 0
```

**Constraints**
* `0 <= left <= right <= 2^31 - 1`
""",
    test=r"""
static RangeBitwiseAnd solution;

static void ands(int left, int right, int expected) { expectEqual(expected, solution.rangeBitwiseAnd(left, right)); }

TEST(andsTable) {
    ands(5, 7, 4);
    ands(0, 0, 0);
    ands(1, 2147483647, 0);
    ands(12, 15, 12);
    ands(6, 6, 6);
}
""",
    versions=[
        dict(
            name='Combine all numbers',
            idea='Apply the operation to each number until the result is 0.',
            approach=r"""
**Direct translation.** Once the result is 0, it stays 0, so the loop can end. For ranges with a large common part, all numbers must be visited. `long long` avoids an endless loop at the largest `int`.

* Time: **O(n)** — for a range with `n` numbers.
* Space: **O(1)**
""",
            code=r"""
class RangeBitwiseAnd {
public:
    int rangeBitwiseAnd(int left, int right) {
        int out = left;
        for (long long x = left; x <= right && out != 0; ++x) out &= static_cast<int>(x);
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(l, r) {
  const w = r.toString(2).length, B = x => x.toString(2).padStart(w, '0'); let o = l; A.step(`Begin with ${l}.`, A.chars('result', B(o))); for (let x = l + 1; x <= r && o; x++) { o &= x; A.step(`Combine with ${x}: ${o}.`, A.chars(`${x}`, B(x), { hl: Object.fromEntries([...B(x)].map((c, i) => [i, c === '1' ? 'sel' : 'bad'])) }), A.chars('result', B(o), { hl: Object.fromEntries([...B(o)].map((c, i) => [i, c]).filter(p => p[1] === '1').map(p => [p[0], 'ok'])) })); } A.step(o ? 'The range is finished.' : 'The result is 0 and cannot change any more.', A.text('Result', o, 'ok'));
}
A.scenario('Short range', '5 to 7', () => run(5, 7));
A.scenario('Ends early', '6 to 20', () => run(6, 20));
""",
        ),
        dict(
            name='Common prefix by shifting',
            idea='Only the common binary prefix of left and right survives; every lower bit flips somewhere in the range.',
            approach=r"""
**Shift until equal.** While `left != right`, shift both right and count the shifts. The remaining value is the common prefix; shift it
back left. Any bit below the prefix is 0 for at least one number in the range.

* Time: **O(1)** — at most 31 shifts.
* Space: **O(1)** — a shift counter.
""",
            code=r"""
class RangeBitwiseAnd {
public:
    int rangeBitwiseAnd(int left, int right) {
        int shift = 0;
        while (left != right) {
            left >>= 1;
            right >>= 1;
            ++shift;
        }
        return left << shift;
    }
};
""",
            trace=r"""
function run(l, r) {
  const b = v => v.toString(2).padStart(5, '0').split('');
  const L0 = l; let shift = 0;
  A.step(`AND of every number from ${l} to ${r}. Only the shared high prefix of ${l} and ${r} survives.`, A.arr(`${l}`, b(l), { noIdx: true }), A.arr(`${r}`, b(r), { noIdx: true }));
  while (l !== r) { l >>= 1; r >>= 1; shift++; A.step(`They differ, so drop the lowest bit of both (${shift} dropped).`, A.arr('left', b(l), { noIdx: true }), A.arr('right', b(r), { noIdx: true })); }
  const res = l << shift;
  A.step(`They match: the common prefix is ${l.toString(2)}. Shift it back by ${shift}: ${res}.`, A.arr('result', b(res), { noIdx: true, hl: Object.fromEntries([...Array(5 - shift).keys()].map(i => [i, 'ok'])) }), A.text('Result', res, 'ok'));
}
A.scenario('[5, 7]', 'left = 5, right = 7', () => run(5, 7));
A.scenario('[12, 15]', 'left = 12, right = 15', () => run(12, 15));
""",
        ),
        dict(
            name='Remove the lowest ones',
            idea='Clear the last 1 of the right number until it is not larger than the left one.',
            approach=r"""
**Skip many numbers at once.** `right & (right - 1)` removes the lowest 1. This number still lies in the range as long as it is not below `left`, so its missing bits are 0 in the result anyway. What is left is the common beginning.

* Time: **O(1)** — at most 31 steps, one per 1 of `right`.
* Space: **O(1)**
""",
            code=r"""
class RangeBitwiseAnd {
public:
    int rangeBitwiseAnd(int left, int right) {
        while (right > left) right &= right - 1;
        return right;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(l, r) {
  const w = r.toString(2).length, B = x => x.toString(2).padStart(w, '0'); A.step(`From ${l} to ${r}.`, A.chars(`left = ${l}`, B(l)), A.chars(`right = ${r}`, B(r))); while (r > l) { const n = r & (r - 1), k = [...B(r)].findIndex((c, i) => c !== B(n)[i]); A.step(`${r} is larger than ${l}: remove the lowest 1.`, A.chars(`left = ${l}`, B(l)), A.chars(`right = ${r}`, B(r), { hl: { [k]: 'bad' } })); r = n; A.step(`${r} is left.`, A.chars(`left = ${l}`, B(l)), A.chars(`right = ${r}`, B(r), { hl: { [k]: 'ok' } })); } A.step(`${r} is not larger than ${l}: finished.`, A.text('Result', r, 'ok'));
}
A.scenario('Short range', '5 to 7', () => run(5, 7));
A.scenario('Common beginning', '12 to 15', () => run(12, 15));
""",
        ),
    ],
)
