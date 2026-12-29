"""735. Asteroid Collision"""

PROBLEM = dict(
    num=735,
    slug='asteroid-collision',
    title='Asteroid Collision',
    diff='Medium',
    topic='Stack',
    spec=r"""
Each asteroid's size is `|a|` and its direction is its sign (`+` right, `-` left); all move at the same speed. When two meet, the smaller
explodes; equal sizes both explode. Return the asteroids left after all collisions.

**Example**
```
[5,10,-5] → [5,10],   [8,-8] → [],   [10,2,-5] → [10],   [-2,-1,1,2] → [-2,-1,1,2]
```

**Constraints**
* `2 <= n <= 10^4`; `a != 0`
""",
    test=r"""
static AsteroidCollision solution;

TEST(examples) {
    expectEqual({5, 10}, solution.asteroidCollision({5, 10, -5}));
    expectEqual({}, solution.asteroidCollision({8, -8}));
    expectEqual({10}, solution.asteroidCollision({10, 2, -5}));
    expectEqual({-2, -1, 1, 2}, solution.asteroidCollision({-2, -1, 1, 2}));
}
""",
    versions=[
        dict(
            name='Search the next collision',
            idea='Find two neighbours that fly towards each other and resolve them, until there are none.',
            approach=r"""
**Simulation on a list.** Only a positive number directly followed by a negative one collides. Remove the smaller one, or both if they are equal, and start the search again.

* Time: **O(n²)** — up to `n` collisions, each with a new search.
* Space: **O(n)** — the list.
""",
            code=r"""
class AsteroidCollision {
public:
    std::vector<int> asteroidCollision(const std::vector<int>& asteroids) {
        std::vector<int> row(asteroids.begin(), asteroids.end());
        int i;
        while ((i = nextCollision(row)) >= 0) {
            int sum = row[i] + row[i + 1];  // the sign shows the winner
            if (sum >= 0) row.erase(row.begin() + i + 1);
            if (sum <= 0) row.erase(row.begin() + i);
        }
        return row;
    }

private:
    int nextCollision(const std::vector<int>& row) {
        for (int i = 0; i + 1 < std::ssize(row); ++i)
            if (row[i] > 0 && row[i + 1] < 0) return i;
        return -1;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); A.step('Positive numbers fly to the right, negative ones to the left.', A.arr('row', a)); for (;;) { const i = a.findIndex((x, j) => x > 0 && a[j + 1] < 0); if (i < 0) break; const [x, y] = [a[i], a[i + 1]], s = x + y; A.step(`${x} meets ${y}: ${s > 0 ? `${x} survives` : s < 0 ? `${y} survives` : 'both explode'}.`, A.arr('row', a, { hl: { [i]: s > 0 ? 'ok' : 'bad', [i + 1]: s < 0 ? 'ok' : 'bad' } })); a.splice(s > 0 ? i + 1 : i, s ? 1 : 2); A.step(`${a.length} left.`, A.arr('row', a)); } A.step('Nobody meets any more.', A.arr('row', a)); A.step('These remain.', A.arr('Result', a, { noIdx: true }));
}
A.scenario('Chain collision', '[10,2,-5]', () => run([10, 2, -5]));
A.scenario('Several collisions', '[5,10,-5,-15,3]', () => run([5, 10, -5, -15, 3]));
""",
        ),
        dict(
            name='Stack of survivors',
            idea='A stack of surviving asteroids; a left-moving one collides with right-moving ones on top until it dies or none remain.',
            approach=r"""
**Stack.** Right-movers just push. A left-mover fights the right-movers on top of the stack: it destroys smaller ones, dies against larger
ones, and both vanish on a tie. If it survives, push it.

* Time: **O(n)** — each asteroid is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class AsteroidCollision {
public:
    std::vector<int> asteroidCollision(const std::vector<int>& asteroids) {
        std::stack<int> stack;
        for (int a : asteroids) {
            bool alive = true;
            while (alive && a < 0 && !stack.empty() && stack.top() > 0) {
                int top = stack.top();
                if (top < -a) stack.pop();
                else {
                    alive = false;
                    if (top == -a) stack.pop();
                }
            }
            if (alive) stack.push(a);
        }
        std::vector<int> out(stack.size());
        for (int i = std::ssize(out) - 1; i >= 0; --i) {
            out[i] = stack.top();
            stack.pop();
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const st = [];
  a.forEach((x, i) => {
    let alive = true;
    while (alive && x < 0 && st.length && st[st.length - 1] > 0) {
      const top = st[st.length - 1];
      if (top < -x) { st.pop(); A.step(`${x} hits ${top}: ${top} is smaller and explodes.`, A.arr('asteroids', a, { hl: { [i]: 'cur' } }), A.stack('survivors', st)); }
      else { alive = false; if (top === -x) { st.pop(); A.step(`${x} hits ${top}: equal sizes, both explode.`, A.arr('asteroids', a, { hl: { [i]: 'bad' } }), A.stack('survivors', st)); } else A.step(`${x} hits ${top}: ${x} is smaller and explodes.`, A.arr('asteroids', a, { hl: { [i]: 'bad' } }), A.stack('survivors', st)); }
    }
    if (alive) { st.push(x); A.step(`${x} ${x > 0 ? 'moves right' : 'meets nothing'}: it survives for now.`, A.arr('asteroids', a, { hl: { [i]: 'ok' } }), A.stack('survivors', st)); }
  });
  A.step(`Survivors: [${st}].`, A.text('Result', JSON.stringify(st), 'ok'));
}
A.scenario('Chain collision', 'asteroids = [10,2,-5]', () => run([10, 2, -5]));
A.scenario('Mixed', 'asteroids = [5,10,-5,-15,3]', () => run([5, 10, -5, -15, 3]));
""",
        ),
    ],
)
