#include "../src/num_array.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

TEST(example) {
    NumArray a({1, 3, 5});
    expectEqual(9, a.sumRange(0, 2));
    a.update(1, 2);
    expectEqual(8, a.sumRange(0, 2));
    expectEqual(2, a.sumRange(1, 1));
}

TEST(matchesBruteForce) {
    Random rnd(7);
    std::vector<int> ref(50);
    for (int i = 0; i < std::ssize(ref); ++i) ref[i] = rnd.nextInt(201) - 100;
    NumArray a(ref);
    for (int step = 0; step < 2000; ++step) {
        if (rnd.nextBoolean()) {
            int i = rnd.nextInt(static_cast<int>(ref.size())), v = rnd.nextInt(201) - 100;
            ref[i] = v;
            a.update(i, v);
        } else {
            int l = rnd.nextInt(static_cast<int>(ref.size())), r = l + rnd.nextInt(static_cast<int>(ref.size()) - l),
                s = 0;
            for (int i = l; i <= r; ++i) s += ref[i];
            expectEqual(s, a.sumRange(l, r));
        }
    }
}
