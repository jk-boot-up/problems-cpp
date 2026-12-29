"""767. Reorganize String"""

PROBLEM = dict(
    num=767,
    slug='reorganize-string',
    title='Reorganize String',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Rearrange `s` so that no two adjacent characters are equal. Return any valid arrangement, or `""` if none exists.

**Example**
```
"aab"  → "aba"
"aaab" → ""
```

**Constraints**
* `1 <= s.length <= 500`, lower-case letters
""",
    test=r"""
static ReorganizeString solution;

static void assertValid(const std::string& input, const std::string& out) {
    expectEqual(static_cast<int>(input.size()), std::ssize(out));
    std::string a = input;
    std::string b = out;
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    expectEqual(a, b);
    for (int i = 1; i < std::ssize(out); ++i) expectTrue(out[i - 1] != out[i]);
}

TEST(possible) {
    for (const std::string& s :
         std::vector<std::string>{"aab", "a", "ab", "aabb", "vvvlo", "bfrbs", "aaabbbccc", "zzzzaaabc", "abbabbaaab"})
        assertValid(s, solution.reorganizeString(s));
}

TEST(impossible) {
    expectEqual("", solution.reorganizeString("aaab"));
    expectEqual("", solution.reorganizeString("aa"));
}
""",
    versions=[
        dict(
            name='Heap of letters',
            idea='Always take the most frequent letter that differs from the last one.',
            approach=r"""
**Greedy.** The letter with the most remaining copies is the most urgent. After it was used, it waits for one round and returns to the heap afterwards. If the heap is empty while copies are still waiting, no order exists.

* Time: **O(n log 26)** — one heap operation per letter.
* Space: **O(1)** — at most 26 letters, besides the result.
""",
            code=r"""
class ReorganizeString {
public:
    std::string reorganizeString(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        auto heapOrder = [&](int a, int b) { return count[b] > count[a]; };
        std::priority_queue<int, std::vector<int>, decltype(heapOrder)> heap(heapOrder);
        for (int c = 0; c < 26; ++c)
            if (count[c] > 0) heap.push(c);
        std::string out;
        int waiting = -1;
        while (!heap.empty()) {
            int c = heap.top();
            heap.pop();
            out += static_cast<char>('a' + c);
            --count[c];
            if (waiting >= 0) heap.push(waiting);
            waiting = count[c] > 0 ? c : -1;
        }
        return waiting >= 0 ? "" : out;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(s) {
  const C = {}; for (const c of s) C[c] = (C[c] || 0) + 1; let H = Object.keys(C).sort(), w = null, o = ''; const V = () => [A.arr('heap', H.slice().sort((a, b) => C[b] - C[a] || (a < b ? -1 : 1)).map(c => `${c}: ${C[c]}`), { noIdx: true }), A.vars({ waiting: w ? `${w}: ${C[w]}` : 'nobody' }), A.chars('result', o || ' ')]; A.step('Count the letters and put them into a heap.', A.chars('s', s), V()); while (H.length) { H.sort((a, b) => C[b] - C[a] || (a < b ? -1 : 1)); const c = H.shift(); o += c; C[c]--; const back = w; if (w) H.push(w); w = C[c] ? c : null; A.step(`Take ${c}${back ? `, ${back} returns to the heap` : ''}${w ? `, ${c} waits` : ''}.`, V()); } if (w) { A.step(`Only ${w} is left, but it was just used.`, V()); A.step('Impossible.', A.text('Result', '""', 'bad')); } else A.step('All letters are placed.', A.text('Result', o, 'ok'));
}
A.scenario('Possible', '"aaabbc"', () => run('aaabbc'));
A.scenario('Impossible', '"aaab"', () => run('aaab'));
""",
        ),
        dict(
            name='Fill even slots, then odd',
            idea='Place the most frequent letter on the even positions first, then fill the remaining slots in order.',
            approach=r"""
**Even slots first.** If some letter appears more than `(n + 1) / 2` times it is impossible. Otherwise write the most frequent letter at
positions `0, 2, 4, …`, then continue with every other letter, wrapping from the even positions to `1, 3, 5, …`. Equal letters are written
two apart, and the only way a letter could meet itself after the wrap is ruled out because the most frequent letter went first.

* Time: **O(n)** — counting and one write per letter; the alphabet has a fixed size.
* Space: **O(n)** — the output (26 counters otherwise).
""",
            code=r"""
class ReorganizeString {
public:
    std::string reorganizeString(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        int top = 0;
        for (int c = 1; c < 26; ++c)
            if (count[c] > count[top]) top = c;
        if (count[top] > (n + 1) / 2) return "";
        std::string out(n, '\0');
        int pos = 0;
        for (int k = 0; k < 26; ++k) {
            int c = k == 0 ? top : (k == top ? 0 : k);
            for (; count[c] > 0; --count[c]) {
                if (pos >= n) pos = 1;
                out[pos] = static_cast<char>('a' + c);
                pos += 2;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, cnt = {}; [...s].forEach(c => (cnt[c] = (cnt[c] || 0) + 1));
  const order = Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a] || (a < b ? -1 : 1)), top = order[0];
  A.step(`Count letters. The most frequent is '${top}' × ${cnt[top]}; the limit is ⌈${n}/2⌉ = ${Math.ceil(n / 2)}.`, A.chars('s', s), A.map('counts', cnt));
  if (cnt[top] > Math.ceil(n / 2)) { A.step(`'${top}' appears too often: two copies would have to touch.`, A.text('Result', '""', 'bad')); return; }
  const out = new Array(n).fill('·'); let pos = 0;
  order.forEach(c => {
    const placed = [];
    for (let k = 0; k < cnt[c]; k++) { if (pos >= n) pos = 1; out[pos] = c; placed.push(pos); pos += 2; }
    A.step(`Write '${c}' × ${cnt[c]} at positions ${placed.join(', ')} (every other slot${placed.some(p => p % 2) && placed.some(p => p % 2 === 0) ? ', wrapping to the odd slots' : ''}).`, A.arr('result', out, { hl: Object.fromEntries(placed.map(p => [p, 'ok'])) }));
  });
  A.step(`"${out.join('')}" has no two equal neighbours.`, A.text('Result', out.join(''), 'ok'));
}
A.scenario('Possible', '"aaabbc"', () => run('aaabbc'));
A.scenario('Impossible', '"aaab"', () => run('aaab'));
""",
        ),
    ],
)
