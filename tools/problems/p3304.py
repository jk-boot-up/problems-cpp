"""3304. Find the K-th Character in String Game I"""

PROBLEM = dict(
    num=3304,
    slug='find-the-k-th-character-in-string-game-i',
    title='Find the K-th Character in String Game I',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Begin with `"a"`. In each operation, append the string in which every letter is replaced by its successor (`z` by `a`): `a`, `ab`, `abbc`, … Return the `k`-th letter, counted from 1.

**Example**
```
k = 5  → 'b'
k = 10 → 'c'
```

**Constraints**
* `1 <= k <= 500`
""",
    test=r"""
static StringGameCharacter solution;

TEST(examples) {
    expectEqual('b', solution.kthCharacter(5));
    expectEqual('c', solution.kthCharacter(10));
    expectEqual('a', solution.kthCharacter(1));
    expectEqual('i', solution.kthCharacter(256));
}
""",
    versions=[
        dict(
            name='Build the string',
            idea='Double the string until it is long enough.',
            approach=r"""
**Simulation.** The length doubles with each operation, so at most `2k` letters are written.

* Time: **O(k)** — the last doubling dominates.
* Space: **O(k)** — the string.
""",
            code=r"""
class StringGameCharacter {
public:
    char kthCharacter(int k) {
        std::string word = std::string("a");
        while (std::ssize(word) < k) {
            for (int i = 0, n = std::ssize(word); i < n; ++i) {
                char c = word[i];
                word += c == 'z' ? 'a' : static_cast<char>(c + 1);
            }
        }
        return word[k - 1];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(k) {
  let w = 'a'; A.step(`Double the string until it has ${k} letters.`, A.chars('word', w)); while (w.length < k) { const n = w.length, t = [...w].map(c => (c === 'z' ? 'a' : String.fromCharCode(c.charCodeAt(0) + 1))).join(''); w += t; A.step(`Append ${t}.`, A.chars('word', w, { range: [n, 2 * n - 1] }), A.vars({ length: w.length })); } A.step(`Letter number ${k}.`, A.chars('word', w, { hl: { [k - 1]: 'ok' } })); A.step(`${w[k - 1]}.`, A.text('Result', w[k - 1], 'ok'));
}
A.scenario('Four operations', 'k = 10', () => run(10));
A.scenario('Three operations', 'k = 5', () => run(5));
""",
        ),
        dict(
            name='Count the ones',
            idea='Each set bit of k − 1 means one jump from the second half to the first, which costs one letter.',
            approach=r"""
**Binary positions.** Count positions from 0. In a string of length `2^b`, position `p` in the second half is the successor of position `p - 2^(b-1)`. This removes the highest bit and adds 1 to the letter. So the letter is `a` plus the number of set bits of `k - 1`.

* Time: **O(log k)** — one step per bit.
* Space: **O(1)**
""",
            code=r"""
class StringGameCharacter {
public:
    char kthCharacter(int k) { return static_cast<char>('a' + std::popcount(static_cast<unsigned>(k - 1)) % 26); }
};
""",
            trace=r"""
function run(k) {
  let p = k - 1, c = 0; const W = Math.max(1, p.toString(2).length), B = [...p.toString(2)]; A.step(`Position ${p} from 0, in binary ${p.toString(2)}.`, A.chars('position in binary', B)); for (let b = W - 1; b >= 0; b--) { const o = (p >> b) & 1; if (o) c++; A.step(o ? `Bit ${1 << b} is set: position ${p % (1 << (b + 1))} is in the second half of ${1 << (b + 1)}. One letter further.` : `Bit ${1 << b} is not set: first half, same letter.`, A.chars('position in binary', B, { hl: { [W - 1 - b]: o ? 'ok' : 'sel' } }), A.vars({ position: p % (1 << b), letter: String.fromCharCode(97 + c % 26) })); } const r = String.fromCharCode(97 + c % 26); A.step(`${c} set bit${c === 1 ? '' : 's'}: a + ${c} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two set bits', 'k = 10', () => run(10));
A.scenario('Many set bits', 'k = 24', () => run(24));
""",
        ),
    ],
)
