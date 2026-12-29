"""202. Happy Number"""

PROBLEM = dict(
    num=202,
    slug='happy-number',
    title='Happy Number',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
A number is **happy** if repeatedly replacing it with the sum of the squares of its digits eventually reaches `1`. Numbers that
never reach 1 loop forever in a cycle. Return `true` if `n` is happy.

**Example 1**
```
Input:  n = 19
Output: true   (1²+9²=82 → 8²+2²=68 → 6²+8²=100 → 1²+0²+0²=1)
```

**Example 2**
```
Input:  n = 2
Output: false
```

**Constraints**
* `1 <= n <= 2^31 - 1`
""",
    test=r"""
static HappyNumber solution;

static void checks(int n, bool expected) { expectEqual(expected, solution.isHappy(n)); }

TEST(checksTable) {
    checks(19, true);
    checks(2, false);
    checks(1, true);
    checks(7, true);
    checks(4, false);
}
""",
    versions=[
        dict(
            name='Seen set',
            idea='Remember every value; seeing one again means we are in a cycle.',
            approach=r"""
**Hash set.** Keep applying `next` until reaching 1 or a value already in the set.

* Time: **O(log n)** — same number of steps as Floyd.
* Space: **O(log n)** — the set holds the values visited before the cycle closes.
""",
            code=r"""
class HappyNumber {
    static int next(int x) {
        int sum = 0;
        while (x > 0) {
            int d = x % 10;
            sum += d * d;
            x /= 10;
        }
        return sum;
    }

public:
    bool isHappy(int n) {
        MyHashSet<int> seen;
        while (n != 1 && seen.insert(n)) {
            n = next(n);
        }
        return n == 1;
    }
};
""",
            tc='log',
            sc='log',
            trace=r"""
const nx = x => String(x).split('').reduce((s, d) => s + d * d, 0);
function run(n) {
  const seen = new Set();
  while (n !== 1 && !seen.has(n)) { seen.add(n); const m = nx(n); A.step(`${n} → ${String(n).split('').map(d => d + '²').join(' + ')} = ${m}.`, A.hashTable('seen', seen), A.vars({ n: m })); n = m; }
  A.step(n === 1 ? 'Reached 1: happy.' : `${n} was seen before, so we are in a cycle: not happy.`, A.hashTable('seen', seen), A.text('Result', String(n === 1), n === 1 ? 'ok' : 'bad'));
}
A.scenario('Happy', 'n = 19', () => run(19));
A.scenario('Unhappy cycle', 'n = 2', () => run(2));
""",
        ),
        dict(
            name='Floyd cycle detection',
            idea='The digit-square sequence either reaches 1 or falls into a cycle; detect the cycle with fast and slow pointers.',
            approach=r"""
**Fast and slow pointers.** Treat `next(x)` = sum of squared digits as a linked list. `slow` moves one step, `fast` two. If they meet
at 1 the number is happy; if they meet elsewhere, there is a cycle without 1.

* Time: **O(log n)** — the values quickly drop below a few hundred, and each step costs O(number of digits).
* Space: **O(1)** — two numbers.
""",
            code=r"""
class HappyNumber {
    static int next(int x) {
        int sum = 0;
        while (x > 0) {
            int d = x % 10;
            sum += d * d;
            x /= 10;
        }
        return sum;
    }

public:
    bool isHappy(int n) {
        int slow = n, fast = next(n);
        while (fast != 1 && slow != fast) {
            slow = next(slow);
            fast = next(next(fast));
        }
        return fast == 1;
    }
};
""",
            trace=r"""
const nx = x => String(x).split('').reduce((s, d) => s + d * d, 0);
function run(n) {
  let slow = n, fast = nx(n);
  const seq = [n]; let x = n; for (let i = 0; i < 12 && x !== 1; i++) { x = nx(x); seq.push(x); }
  A.step('Each number leads to the sum of the squares of its digits. Run a slow pointer, one step at a time, and a fast pointer, two steps at a time.', A.arr('sequence', seq), A.vars({ slow, fast }));
  let k = 0;
  while (fast !== 1 && slow !== fast && k++ < 20) {
    slow = nx(slow); fast = nx(nx(fast));
    A.step(`slow moves to ${slow}; fast moves to ${fast}.`, A.arr('sequence', seq, { hl: seq.map((v, i) => [i, v === fast ? 'alt' : v === slow ? 'cur' : '']) }), A.vars({ slow, fast }));
  }
  A.step(fast === 1 ? 'fast reached 1, so the number is happy.' : `slow and fast met at ${fast}, which is not 1. That is a cycle, so the number is not happy.`, A.text('Result', String(fast === 1), fast === 1 ? 'ok' : 'bad'));
}
A.scenario('Happy', 'n = 19', () => run(19));
A.scenario('Unhappy cycle', 'n = 2', () => run(2));
""",
        ),
    ],
)
