"""2502. Design Memory Allocator"""

PROBLEM = dict(
    num=2502,
    slug='design-memory-allocator',
    title='Design Memory Allocator',
    diff='Medium',
    topic='Design',
    spec=r"""
A memory array has `n` free units. `allocate(size, mID)` takes the leftmost run of `size` free units for `mID` and returns its start, or `-1`.
`freeMemory(mID)` frees all units owned by `mID` and returns how many there were.

**Example**
```
n = 10: allocate(1,1) → 0, allocate(1,2) → 1, allocate(1,3) → 2
freeMemory(2) → 1, allocate(3,4) → 3, allocate(1,1) → 1
allocate(1,1) → 6, freeMemory(1) → 3, allocate(10,2) → -1, freeMemory(7) → 0
```

**Constraints**
* `1 <= n, size, mID <= 1000`, up to `1000` calls
""",
    test=r"""
TEST(examples) {
    MemoryAllocator m(10);
    expectEqual(0, m.allocate(1, 1));
    expectEqual(1, m.allocate(1, 2));
    expectEqual(2, m.allocate(1, 3));
    expectEqual(1, m.freeMemory(2));
    expectEqual(3, m.allocate(3, 4));
    expectEqual(1, m.allocate(1, 1));
    expectEqual(6, m.allocate(1, 1));
    expectEqual(3, m.freeMemory(1));
    expectEqual(-1, m.allocate(10, 2));
    expectEqual(0, m.freeMemory(7));
    expectEqual(1, m.freeMemory(3));
    expectEqual(3, m.freeMemory(4));
    expectEqual(0, m.allocate(10, 9));
}
""",
    versions=[
        dict(
            name='Array of owners',
            idea='Store the owner of each unit; scan for a long enough run of zeros to allocate, and clear matching units to free.',
            approach=r"""
**Simulate the memory.** `owner[i]` is the mID holding unit `i`, or 0. Allocation counts consecutive zeros and stops at the first run of length `size`.
Freeing scans the whole array.

* Time: **O(n)** — per call.
* Space: **O(n)** — the array.
""",
            code=r"""
class MemoryAllocator {
    std::vector<int> owner;

public:
    explicit MemoryAllocator(int n) { owner = std::vector<int>(n); }

    int allocate(int size, int mID) {
        for (int i = 0, run = 0; i < std::ssize(owner); ++i) {
            run = owner[i] == 0 ? run + 1 : 0;
            if (run == size) {
                std::fill(owner.begin() + (i - size + 1), owner.begin() + i + 1, mID);
                return i - size + 1;
            }
        }
        return -1;
    }

    int freeMemory(int mID) {
        int freed = 0;
        for (int i = 0; i < std::ssize(owner); ++i) {
            if (owner[i] == mID) {
                owner[i] = 0;
                ++freed;
            }
        }
        return freed;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, ops) {
  const o = new Array(n).fill(0); A.step('Each unit stores its owner; 0 means free.', A.arr('owner', o));
  for (const [op, a, b] of ops) { const hl = {}; if (op === 'alloc') { let r = 0, at = -1; for (let i = 0; i < n; i++) { r = o[i] ? 0 : r + 1; if (r === a) { at = i - a + 1; break; } } if (at >= 0) for (let k = at; k < at + a; k++) { o[k] = b; hl[k] = 'ok'; } A.step(`allocate(${a}, ${b}): ${at < 0 ? 'no run of zeros is long enough, return −1' : `the first run of ${a} zero${a > 1 ? 's' : ''} starts at ${at}`}.`, A.arr('owner', o, { hl })); } else { let c = 0; o.forEach((x, i) => { if (x === a) { o[i] = 0; hl[i] = 'cur'; c++; } }); A.step(`freeMemory(${a}) clears ${c} units.`, A.arr('owner', o, { hl })); } }
  A.step('Every call scans the array once.', A.arr('owner', o));
}
A.scenario('LeetCode example', 'n = 10', () => run(10, [['alloc', 1, 1], ['alloc', 1, 2], ['alloc', 1, 3], ['free', 2], ['alloc', 3, 4], ['alloc', 1, 1], ['alloc', 1, 1], ['free', 1], ['alloc', 10, 2]]));
""",
        ),
        dict(
            name='Sorted map of free blocks',
            idea='Keep free blocks ordered by start; allocate from the first that fits and merge neighbours when memory is freed.',
            approach=r"""
**Blocks, not units.** A `std::map` holds each free block as `start → length`. Allocation walks the blocks from the left and carves the request off the
first one long enough. A map from `mID` to its blocks makes freeing direct; each freed block is merged with a free block that touches it on
either side.

* Time: **O(b + log b)** — per allocation over `b` free blocks; freeing costs O(log b) per block.
* Space: **O(b)** — the free and used blocks.
""",
            code=r"""
class MemoryAllocator {
    std::map<int, int> free;                                 // start -> length
    MyHashMap<int, std::vector<std::pair<int, int>>> owned;  // mID -> its blocks: start, length

public:
    explicit MemoryAllocator(int n) { free[0] = n; }

    int allocate(int size, int mID) {
        for (auto block = free.begin(); block != free.end(); ++block) {
            auto [start, length] = *block;
            if (length < size) continue;
            free.erase(block);
            if (length > size) free[start + size] = length - size;
            owned[mID].emplace_back(start, size);
            return start;
        }
        return -1;
    }

    int freeMemory(int mID) {
        std::vector<std::pair<int, int>> blocks = owned.getOrDefault(mID, {});
        owned.erase(mID);
        int freed = 0;
        for (auto [start, length] : blocks) {
            freed += length;
            auto right = free.lower_bound(start);
            if (right != free.end() && right->first == start + length) {  // join the free block behind
                length += right->second;
                right = free.erase(right);
            }
            if (right != free.begin()) {
                auto left = std::prev(right);
                if (left->first + left->second == start) {  // join the free block in front
                    left->second += length;
                    continue;
                }
            }
            free[start] = length;
        }
        return freed;
    }
};
""",
            trace=r"""
function run(n, ops) {
  let free = [[0, n]]; const mem = new Array(n).fill('·'), own = {}; const V = (hl = {}) => [A.arr('memory (owner)', mem, { hl }), A.arr('free blocks start+length', free.map(([s, l]) => `${s}+${l}`), { noIdx: true })];
  A.step(`${n} free units form one free block.`, V());
  for (const [op, a, b] of ops) {
    if (op === 'alloc') { const i = free.findIndex(f => f[1] >= a); if (i < 0) { A.step(`allocate(${a}, ${b}): no free block has ${a} units. Return −1.`, V()); continue; } const [s, l] = free[i], hl = {}; free.splice(i, 1, ...(l > a ? [[s + a, l - a]] : [])); (own[b] ||= []).push([s, a]); for (let k = s; k < s + a; k++) { mem[k] = b; hl[k] = 'ok'; } A.step(`allocate(${a}, ${b}): the first block that fits starts at ${s}.`, V(hl)); }
    else { const bl = own[a] || [], hl = {}; delete own[a]; bl.forEach(([s, l]) => { for (let k = s; k < s + l; k++) { mem[k] = '·'; hl[k] = 'cur'; } free.push([s, l]); }); free.sort((x, y) => x[0] - y[0]); free = free.reduce((r, f) => { const p = r.at(-1); if (p && p[0] + p[1] === f[0]) p[1] += f[1]; else r.push(f.slice()); return r; }, []); A.step(`freeMemory(${a}) releases ${Object.keys(hl).length} units; touching free blocks merge.`, V(hl)); }
  }
  A.step('Only blocks are visited, never single units.', V());
}
A.scenario('LeetCode example', 'n = 10', () => run(10, [['alloc', 1, 1], ['alloc', 1, 2], ['alloc', 1, 3], ['free', 2], ['alloc', 3, 4], ['alloc', 1, 1], ['alloc', 1, 1], ['free', 1], ['alloc', 10, 2], ['free', 7]]));
""",
        ),
    ],
)
