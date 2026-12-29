"""950. Reveal Cards In Increasing Order"""

PROBLEM = dict(
    num=950,
    slug='reveal-cards-in-increasing-order',
    title='Reveal Cards In Increasing Order',
    diff='Medium',
    topic='Queue',
    spec=r"""
A deck is revealed like this: reveal the top card and remove it, then move the next top card to the bottom; repeat until empty. Order the
deck so the cards are revealed in **increasing** order.

**Example**
```
[17,13,11,2,3,5,7] → [2,13,3,11,5,17,7]
```

**Constraints**
* `1 <= deck.length <= 1000`, distinct values
""",
    test=r"""
static RevealCardsIncreasing solution;

TEST(examples) {
    expectEqual({2, 13, 3, 11, 5, 17, 7}, solution.deckRevealedIncreasing({17, 13, 11, 2, 3, 5, 7}));
    expectEqual({1, 1000}, solution.deckRevealedIncreasing({1000, 1}));
    expectEqual({4}, solution.deckRevealedIncreasing({4}));
}
""",
    versions=[
        dict(
            name='Simulate on indices',
            idea='Simulate the reveal process on positions instead of cards, then drop the sorted cards into the positions in reveal order.',
            approach=r"""
**Positions.** Put positions `0..n-1` in a queue. Run the process on the queue: the position at the front is revealed next (give it the
next smallest card), then the following position moves to the back.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the queue.
""",
            code=r"""
class RevealCardsIncreasing {
public:
    std::vector<int> deckRevealedIncreasing(const std::vector<int>& deck) {
        int n = std::ssize(deck);
        std::vector<int> sorted = deck;
        std::vector<int> out(n);
        std::sort(sorted.begin(), sorted.end());
        std::queue<int> queue;
        for (int i = 0; i < n; ++i) queue.push(i);
        for (int card : sorted) {
            out[queue.front()] = card;
            queue.pop();
            if (!queue.empty()) {
                const int front = queue.front();
                queue.pop();
                queue.push(front);
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(deck) {
  const n = deck.length, s = deck.slice().sort((a, b) => a - b), out = new Array(n).fill('·'), q = [...Array(n).keys()];
  A.step('Play the reveal process on positions. Whatever position is revealed k-th gets the k-th smallest card.', A.arr('sorted cards', s), A.arr('queue of positions', q));
  s.forEach((c, k) => {
    const p = q.shift(); out[p] = c; let moved = null;
    if (q.length) { moved = q.shift(); q.push(moved); }
    A.step(`Reveal position ${p}: it gets ${c}.${moved !== null ? ` Then position ${moved} goes to the back.` : ''}`, A.arr('sorted cards', s, { hl: { [k]: 'ok' } }), A.arr('deck', out, { hl: { [p]: 'ok' } }), A.arr('queue of positions', q));
  });
  A.step(`Deck order: [${out}].`, A.arr('deck', out));
}
A.scenario('Example', '[17,13,11,2,3,5,7]', () => run([17, 13, 11, 2, 3, 5, 7]));
""",
        ),
        dict(
            name='Run the process backwards',
            idea='Begin with the largest card and undo each step.',
            approach=r"""
**Reverse simulation.** The last revealed card is the largest. Before each earlier step, the last card of the deck was on top and was moved to the end, so take it back to the front. Then put the next smaller card on top.

* Time: **O(n log n)** — sorting; the rest is linear.
* Space: **O(n)** — the deck.
""",
            code=r"""
class RevealCardsIncreasing {
public:
    std::vector<int> deckRevealedIncreasing(std::vector<int> deck) {
        std::sort(deck.begin(), deck.end());
        std::deque<int> cards;
        for (int i = std::ssize(deck) - 1; i >= 0; --i) {
            if (!cards.empty()) {
                const int back = cards.back();
                cards.pop_back();
                cards.push_front(back);
            }
            cards.push_front(deck[i]);
        }
        std::vector<int> out(deck.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            out[i] = cards.front();
            cards.pop_front();
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(D) {
  const S = D.slice().sort((a, b) => a - b), Q = []; A.step('Sort the cards and begin with the largest.', A.arr('sorted', S)); for (let i = S.length - 1; i >= 0; i--) { const m = Q.length ? Q.pop() : null; if (m !== null) Q.unshift(m); Q.unshift(S[i]); A.step(m === null ? `${S[i]} is the first card of the deck.` : `Move ${m} from the end to the front and put ${S[i]} on top.`, A.arr('sorted', S, { hl: { [i]: 'cur' } }), A.arr('deck', Q, { hl: { 0: 'ok', ...(m === null ? {} : { 1: 'sel' }) } })); } A.step('Done.', A.arr('Result', Q));
}
A.scenario('Seven cards', '[17,13,11,2,3,5,7]', () => run([17, 13, 11, 2, 3, 5, 7]));
A.scenario('Two cards', '[1000,1]', () => run([1000, 1]));
""",
        ),
    ],
)
