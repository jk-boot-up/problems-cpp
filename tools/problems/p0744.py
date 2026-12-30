"""744. Find Smallest Letter Greater Than Target"""

PROBLEM = dict(
    num=744,
    slug='find-smallest-letter-greater-than-target',
    title='Find Smallest Letter Greater Than Target',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
`letters` is sorted (non-decreasing) and contains at least two different letters. Return the smallest letter strictly greater than `target`,
or `letters[0]` if none is.

**Example**
```
letters = [c,f,j], target = a → c;  target = c → f;  letters = [x,x,y,y], target = z → x
```

**Constraints**
* `2 <= letters.length <= 10^4`
""",
    test=r"""
static SmallestLetterGreaterThanTarget solution;

TEST(examples) {
    expectEqual('c', solution.nextGreatestLetter({'c', 'f', 'j'}, 'a'));
    expectEqual('f', solution.nextGreatestLetter({'c', 'f', 'j'}, 'c'));
    expectEqual('x', solution.nextGreatestLetter({'x', 'x', 'y', 'y'}, 'z'));
}
""",
    versions=[
        dict(
            name='Linear search',
            idea='Return the first letter that is larger than the target.',
            approach=r"""
**One pass.** The letters are sorted, so the first larger one is also the smallest. If there is none, the search begins again at the first letter.

* Time: **O(n)** — up to all letters.
* Space: **O(1)**
""",
            code=r"""
class SmallestLetterGreaterThanTarget {
public:
    char nextGreatestLetter(const std::string& letters, char target) {
        for (char c : letters)
            if (c > target) return c;
        return letters[0];
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(L, t) {
  A.step(`Search the first letter after ${t}.`, A.arr('letters', L)); for (let i = 0; i < L.length; i++) { const o = L[i] > t; A.step(`${L[i]} is ${o ? 'larger' : 'not larger'}.`, A.arr('letters', L, { hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step(`${L[i]}.`, A.text('Result', L[i], 'ok')); return; } } A.step(`No letter is larger: begin again with ${L[0]}.`, A.arr('letters', L, { hl: { 0: 'ok' } }), A.text('Result', L[0], 'ok'));
}
A.scenario('Between two letters', 'target d', () => run(['c', 'f', 'j', 'm', 'p'], 'd'));
A.scenario('Start again', 'target z', () => run(['x', 'x', 'y', 'y'], 'z'));
""",
        ),
        dict(
            name='Upper-bound binary search',
            idea='Binary-search the first letter strictly greater than the target; wrap around to the first letter if none.',
            approach=r"""
**Upper bound.** Find the first index with `letters[i] > target`; if it is `n`, wrap to 0.

* Time: **O(log n)** — binary search.
* Space: **O(1)** — two indices.
""",
            code=r"""
class SmallestLetterGreaterThanTarget {
public:
    char nextGreatestLetter(const std::string& letters, char target) {
        int lo = 0, hi = std::ssize(letters);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (letters[mid] <= target) lo = mid + 1;
            else hi = mid;
        }
        return letters[lo % std::ssize(letters)];
    }
};
""",
            trace=r"""
function run(letters, t) {
  let lo = 0, hi = letters.length;
  while (lo < hi) { const mid = (lo + hi) >> 1; const go = letters[mid] <= t; A.step(`'${letters[mid]}' ${go ? `≤ '${t}': look right` : `> '${t}': a candidate; look left for a smaller one`}.`, A.arr('letters', letters, { range: [lo, Math.min(hi, letters.length - 1)], hl: { [mid]: 'cur' } })); if (go) lo = mid + 1; else hi = mid; }
  A.step(lo === letters.length ? `No letter is greater than '${t}', so wrap around to '${letters[0]}'.` : `The first letter greater than '${t}' is '${letters[lo]}'.`, A.arr('letters', letters, { hl: { [lo % letters.length]: 'ok' } }), A.text('Result', letters[lo % letters.length], 'ok'));
}
A.scenario('target = d', "letters = [c,f,j,m,p]", () => run(['c', 'f', 'j', 'm', 'p'], 'd'));
""",
        ),
    ],
)
