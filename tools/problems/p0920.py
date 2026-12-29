"""920. Number of Music Playlists"""

PROBLEM = dict(
    num=920,
    slug='number-of-music-playlists',
    title='Number of Music Playlists',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Create a playlist of `goal` songs from `n` different ones so that each song is played at least once, and a song is repeated only after at least `k` other songs. Return the number of playlists modulo `10^9 + 7`.

**Example**
```
n = 3, goal = 3, k = 1 → 6
n = 2, goal = 3, k = 0 → 6
n = 2, goal = 3, k = 1 → 2   ([1,2,1], [2,1,2])
```

**Constraints**
* `0 <= k < n <= goal <= 100`
""",
    test=r"""
static MusicPlaylists solution;

TEST(examples) {
    expectEqual(6, solution.numMusicPlaylists(3, 3, 1));
    expectEqual(6, solution.numMusicPlaylists(2, 3, 0));
    expectEqual(2, solution.numMusicPlaylists(2, 3, 1));
    expectEqual(36, solution.numMusicPlaylists(3, 4, 0));
}
""",
    versions=[
        dict(
            name='Inclusion and exclusion',
            idea='Count lists that may leave out songs, then correct with alternating signs.',
            approach=r"""
**Leave out songs.** With only `m` songs available and repeats after `k` others, there are `m! / (m - k)! · (m - k)^(goal - k)` lists, which need not use all songs. Alternating sums over the number of left-out songs remove those that miss some: `Σ (-1)^(n - m) · C(n, m) · lists(m)`. All factorials cancel nicely with modular inverses.

* Time: **O(n log goal)** — one fast power per term.
* Space: **O(n)** — factorials.
""",
            code=r"""
class MusicPlaylists {
    static constexpr long long MOD = 1'000'000'007;

public:
    int numMusicPlaylists(int n, int goal, int k) {
        std::vector<long long> factorial(n + 1);
        factorial[0] = 1;
        for (int i = 1; i <= n; ++i) factorial[i] = factorial[i - 1] * i % MOD;
        long long sum = 0;
        for (int m = k + 1; m <= n; ++m) {
            long long term = power(m - k, goal - k) * power(factorial[n - m] * factorial[m - k] % MOD, MOD - 2) % MOD;
            sum += (n - m) % 2 == 0 ? term : MOD - term;
        }
        return static_cast<int>(sum % MOD * factorial[n] % MOD);
    }

private:
    long long power(long long base, long long exponent) {
        long long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(n, g, k) {
  const F = x => (x < 2 ? 1 : x * F(x - 1)); let s = 0; A.step('Count the lists that use only some of the songs, with alternating signs.', A.vars({ n, goal: g, k })); for (let m = n; m > k; m--) { const l = F(m) / F(m - k) * (m - k) ** (g - k), c = F(n) / F(m) / F(n - m), q = (n - m) % 2 ? -1 : 1; s += q * c * l; A.step(`Only ${m} song${m > 1 ? 's' : ''}: ${c} choice${c > 1 ? 's' : ''} of songs × ${l} lists, ${q > 0 ? 'add' : 'subtract'} ${c * l}.`, A.vars({ choices: c, lists: l, sum: s })); } A.step(`With ${k} or fewer songs no list of this length is possible.`, A.vars({ sum: s })); A.step(`${s} playlists.`, A.text('Result', s, 'ok'));
}
A.scenario('One song in between', 'n = 3, goal = 5, k = 1', () => run(3, 5, 1));
""",
        ),
        dict(
            name='DP over length and different songs',
            idea='The next song is either new or one that was not among the last k.',
            approach=r"""
**Last song.** `ways[j]` for the current length counts the lists with `j` different songs. Append a new song: `n - (j - 1)` choices from a list with `j - 1`. Or repeat one: the last `k` songs are forbidden and all different, so `j - k` remain.

* Time: **O(goal · n)** — each length and number of songs.
* Space: **O(n)** — one row.
""",
            code=r"""
class MusicPlaylists {
public:
    int numMusicPlaylists(int n, int goal, int k) {
        long long mod = 1'000'000'007;
        std::vector<long long> ways(n + 1);
        ways[0] = 1;
        for (int length = 1; length <= goal; ++length) {
            for (int j = n; j > 0; --j) ways[j] = (ways[j - 1] * (n - j + 1) + ways[j] * std::max(0, j - k)) % mod;
            ways[0] = 0;
        }
        return static_cast<int>(ways[n]);
    }
};
""",
            trace=r"""
function run(n, g, k) {
  let w = [1, ...new Array(n).fill(0)]; A.step(`${n} songs, length ${g}, at least ${k} other song${k === 1 ? '' : 's'} before a repeat.`, A.arr('lists by number of different songs', w)); for (let l = 1; l <= g; l++) { const o = w.slice(); w = o.map((x, j) => (j ? o[j - 1] * (n - j + 1) + x * Math.max(0, j - k) : 0)); const t = w.map((x, j) => (x ? `${j} different: ${o[j - 1]} × ${n - j + 1} new + ${o[j]} × ${Math.max(0, j - k)} repeated = ${x}` : '')).filter(Boolean); A.step(`Length ${l}. ${t.join('; ')}.`, A.arr('before', o), A.arr('lists by number of different songs', w, { hl: Object.fromEntries(w.map((x, j) => [j, x ? 'ok' : ''])) })); } A.step(`All ${n} songs must occur: ${w[n]}.`, A.text('Result', w[n], 'ok'));
}
A.scenario('Free repeats', 'n = 2, goal = 3, k = 0', () => run(2, 3, 0));
A.scenario('One song in between', 'n = 3, goal = 5, k = 1', () => run(3, 5, 1));
""",
        ),
    ],
)
