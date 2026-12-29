#include "../src/count_smaller.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static CountSmaller solution;

TEST(examples) {
    expectEqual({2, 1, 1, 0}, solution.countSmaller({5, 2, 6, 1}));
    expectEqual({0}, solution.countSmaller({-1}));
    expectEqual({0, 0}, solution.countSmaller({-1, -1}));
    expectEqual({2, 0, 0}, solution.countSmaller({2, 0, 1}));
}

TEST(matchesBruteForce) {
    Random rnd(3);
    std::vector<int> a(300);
    for (int i = 0; i < std::ssize(a); ++i) a[i] = rnd.nextInt(41) - 20;
    std::vector<int> got = solution.countSmaller(a);
    for (int i = 0; i < std::ssize(a); ++i) {
        int c = 0;
        for (int j = i + 1; j < std::ssize(a); ++j)
            if (a[j] < a[i]) ++c;
        expectEqual(c, got[i]);
    }
}
