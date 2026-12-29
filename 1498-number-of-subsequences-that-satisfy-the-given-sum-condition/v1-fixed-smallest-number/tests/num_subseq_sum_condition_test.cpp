#include "../src/num_subseq_sum_condition.hpp"

#include <vector>

#include "check.hpp"

static NumSubseqSumCondition solution;

TEST(examples) {
    expectEqual(4, solution.numSubseq(lvalue(std::vector<int>{3, 5, 6, 7}), 9));
    expectEqual(6, solution.numSubseq(lvalue(std::vector<int>{3, 3, 6, 8}), 10));
    expectEqual(61, solution.numSubseq(lvalue(std::vector<int>{2, 3, 3, 4, 6, 7}), 12));
    expectEqual(0, solution.numSubseq(lvalue(std::vector<int>{5}), 9));
}

TEST(largeIsReducedModulo) {
    std::vector<int> ones(100, 1);
    long long expected = 1;
    for (int i = 0; i < 100; ++i) expected = expected * 2 % 1'000'000'007;
    expectEqual((expected - 1 + 1'000'000'007) % 1'000'000'007, solution.numSubseq(ones, 2));
}
