#include "../src/avoid_flood.hpp"

#include <iterator>
#include <set>
#include <vector>

#include "check.hpp"

static AvoidFlood solution;

static void valid(const std::vector<int>& rains) {
    std::vector<int> out = solution.avoidFlood(rains);
    expectEqual(static_cast<int>(rains.size()), std::ssize(out));
    std::set<int> full;
    for (int i = 0; i < std::ssize(rains); ++i) {
        if (rains[i] > 0) {
            expectEqual(-1, out[i]);
            expectTrue(full.insert(rains[i]).second);
        } else {
            expectTrue(out[i] > 0);
            full.erase(out[i]);
        }
    }
}

TEST(examples) {
    valid({1, 2, 3, 4});
    valid({1, 2, 0, 0, 2, 1});
    valid({69, 0, 0, 0, 69});
    valid({1, 0, 2, 0, 2, 1});
    expectEqual({}, solution.avoidFlood({1, 2, 0, 1, 2}));
    expectEqual({}, solution.avoidFlood({0, 1, 1}));
}
