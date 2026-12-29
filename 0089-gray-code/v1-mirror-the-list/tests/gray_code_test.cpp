#include "../src/gray_code.hpp"

#include <bit>
#include <iterator>
#include <vector>

#include "check.hpp"

static GrayCode solution;

TEST(examples) {
    expectEqual({0, 1, 3, 2}, solution.grayCode(2));
    expectEqual({0, 1}, solution.grayCode(1));
}

TEST(oneBitApart) {
    std::vector<int> g = solution.grayCode(10);
    expectEqual(1024, std::ssize(asSet(g)));
    for (int i = 0; i < std::ssize(g); ++i)
        expectEqual(1, std::popcount(static_cast<unsigned>(g[i] ^ g[(i + 1) % std::ssize(g)])));
}
