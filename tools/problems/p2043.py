"""2043. Simple Bank System"""

PROBLEM = dict(
    num=2043,
    slug='simple-bank-system',
    title='Simple Bank System',
    diff='Medium',
    topic='Design',
    spec=r"""
A bank has accounts `1..n` with starting balances. `transfer(a, b, money)`, `deposit(a, money)` and `withdraw(a, money)` return whether the transaction is
valid (the accounts exist and the paying account has enough) and apply it only if it is.

**Example**
```
balance = [10,100,20,50,30]
withdraw(3,10) → true, transfer(5,1,20) → true, deposit(5,20) → true
transfer(3,4,15) → false (only 10 left), withdraw(10,50) → false (no such account)
```

**Constraints**
* `1 <= n <= 10^5`, `0 <= balance[i], money <= 10^12`
""",
    test=r"""
TEST(examples) {
    SimpleBankSystem bank({10, 100, 20, 50, 30});
    expectTrue(bank.withdraw(3, 10));
    expectTrue(bank.transfer(5, 1, 20));
    expectTrue(bank.deposit(5, 20));
    expectFalse(bank.transfer(3, 4, 15));
    expectFalse(bank.withdraw(10, 50));
    expectFalse(bank.transfer(2, 9, 100));
    expectTrue(bank.withdraw(2, 100));
}
""",
    versions=[
        dict(
            name='Accounts in a hash map',
            idea='Look up each account by its number.',
            approach=r"""
**Independent of the numbering.** The map connects each account number to its balance, and `containsKey` replaces the range check. This also works if the numbers have gaps, but it needs more memory and time than an array.

* Time: **O(1)** — per transaction, on average.
* Space: **O(n)** — one entry per account.
""",
            code=r"""
class SimpleBankSystem {
    MyHashMap<int, long long> accounts;

public:
    explicit SimpleBankSystem(const std::vector<long long>& balance) {
        for (int i = 0; i < std::ssize(balance); ++i) accounts[i + 1] = balance[i];
    }

    bool transfer(int account1, int account2, long long money) {
        return accounts.contains(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    bool deposit(int account, long long money) {
        if (!accounts.contains(account)) return false;
        accounts[account] = accounts.at(account) + money;
        return true;
    }

    bool withdraw(int account, long long money) {
        if (!accounts.contains(account) || accounts.at(account) < money) return false;
        accounts[account] = accounts.at(account) - money;
        return true;
    }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(bal, ops) {
  const M = new Map(bal.map((x, i) => [i + 1, x])); A.step('Store each account with its balance.', A.hashTable('accounts', M)); for (const [op, a, c, m0] of ops) { const t = op === 'transfer', m = t ? m0 : c, why = t && !M.has(c) ? `there is no account ${c}` : !M.has(a) ? `there is no account ${a}` : op !== 'deposit' && M.get(a) < m ? `account ${a} only has ${M.get(a)}` : ''; if (!why) { M.set(a, M.get(a) + (op === 'deposit' ? m : -m)); if (t) M.set(c, M.get(c) + m); } A.step(`${op}(${t ? `${a}, ${c}, ${m}` : `${a}, ${m}`}): ${why ? `${why}. Nothing changes.` : 'valid, applied.'}`, A.hashTable('accounts', M, { hl: a }), A.text('Returned', !why, why ? 'bad' : 'ok')); }
}
A.scenario('Valid and invalid orders', '[10,100,20,50,30]', () => run([10, 100, 20, 50, 30], [['withdraw', 3, 10], ['transfer', 5, 1, 20], ['deposit', 5, 20], ['transfer', 3, 4, 15], ['withdraw', 10, 50]]));
A.scenario('Transfer to nowhere', '[50,50]', () => run([50, 50], [['transfer', 1, 7, 20], ['transfer', 1, 2, 50], ['withdraw', 1, 1], ['deposit', 1, 5]]));
""",
        ),
        dict(
            name='Validate, then apply',
            idea='Check that the accounts exist and hold enough money before changing any balance.',
            approach=r"""
**All or nothing.** Account numbers start at 1, so account `a` lives at `balance[a - 1]`. Reject any account outside `1..n`. A transfer is a withdrawal
followed by a deposit, but the target must be validated first, so that no money disappears. Amounts reach 10^12, so use `long long`.

* Time: **O(1)** — per transaction.
* Space: **O(n)** — the balances.
""",
            code=r"""
class SimpleBankSystem {
    std::vector<long long> balance;

public:
    explicit SimpleBankSystem(const std::vector<long long>& balance) { this->balance = balance; }

    bool transfer(int account1, int account2, long long money) {
        return exists(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    bool deposit(int account, long long money) {
        if (!exists(account)) return false;
        balance[account - 1] += money;
        return true;
    }

    bool withdraw(int account, long long money) {
        if (!exists(account) || balance[account - 1] < money) return false;
        balance[account - 1] -= money;
        return true;
    }

private:
    bool exists(int account) { return account >= 1 && account <= std::ssize(balance); }
};
""",
            trace=r"""
function run(bal, ops) {
  const b = bal.slice(), ex = a => a >= 1 && a <= b.length, V = hl => A.arr('balance (account = index + 1)', b, { hl });
  A.step(`Accounts 1 to ${b.length}. Check first, change afterwards.`, V({}));
  for (const [op, a, c, m0] of ops) {
    const m = op === 'transfer' ? m0 : c; let why = !ex(a) ? `account ${a} does not exist` : op === 'transfer' && !ex(c) ? `account ${c} does not exist` : op !== 'deposit' && b[a - 1] < m ? `account ${a} only has ${b[a - 1]}` : '';
    if (!why) { b[a - 1] += op === 'deposit' ? m : -m; if (op === 'transfer') b[c - 1] += m; }
    A.step(`${op}(${op === 'transfer' ? `${a}, ${c}, ${m}` : `${a}, ${m}`}): ${why ? why + '. Rejected, nothing changes.' : 'valid, applied.'}`, V({ ...(ex(a) ? { [a - 1]: why ? 'bad' : 'cur' } : {}), ...(op === 'transfer' && ex(c) ? { [c - 1]: why ? 'sel' : 'ok' } : {}) }), A.text('Returned', !why, why ? 'bad' : 'ok'));
  }
}
A.scenario('LeetCode example', '[10,100,20,50,30]', () => run([10, 100, 20, 50, 30], [['withdraw', 3, 10], ['transfer', 5, 1, 20], ['deposit', 5, 20], ['transfer', 3, 4, 15], ['withdraw', 10, 50]]));
A.scenario('Transfer to nowhere', 'the money must not vanish', () => run([50, 50], [['transfer', 1, 7, 20], ['transfer', 1, 2, 50], ['withdraw', 1, 1]]));
""",
        ),
    ],
)
