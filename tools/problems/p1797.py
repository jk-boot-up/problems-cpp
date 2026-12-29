"""1797. Design Authentication Manager"""

PROBLEM = dict(
    num=1797,
    slug='design-authentication-manager',
    title='Design Authentication Manager',
    diff='Medium',
    topic='Design',
    spec=r"""
Tokens expire `timeToLive` seconds after they are generated or renewed. Implement `generate(id, now)`, `renew(id, now)` (ignored for missing or expired tokens) and
`countUnexpiredTokens(now)`. A token expiring at time `t` is already dead at time `t`. Times strictly increase.

**Example**
```
timeToLive = 5
renew("aaa",1) ignored, generate("aaa",2), count(6) → 1
generate("bbb",7), renew("aaa",8) ignored (expired at 7), renew("bbb",10), count(15) → 0
```

**Constraints**
* up to `2000` calls of each kind
""",
    test=r"""
TEST(examples) {
    AuthenticationManager m(5);
    m.renew("aaa", 1);
    m.generate("aaa", 2);
    expectEqual(1, m.countUnexpiredTokens(6));
    m.generate("bbb", 7);
    m.renew("aaa", 8);
    m.renew("bbb", 10);
    expectEqual(0, m.countUnexpiredTokens(15));
    m.generate("c", 16);
    m.renew("c", 18);
    expectEqual(1, m.countUnexpiredTokens(21));
    expectEqual(0, m.countUnexpiredTokens(23));
}
""",
    versions=[
        dict(
            name='Check every token on count',
            idea='Store the expiry of each token and count those later than now.',
            approach=r"""
**Lazy map.** `generate` stores `now + timeToLive`. `renew` updates it only if the stored expiry is still in the future. Counting scans all tokens ever
created.

* Time: **O(n)** — per count; the others are O(1).
* Space: **O(n)** — expired tokens are never removed.
""",
            code=r"""
class AuthenticationManager {
    int timeToLive = 0;
    MyHashMap<std::string, int> expiry;

public:
    explicit AuthenticationManager(int timeToLive) : timeToLive(timeToLive) {}

    void generate(const std::string& tokenId, int currentTime) { expiry[tokenId] = currentTime + timeToLive; }

    void renew(const std::string& tokenId, int currentTime) {
        if (expiry.getOrDefault(tokenId, 0) > currentTime) generate(tokenId, currentTime);
    }

    int countUnexpiredTokens(int currentTime) {
        int alive = 0;
        for (int e : expiry.values())
            if (e > currentTime) ++alive;
        return alive;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(ttl, ops) {
  const exp = new Map(); A.step(`Remember when each token dies (${ttl} seconds after its last renewal).`, A.map('expiry', exp));
  for (const [op, a, b] of ops) { if (op === 'count') { const c = [...exp.values()].filter(e => e > a).length; A.step(`count at ${a}: check all ${exp.size} tokens, ${c} expire later.`, A.map('expiry', exp), A.text('Returned', c, 'ok')); } else if (op === 'renew' && !(exp.get(a) > b)) A.step(`renew("${a}") at ${b}: missing or expired, ignore.`, A.map('expiry', exp)); else { exp.set(a, b + ttl); A.step(`${op}("${a}") at ${b}: expires at ${b + ttl}.`, A.map('expiry', exp)); } }
}
A.scenario('LeetCode example', 'timeToLive 5', () => run(5, [['renew', 'aaa', 1], ['generate', 'aaa', 2], ['count', 6], ['generate', 'bbb', 7], ['renew', 'aaa', 8], ['renew', 'bbb', 10], ['count', 15]]));
""",
        ),
        dict(
            name='Expiry order with a linked queue',
            idea='All tokens live equally long, so the order of renewal is the order of expiry: drop dead tokens from the front.',
            approach=r"""
**Queue with stale entries.** Time only moves forward and every token lives equally long, so a queue of `(id, expiry)` in call order is sorted by expiry. A map
holds each token's *current* expiry. Before any action, pop entries from the front that have expired; delete the token only if the popped entry is its
current one (a renewed token has a newer entry further back).

* Time: **O(1)** — amortized: every entry is pushed and popped once.
* Space: **O(n)** — live tokens and stale entries.
""",
            code=r"""
class AuthenticationManager {
    struct Entry {
        std::string id;
        int expiry;
    };

    int timeToLive = 0;
    MyHashMap<std::string, int> expiry;
    std::queue<Entry> queue;

public:
    explicit AuthenticationManager(int timeToLive) : timeToLive(timeToLive) {}

    void generate(const std::string& tokenId, int currentTime) {
        expiry[tokenId] = currentTime + timeToLive;
        queue.push(Entry{tokenId, currentTime + timeToLive});
    }

    void renew(const std::string& tokenId, int currentTime) {
        expire(currentTime);
        if (expiry.contains(tokenId)) generate(tokenId, currentTime);
    }

    int countUnexpiredTokens(int currentTime) {
        expire(currentTime);
        return std::ssize(expiry);
    }

private:
    void expire(int now) {
        while (!queue.empty() && queue.front().expiry <= now) {
            Entry e = std::move(queue.front());
            queue.pop();
            if (expiry.getOrDefault(e.id, 0) == e.expiry) expiry.erase(e.id);
        }
    }
};
""",
            trace=r"""
function run(ttl, ops) {
  const exp = new Map(), q = []; const V = () => [A.arr('queue id@expiry (front first)', q.map(e => `${e[0]}@${e[1]}`), { noIdx: true }), A.map('current expiry', exp)];
  A.step(`Every token lives ${ttl} seconds.`, V());
  for (const [op, a, b] of ops) {
    const now = op === 'count' ? a : b, dead = []; if (op !== 'generate') while (q.length && q[0][1] <= now) { const e = q.shift(); if (exp.get(e[0]) === e[1]) { exp.delete(e[0]); dead.push(e[0]); } }
    if (dead.length) A.step(`Time ${now}: ${dead.join(', ')} expired.`, V());
    if (op === 'count') A.step(`count at ${now}: ${exp.size} alive.`, V(), A.text('Returned', exp.size, 'ok'));
    else if (op === 'renew' && !exp.has(a)) A.step(`renew("${a}") at ${now}: no live token, ignore.`, V());
    else { exp.set(a, now + ttl); q.push([a, now + ttl]); A.step(`${op}("${a}") at ${now}: now expires at ${now + ttl}.`, V()); }
  }
}
A.scenario('LeetCode example', 'timeToLive 5', () => run(5, [['renew', 'aaa', 1], ['generate', 'aaa', 2], ['count', 6], ['generate', 'bbb', 7], ['renew', 'aaa', 8], ['renew', 'bbb', 10], ['count', 15]]));
A.scenario('Renewal leaves a stale entry', 'timeToLive 5', () => run(5, [['generate', 'c', 1], ['renew', 'c', 4], ['count', 7], ['count', 9]]));
""",
        ),
    ],
)
