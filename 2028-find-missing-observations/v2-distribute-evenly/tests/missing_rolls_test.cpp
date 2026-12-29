#include "../src/missing_rolls.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static MissingRolls solution;

static void check(const std::vector<int>& rolls, int mean, int n) {
    std::vector<int> found = solution.missingRolls(rolls, mean, n);
    expectEqual(n, std::ssize(found));
    int sum = 0;
    for (int r : rolls) sum += r;
    for (int r : found) {
        expectTrue(r >= 1 && r <= 6);
        sum += r;
    }
    expectEqual(mean * (n + static_cast<int>(rolls.size())), sum);
}

TEST(examples) {
    expectEqual({6, 6}, solution.missingRolls({3, 2, 4, 3}, 4, 2));
    check({1, 5, 6}, 3, 4);
    expectEqual({}, solution.missingRolls({1, 2, 3, 4}, 6, 4));
    expectEqual({}, solution.missingRolls({6, 6, 6}, 3, 1));
}
