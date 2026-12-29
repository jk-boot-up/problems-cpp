"""636. Exclusive Time of Functions"""

PROBLEM = dict(
    num=636,
    slug='exclusive-time-of-functions',
    title='Exclusive Time of Functions',
    diff='Medium',
    topic='Stack',
    spec=r"""
A single-threaded CPU runs `n` functions. A log line `"id:start:t"` means function `id` starts at the beginning of time `t`; `"id:end:t"` means it ends at the end of time `t`. Calls may nest and recurse. Return the exclusive time of each function,
without the calls it makes.

**Example**
```
n = 2, ["0:start:0","1:start:2","1:end:5","0:end:6"] → [3,4]
n = 1, ["0:start:0","0:start:2","0:end:5","0:start:6","0:end:6","0:end:7"] → [8]
```

**Constraints**
* `1 <= n <= 100`, `2 <= logs.length <= 500`
""",
    test=r"""
static ExclusiveTime solution;

TEST(examples) {
    expectEqual({3, 4}, solution.exclusiveTime(2, {"0:start:0", "1:start:2", "1:end:5", "0:end:6"}));
    expectEqual({8},
                solution.exclusiveTime(1, {"0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7"}));
    expectEqual({7, 1},
                solution.exclusiveTime(2, {"0:start:0", "0:start:2", "0:end:5", "1:start:6", "1:end:6", "0:end:7"}));
}
""",
    versions=[
        dict(
            name='Subtract the time of the children',
            idea='Give every call its full duration, and take that duration away from its caller.',
            approach=r"""
**Full time minus inner calls.** Push `(id, start)`. At an end, the call lasted `t - start + 1`. Add this to its function and subtract it from the function now on top, which was only waiting.

* Time: **O(m)** — `m` log lines.
* Space: **O(m)** — the stack.
""",
            code=r"""
class ExclusiveTime {
public:
    std::vector<int> exclusiveTime(int n, const std::vector<std::string>& logs) {
        std::vector<int> time(n);
        std::stack<std::vector<int>> calls;
        for (const std::string& line : logs) {
            std::vector<std::string> p = split(line, ':');
            int id = std::stoi(p[0]), t = std::stoi(p[2]);
            if (p[1] == "start") calls.push({id, t});
            else {
                int duration = t - std::move(calls.top())[1] + 1;
                calls.pop();
                time[id] += duration;
                if (!calls.empty()) time[calls.top()[0]] -= duration;
            }
        }
        return time;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, L) {
  const T = new Array(n).fill(0), st = []; A.step('Remember the start time of each open call.', A.arr('logs', L));
  L.forEach((s, i) => { const [a, k, b] = s.split(':'), t = +b; let say; if (k === 'start') { st.push([a, t]); say = `Function ${a} starts at ${t}.`; } else { const d = t - st.pop()[1] + 1; T[a] += d; say = `Function ${a} lasted ${d}.`; if (st.length) { T[st.at(-1)[0]] -= d; say += ` Its caller, function ${st.at(-1)[0]}, was waiting: subtract ${d}.`; } } A.step(say, A.arr('logs', L, { hl: { [i]: 'cur' } }), A.stack('open calls', st.map(x => `${x[0]} from ${x[1]}`)), A.arr('time', T)); });
  A.step(`Exclusive times: [${T}].`, A.arr('Result', T));
}
A.scenario('One nested call', 'two functions', () => run(2, ['0:start:0', '1:start:2', '1:end:5', '0:end:6']));
""",
        ),
        dict(
            name='Stack with the time of the last event',
            idea='Between two log lines exactly one function runs: the one on top of the stack.',
            approach=r"""
**Charge each gap to the top.** Keep the time from which the running function has not been charged yet. At a start, charge the function on top up to `t`, then push the new one. At an end, charge the top up to and
including `t`, pop it, and continue from `t + 1`.

* Time: **O(m)** — `m` log lines.
* Space: **O(m)** — the stack.
""",
            code=r"""
class ExclusiveTime {
public:
    std::vector<int> exclusiveTime(int n, const std::vector<std::string>& logs) {
        std::vector<int> time(n);
        std::stack<int> stack;
        int from = 0;
        for (const std::string& line : logs) {
            std::vector<std::string> p = split(line, ':');
            int id = std::stoi(p[0]), t = std::stoi(p[2]);
            if (p[1] == "start") {
                if (!stack.empty()) time[stack.top()] += t - from;
                stack.push(id);
                from = t;
            } else {
                time[stack.top()] += t - from + 1;
                stack.pop();
                from = t + 1;
            }
        }
        return time;
    }
};
""",
            trace=r"""
function run(n, L) {
  const T = new Array(n).fill(0), st = []; let f = 0; A.step('The function on top of the stack is running.', A.arr('logs', L), A.arr('exclusive time', T));
  L.forEach((s, i) => { const [a, k, b] = s.split(':'), id = +a, t = +b; let say; if (k === 'start') { if (st.length) { T[st.at(-1)] += t - f; say = `Function ${st.at(-1)} ran for ${t - f} and is paused. Function ${id} starts.`; } else say = `Function ${id} starts.`; st.push(id); f = t; } else { const x = st.pop(); T[x] += t - f + 1; say = `Function ${x} ran from ${f} to ${t}, that is ${t - f + 1}, and ends.`; f = t + 1; } A.step(say, A.arr('logs', L, { hl: { [i]: 'cur' } }), A.stack('call stack', st), A.arr('exclusive time', T, { hl: { [id]: 'ok' } })); });
  A.step(`Exclusive times: [${T}].`, A.arr('Result', T));
}
A.scenario('One nested call', 'two functions', () => run(2, ['0:start:0', '1:start:2', '1:end:5', '0:end:6']));
A.scenario('Recursion', 'one function', () => run(1, ['0:start:0', '0:start:2', '0:end:5', '0:start:6', '0:end:6', '0:end:7']));
""",
        ),
    ],
)
