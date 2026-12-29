#include "../src/sum_zero.hpp"

#include <iterator>
#include <numeric>
#include <vector>

#include "check.hpp"

static SumZero solution;

TEST(valid) {
    for (int n : {1, 2, 3, 5, 10, 1000}) {
        std::vector<int> a = solution.sumZero(n);
        expectEqual(n, std::ssize(a));
        expectEqual(0, std::accumulate(a.begin(), a.end(), 0));
        expectEqual(n, std::ssize(asSet(a)));
    }
}
