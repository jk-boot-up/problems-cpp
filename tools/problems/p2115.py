"""2115. Find All Possible Recipes from Given Supplies"""

PROBLEM = dict(
    num=2115,
    slug='find-all-possible-recipes-from-given-supplies',
    title='Find All Possible Recipes from Given Supplies',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
`recipes[i]` needs all of `ingredients[i]`, which may be supplies or other recipes. Supplies are unlimited. Return all recipes that can be made, in any order.

**Example**
```
recipes = ["bread","sandwich"], ingredients = [["yeast","flour"],["bread","meat"]],
supplies = ["yeast","flour","meat"] → ["bread","sandwich"]
```

**Constraints**
* up to `100` recipes, with up to `100` ingredients each; recipes may depend on each other in a circle
""",
    test=r"""
static RecipesFromSupplies solution;

static std::vector<std::string> solve(const std::vector<std::string>& r, const std::vector<std::vector<std::string>>& i,
                                      const std::vector<std::string>& s) {
    std::vector<std::string> out = solution.findAllRecipes(r, i, s);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({"bread"},
                solve(std::vector<std::string>{"bread"}, std::vector<std::vector<std::string>>{{"yeast", "flour"}},
                      {"yeast", "flour", "corn"}));
    expectEqual({"bread", "burger", "sandwich"},
                solve(std::vector<std::string>{"bread", "sandwich", "burger"},
                      std::vector<std::vector<std::string>>{
                          {"yeast", "flour"}, {"bread", "meat"}, {"sandwich", "meat", "bread"}},
                      {"yeast", "flour", "meat"}));
    expectEqual({},
                solve(std::vector<std::string>{"a", "b"}, std::vector<std::vector<std::string>>{{"b"}, {"a"}}, {"c"}));
    expectEqual({"a"}, solve(std::vector<std::string>{"a", "b"},
                             std::vector<std::vector<std::string>>{{"c"}, {"a", "d"}}, {"c"}));
}
""",
    versions=[
        dict(
            name='Repeat until nothing changes',
            idea='Go over all recipes again and again and make whatever is possible.',
            approach=r"""
**Rounds.** Keep a set of available items. In each round, make every recipe whose ingredients are all available. Stop when a round adds nothing.

* Time: **O(R · E)** — at most `R` rounds over all ingredient entries.
* Space: **O(R + S)** — the available items.
""",
            code=r"""
class RecipesFromSupplies {
public:
    std::vector<std::string> findAllRecipes(const std::vector<std::string>& recipes,
                                            const std::vector<std::vector<std::string>>& ingredients,
                                            const std::vector<std::string>& supplies) {
        MyHashSet<std::string> have;
        for (const std::string& s : supplies) have.insert(s);
        std::vector<std::string> made;
        for (bool changed = true; changed;) {
            changed = false;
            for (int i = 0; i < std::ssize(recipes); ++i) {
                if (have.contains(recipes[i])) continue;
                bool all = true;
                for (const std::string& s : ingredients[i]) all &= have.contains(s);
                if (!all) continue;
                have.insert(recipes[i]);
                made.push_back(recipes[i]);
                changed = true;
            }
        }
        return made;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(R, I, S) {
  const H = S.slice(), made = []; const L = R.map((r, i) => `${r}: ${I[i].join(', ')}`); A.step('Check all recipes in rounds.', A.arr('recipes', L, { noIdx: true }), A.arr('available', H, { noIdx: true })); for (let ch = true, k = 1; ch; k++) { ch = false; R.forEach((r, i) => { if (H.includes(r)) return; const x = I[i].filter(s => !H.includes(s)); if (!x.length) { H.push(r); made.push(r); ch = true; } A.step(`Round ${k}, ${r}: ${x.length ? `${x.join(', ')} missing` : 'everything is there, make it'}.`, A.arr('recipes', L, { noIdx: true, hl: { [i]: x.length ? 'bad' : 'ok' } }), A.arr('available', H, { noIdx: true })); }); if (!ch) A.step(`Round ${k} adds nothing: stop.`, A.arr('available', H, { noIdx: true })); } A.step(`${made.length} recipes can be made.`, A.arr('Result', made, { noIdx: true }));
}
A.scenario('Unlucky order', 'burger, sandwich, bread', () => run(['burger', 'sandwich', 'bread'], [['sandwich', 'meat'], ['bread', 'meat'], ['yeast', 'flour']], ['yeast', 'flour', 'meat']));
""",
        ),
        dict(
            name='Topological order',
            idea='Treat supplies as finished; every finished item brings the recipes that need it one step closer.',
            approach=r"""
**Count what is missing.** Each recipe stores how many ingredients are missing, and each ingredient lists its recipes. Put the supplies into a queue. Taking an item out lowers the count of all recipes that use it; at 0 the recipe is made and joins the queue. Recipes in a circle never reach 0.

* Time: **O(R + E + S)** — recipes, all ingredient entries, and supplies.
* Space: **O(R + E + S)** — lists, counts and queue.
""",
            code=r"""
class RecipesFromSupplies {
public:
    std::vector<std::string> findAllRecipes(const std::vector<std::string>& recipes,
                                            const std::vector<std::vector<std::string>>& ingredients,
                                            const std::vector<std::string>& supplies) {
        MyHashMap<std::string, std::vector<int>> usedBy;
        std::vector<int> missing(recipes.size());
        for (int i = 0; i < std::ssize(recipes); ++i) {
            missing[i] = std::ssize(ingredients[i]);
            for (const std::string& s : ingredients[i]) usedBy[s].push_back(i);
        }
        std::deque<std::string> ready(supplies.begin(), supplies.end());
        std::vector<std::string> made;
        while (!ready.empty()) {
            for (int i : usedBy.getOrDefault(takeFront(ready), {})) {
                if (--missing[i] > 0) continue;
                made.push_back(recipes[i]);
                ready.push_back(recipes[i]);
            }
        }
        return made;
    }
};
""",
            trace=r"""
function run(R, I, S) {
  const m = I.map(x => x.length), Q = S.slice(), made = []; const V = (h, q) => [A.arr('recipes', R.map((r, i) => `${r}: ${I[i].join(', ')}`), { noIdx: true, hl: h }), A.arr('missing', m, { hl: h }), A.arr('ready', Q, { noIdx: true })]; A.step('All supplies are ready. Count the missing ingredients.', V({})); while (Q.length) { const x = Q.shift(), h = {}, n = []; I.forEach((l, i) => { if (!l.includes(x)) return; m[i]--; h[i] = 'cur'; if (!m[i]) { h[i] = 'ok'; Q.push(R[i]); made.push(R[i]); n.push(R[i]); } }); A.step(`Take ${x}: ${Object.keys(h).length ? `used by ${Object.keys(h).map(i => R[i]).join(', ')}` : 'no recipe needs it'}${n.length ? `. Now ${n.join(', ')} can be made` : ''}.`, V(h)); } A.step(`${made.length} recipes can be made.`, A.arr('Result', made, { noIdx: true }));
}
A.scenario('Recipes build on each other', 'bread, sandwich, burger', () => run(['bread', 'sandwich', 'burger'], [['yeast', 'flour'], ['bread', 'meat'], ['sandwich', 'meat']], ['yeast', 'flour', 'meat']));
A.scenario('A circle', 'two recipes need each other', () => run(['soup', 'stock', 'tea'], [['stock'], ['soup'], ['water', 'leaves']], ['water', 'leaves']));
""",
        ),
    ],
)
