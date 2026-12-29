"""1604. Alert Using Same Key-Card Three or More Times in a One Hour Period"""

PROBLEM = dict(
    num=1604,
    slug='alert-using-same-key-card-three-or-more-times-in-a-one-hour-period',
    title='Alert Using Same Key-Card Three or More Times in a One Hour Period',
    diff='Medium',
    topic='Sorting',
    spec=r"""
`keyName[i]` used the key-card at `keyTime[i]` (`"HH:MM"`, all on one day). Return the names, in alphabetical order, of everybody who used it at least three times within one hour (60 minutes included).

**Example**
```
daniel 10:00, 10:40, 11:00; luis 09:00, 11:00, 13:00, 15:00 → ["daniel"]
alice 12:01, 12:00, 18:00; bob 21:00, 21:20, 21:30, 23:00   → ["bob"]
```

**Constraints**
* up to `10^5` uses
""",
    test=r"""
static KeyCardAlert solution;

TEST(examples) {
    expectEqual({"daniel"}, solution.alertNames({"daniel", "daniel", "daniel", "luis", "luis", "luis", "luis"},
                                                {"10:00", "10:40", "11:00", "09:00", "11:00", "13:00", "15:00"}));
    expectEqual({"bob"}, solution.alertNames({"alice", "alice", "alice", "bob", "bob", "bob", "bob"},
                                             {"12:01", "12:00", "18:00", "21:00", "21:20", "21:30", "23:00"}));
    expectEqual({}, solution.alertNames({"john", "john", "john"}, {"23:58", "23:59", "00:01"}));
    expectEqual({"a", "b"}, solution.alertNames({"b", "b", "b", "a", "a", "a"},
                                                {"01:00", "01:10", "01:20", "05:00", "05:01", "06:00"}));
}
""",
    versions=[
        dict(
            name='Sort all records together',
            idea='Text like "name time" sorts by name first and then by time.',
            approach=r"""
**One big list.** `"HH:MM"` sorts correctly as text. After sorting, compare each record with the one two places before: same name and at most 60 minutes. A name is added only once.

* Time: **O(n log n)** — sorting the records.
* Space: **O(n)** — the records.
""",
            code=r"""
class KeyCardAlert {
public:
    std::vector<std::string> alertNames(const std::vector<std::string>& keyName,
                                        const std::vector<std::string>& keyTime) {
        std::vector<std::vector<std::string>> uses(keyName.size());
        for (int i = 0; i < std::ssize(uses); ++i) uses[i] = {keyName[i], keyTime[i]};
        std::stable_sort(uses.begin(), uses.end(),
                         [](const std::vector<std::string>& a, const std::vector<std::string>& b) {
                             if (a[0] != b[0]) return a[0] < b[0];
                             return a[1] < b[1];
                         });
        std::vector<std::string> out;
        for (int i = 2; i < std::ssize(uses); ++i) {
            std::string name = uses[i][0];
            if (name != uses[i - 2][0] || (!out.empty() && out.back() == name)) continue;
            if (minute(uses[i][1]) - minute(uses[i - 2][1]) <= 60) out.push_back(name);
        }
        return out;
    }

private:
    int minute(const std::string& t) { return 60 * std::stoi(t.substr(0, 2)) + std::stoi(t.substr(3)); }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(N, T) {
  const u = N.map((n, i) => [n, T[i]]).sort((a, b) => (a.join(' ') < b.join(' ') ? -1 : 1)), L = u.map(x => x.join(' ')), M = t => +t.slice(0, 2) * 60 + +t.slice(3), o = []; A.step('Sort all records by name and time.', A.arr('uses', L, { noIdx: true })); for (let i = 2; i < u.length; i++) { const s = u[i][0] === u[i - 2][0], d = M(u[i][1]) - M(u[i - 2][1]), f = s && d <= 60; if (f && o.at(-1) !== u[i][0]) o.push(u[i][0]); A.step(s ? `${u[i][0]}: ${d} minutes for three uses${f ? ', alert' : ''}.` : 'Different names: skip.', A.arr('uses', L, { noIdx: true, hl: { [i - 2]: f ? 'bad' : 'cur', [i - 1]: f ? 'bad' : 'cur', [i]: f ? 'bad' : 'cur' } }), A.arr('alerts', o, { noIdx: true })); } A.step(`Alerts: ${o.join(', ') || 'none'}.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('One alert', '7 uses', () => run(['alice', 'alice', 'alice', 'bob', 'bob', 'bob', 'bob'], ['12:01', '12:00', '18:00', '21:00', '21:20', '21:30', '23:00']));
""",
        ),
        dict(
            name='Sort the times of each person',
            idea='Three uses within an hour are three neighbours in the sorted times.',
            approach=r"""
**Group and sort.** Collect the minutes since midnight per name and sort them. If any three uses lie within an hour, then so do three consecutive ones: check `times[i] - times[i - 2] <= 60`. A `std::map` delivers the names in order.

* Time: **O(n log n)** — sorting names and times.
* Space: **O(n)** — the groups.
""",
            code=r"""
class KeyCardAlert {
public:
    std::vector<std::string> alertNames(const std::vector<std::string>& keyName,
                                        const std::vector<std::string>& keyTime) {
        std::map<std::string, std::vector<int>> uses;  // name -> minutes; sorted by name
        for (int i = 0; i < std::ssize(keyName); ++i) {
            const std::string& t = keyTime[i];
            uses[keyName[i]].push_back(60 * std::stoi(t.substr(0, 2)) + std::stoi(t.substr(3)));
        }
        std::vector<std::string> out;
        for (auto& [name, times] : uses) {
            std::sort(times.begin(), times.end());
            for (int i = 2; i < std::ssize(times); ++i) {
                if (times[i] - times[i - 2] > 60) continue;
                out.push_back(name);
                break;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(N, T) {
  const g = {}; A.step('Group the uses by name.', A.arr('uses', N.map((n, i) => `${n} ${T[i]}`), { noIdx: true })); N.forEach((n, i) => (g[n] ||= []).push(T[i])); const o = [], M = t => +t.slice(0, 2) * 60 + +t.slice(3); for (const n of Object.keys(g).sort()) { const t = g[n].sort(); A.step(`${n}: sort the times.`, A.arr(n, t)); let f = false; for (let i = 2; i < t.length && !f; i++) { const d = M(t[i]) - M(t[i - 2]); f = d <= 60; A.step(`${t[i - 2]} to ${t[i]}: ${d} minutes${f ? '. Alert!' : ', too long'}.`, A.arr(n, t, { range: [i - 2, i], hl: { [i - 2]: f ? 'bad' : 'cur', [i - 1]: f ? 'bad' : 'cur', [i]: f ? 'bad' : 'cur' } })); } if (f) o.push(n); } A.step(`Alerts: ${o.join(', ') || 'none'}.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('One alert', '7 uses', () => run(['alice', 'alice', 'alice', 'bob', 'bob', 'bob', 'bob'], ['12:01', '12:00', '18:00', '21:00', '21:20', '21:30', '23:00']));
A.scenario('Exactly one hour', '7 uses', () => run(['daniel', 'daniel', 'daniel', 'luis', 'luis', 'luis', 'luis'], ['10:00', '10:40', '11:00', '09:00', '11:00', '13:00', '15:00']));
""",
        ),
    ],
)
