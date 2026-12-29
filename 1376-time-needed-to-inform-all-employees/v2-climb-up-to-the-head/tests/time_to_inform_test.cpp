#include "../src/time_to_inform.hpp"

#include <vector>

#include "check.hpp"

static TimeToInform solution;

TEST(examples) {
    expectEqual(0, solution.numOfMinutes(1, 0, lvalue(std::vector<int>{-1}), lvalue(std::vector<int>{0})));
    expectEqual(1, solution.numOfMinutes(6, 2, lvalue(std::vector<int>{2, 2, -1, 2, 2, 2}),
                                         lvalue(std::vector<int>{0, 0, 1, 0, 0, 0})));
    expectEqual(21, solution.numOfMinutes(7, 6, lvalue(std::vector<int>{1, 2, 3, 4, 5, 6, -1}),
                                          lvalue(std::vector<int>{0, 6, 5, 4, 3, 2, 1})));
    expectEqual(
        3, solution.numOfMinutes(4, 0, lvalue(std::vector<int>{-1, 0, 0, 1}), lvalue(std::vector<int>{1, 2, 5, 0})));
}

TEST(longChain) {
    int n = 100'000;
    std::vector<int> manager(n);
    std::vector<int> inform(n);
    for (int i = 0; i < n; ++i) {
        manager[i] = i - 1;
        inform[i] = 1;
    }
    expectEqual(n - 1, solution.numOfMinutes(n, 0, manager, inform));
}
