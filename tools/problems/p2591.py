"""2591. Distribute Money to Maximum Children"""

PROBLEM = dict(
    num=2591,
    slug='distribute-money-to-maximum-children',
    title='Distribute Money to Maximum Children',
    diff='Easy',
    topic='Math',
    spec=r"""
Distribute all the money so that every child gets at least 1 dollar and nobody gets exactly 4. Return the largest possible number of children with exactly 8 dollars, or -1 if it is impossible.

**Example**
```
money = 20, children = 3 → 1   (8, 9, 3)
money = 16, children = 2 → 2
```

**Constraints**
* `1 <= money <= 200`, `2 <= children <= 30`
""",
    test=r"""
static DistributeMoney solution;

TEST(examples) {
    expectEqual(1, solution.distMoney(20, 3));
    expectEqual(2, solution.distMoney(16, 2));
    expectEqual(-1, solution.distMoney(2, 3));
    expectEqual(1, solution.distMoney(17, 2));
    expectEqual(0, solution.distMoney(12, 2));
    expectEqual(0, solution.distMoney(3, 3));
}
""",
    versions=[
        dict(
            name='Try every number of eights',
            idea='Go down from all children and take the first number that leaves a valid rest.',
            approach=r"""
**Check the rest.** With `e` children at 8, the others need at least 1 dollar each. The rest is impossible if nobody is left to take it, or if a single child would get 4.

* Time: **O(c)** — one check per possible number.
* Space: **O(1)**
""",
            code=r"""
class DistributeMoney {
public:
    int distMoney(int money, int children) {
        for (int eights = children; eights >= 0; --eights) {
            int rest = money - 8 * eights, others = children - eights;
            if (rest < others || (others == 0 && rest > 0) || (others == 1 && rest == 4)) continue;
            return eights;
        }
        return -1;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(m, c) {
  A.step(`Try ${c}, ${c - 1}, … children with 8 dollars.`, A.vars({ money: m, children: c })); for (let e = c; e >= 0; e--) { const r = m - 8 * e, o = c - e, t = r < 0 ? 'too expensive' : r < o ? 'the others would get nothing' : !o && r ? `${r} dollars are left over` : o === 1 && r === 4 ? 'the last child would get 4' : ''; A.step(`${e} times 8: ${t || `${r} dollars for ${o} other${o === 1 ? '' : 's'} is possible`}.`, A.arr('children', [...Array(c)].map((_, i) => (i < e ? 8 : '?')), { hl: Object.fromEntries([...Array(e).keys()].map(i => [i, t ? 'bad' : 'ok'])) }), A.vars({ rest: r, others: o })); if (!t) { A.step(`${e} child${e === 1 ? '' : 'ren'}.`, A.text('Result', e, 'ok')); return; } } A.step('Impossible.', A.text('Result', -1, 'bad'));
}
A.scenario('Avoid the four', '20 dollars, 3 children', () => run(20, 3));
A.scenario('Not enough money', '2 dollars, 3 children', () => run(2, 3));
""",
        ),
        dict(
            name='Give one dollar, then sevens',
            idea='After one dollar for everybody, a child needs seven more to have exactly eight.',
            approach=r"""
**Two special cases.** Give everybody 1 dollar; then `rest / 7` children can be raised to 8. If all children have 8 but money is left, one of them must take it. If a single child is left with 1 + 3 = 4 dollars, another child must help out. In both cases the answer is one less.

* Time: **O(1)** — a few calculations.
* Space: **O(1)**
""",
            code=r"""
class DistributeMoney {
public:
    int distMoney(int money, int children) {
        int rest = money - children;
        if (rest < 0) return -1;
        int eights = std::min(rest / 7, children);
        rest -= 7 * eights;
        bool tooMuch = eights == children && rest > 0, four = eights == children - 1 && rest == 3;
        return tooMuch || four ? eights - 1 : eights;
    }
};
""",
            trace=r"""
function run(m, c) {
  const a = new Array(c).fill(1); let r = m - c; if (r < 0) { A.step(`${m} dollars for ${c} children.`, A.vars({ money: m, children: c })); A.step('Not everybody can get one dollar.', A.vars({ missing: -r })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } A.step('Give one dollar to every child.', A.arr('children', a), A.vars({ rest: r })); let e = 0; const hl = {}; while (r >= 7 && e < c) { a[e] = 8; r -= 7; hl[e++] = 'ok'; A.step(`Seven more for child ${e - 1}: exactly 8.`, A.arr('children', a, { hl }), A.vars({ rest: r })); } if (e === c && r > 0) { a[c - 1] += r; e--; hl[c - 1] = 'bad'; A.step(`${r} dollars are left and must go to somebody: one 8 is lost.`, A.arr('children', a, { hl })); } else if (e === c - 1 && r === 3) { a[c - 1] = 3; a[e - 1 < 0 ? 0 : e - 1] += e ? 1 : 0; e--; hl[e] = 'bad'; hl[c - 1] = 'alt'; A.step('The last child would get 4. Move one dollar to a child with 8.', A.arr('children', a, { hl })); } else if (r) { a[c - 1] += r; if (a[c - 1] === 8) a[c - 1]--, a[c - 2]++; A.step(`Give the remaining ${r} to a child without 8.`, A.arr('children', a, { hl: { ...hl, [c - 1]: 'alt' } })); } else A.step('Nothing is left.', A.arr('children', a, { hl })); A.step(`${e} child${e === 1 ? '' : 'ren'} with exactly 8.`, A.text('Result', e, 'ok'));
}
A.scenario('Avoid the four', '20 dollars, 3 children', () => run(20, 3));
A.scenario('Too much money', '30 dollars, 3 children', () => run(30, 3));
""",
        ),
    ],
)
