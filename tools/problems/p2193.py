"""2193. Minimum Number of Moves to Make Palindrome"""

PROBLEM = dict(
    num=2193,
    slug='minimum-number-of-moves-to-make-palindrome',
    title='Minimum Number of Moves to Make Palindrome',
    diff='Hard',
    topic='Fenwick Tree',
    spec=r"""
In one move, two neighbouring characters are swapped. Return the fewest moves that turn `s` into a palindrome (always possible).

**Example**
```
"aabb"   → 2
"letelt" → 2
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters
""",
    test=r"""
static PalindromeMoves solution;

TEST(examples) {
    expectEqual(2, solution.minMovesToMakePalindrome("aabb"));
    expectEqual(2, solution.minMovesToMakePalindrome("letelt"));
    expectEqual(0, solution.minMovesToMakePalindrome("a"));
    expectEqual(4, solution.minMovesToMakePalindrome("caabb"));
    expectEqual(1, solution.minMovesToMakePalindrome("aab"));
}
""",
    versions=[
        dict(
            name='Really swap',
            idea='Bring the partner of the first character to the end, then shrink the text.',
            approach=r"""
**Greedy with two pointers.** Search from the right for the partner of the left character and move it outwards step by step. If there is none, the character belongs in the middle: add its distance to the middle, but leave it where it is and continue with the next one.

* Time: **O(n²)** — a search and shifts for every pair.
* Space: **O(n)** — the characters.
""",
            code=r"""
class PalindromeMoves {
public:
    int minMovesToMakePalindrome(const std::string& s) {
        std::string t = s;
        int moves = 0;
        while (t.size() > 1) {
            int last = std::ssize(t) - 1, partner = static_cast<int>(t.rfind(t[0]));
            if (partner == 0) {
                moves += last / 2;
            } else {
                moves += last - partner;
                t.erase(partner, 1);
            }
            t.erase(0, 1);
        }
        return moves;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let t = [...s], m = 0; A.step('Look at the first character.', A.chars('text', t)); while (t.length > 1) { const e = t.length - 1, p = t.lastIndexOf(t[0]); if (!p) { m += e / 2; A.step(`${t[0]} has no partner: ${e / 2} moves to the middle later.`, A.chars('text', t, { hl: { 0: 'alt' } }), A.vars({ moves: m })); } else { m += e - p; A.step(`The last ${t[0]} is at ${p}: ${e - p} move${e - p === 1 ? '' : 's'} to the end.`, A.chars('text', t, { hl: { 0: 'ok', [p]: 'ok' } }), A.vars({ moves: m })); t.splice(p, 1); } t.shift(); A.step('Continue with the rest.', A.chars('text', t)); } A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('Even length', '"letelt"', () => run('letelt'));
A.scenario('Character in the middle', '"caabb"', () => run('caabb'));
""",
        ),
        dict(
            name='Target positions and inversions',
            idea='Decide where each character has to go; the number of swaps is the number of inversions.',
            approach=r"""
**Pairs from outside to inside.** The first character without a partner is matched with its last remaining copy; they get the next outer places on both sides. A character without a partner goes to the middle. This yields a target for each position. Sorting by neighbouring swaps takes as many swaps as there are pairs in the wrong order; a Fenwick tree counts them.

* Time: **O(n log n)** — one update and one query per character.
* Space: **O(n)** — targets, position lists and tree.
""",
            code=r"""
class PalindromeMoves {
public:
    int minMovesToMakePalindrome(const std::string& s) {
        int n = std::ssize(s), place = 0;
        std::vector<std::deque<int>> at;
        for (int c = 0; c < 26; ++c) at.emplace_back();
        for (int i = 0; i < n; ++i) at[s[i] - 'a'].push_back(i);
        std::vector<int> target(n, -1);
        for (int i = 0; i < n; ++i) {
            if (target[i] >= 0) continue;
            std::deque<int>& same = at[s[i] - 'a'];
            same.pop_front();
            if (same.empty()) target[i] = n / 2;
            else {
                target[i] = place;
                target[same.back()] = n - 1 - place++;
                same.pop_back();
            }
        }
        std::vector<int> tree(n + 1);
        int moves = 0;
        for (int i = 0; i < n; ++i) {
            moves += i;  // all earlier ones, minus those with a smaller target
            for (int k = target[i] + 1; k > 0; k &= k - 1) moves -= tree[k];
            for (int k = target[i] + 1; k <= n; k += k & -k) ++tree[k];
        }
        return moves;
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, T = new Array(n).fill(''); let p = 0; A.step('Match characters from outside to inside.', A.chars('s', s), A.arr('target', T)); for (let i = 0; i < n; i++) { if (T[i] !== '') continue; let j = n - 1; while (s[j] !== s[i] || T[j] !== '') j--; if (j === i) { T[i] = Math.floor(n / 2); A.step(`${s[i]} at ${i} has no partner: it goes to the middle, ${T[i]}.`, A.chars('s', s, { hl: { [i]: 'alt' } }), A.arr('target', T, { hl: { [i]: 'alt' } })); } else { T[i] = p; T[j] = n - 1 - p++; A.step(`${s[i]} at ${i} and its last copy at ${j}: targets ${T[i]} and ${T[j]}.`, A.chars('s', s, { hl: { [i]: 'ok', [j]: 'ok' } }), A.arr('target', T, { hl: { [i]: 'ok', [j]: 'ok' } })); } } let m = 0; for (let i = 1; i < n; i++) { const L = T.slice(0, i).flatMap((x, k) => (x > T[i] ? [k] : [])); m += L.length; A.step(`Target ${T[i]}: ${L.length} earlier target${L.length === 1 ? ' is' : 's are'} larger.`, A.arr('target', T, { range: [0, i], hl: { [i]: 'cur', ...Object.fromEntries(L.map(k => [k, 'bad'])) } }), A.vars({ moves: m })); } A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('Even length', '"letelt"', () => run('letelt'));
A.scenario('Character in the middle', '"caabb"', () => run('caabb'));
""",
        ),
    ],
)
