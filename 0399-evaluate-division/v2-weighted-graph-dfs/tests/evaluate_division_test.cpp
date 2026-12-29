#include "../src/evaluate_division.hpp"

#include <vector>

#include "check.hpp"

TEST(example) {
    EvaluateDivision solution;
    std::vector<double> out = solution.calcEquation({{"a", "b"}, {"b", "c"}}, {2.0, 3.0},
                                                    {{"a", "c"}, {"b", "a"}, {"a", "e"}, {"a", "a"}, {"x", "x"}});
    expectNear({6.0, 0.5, -1.0, 1.0, -1.0}, out, 1e-9);
}

TEST(disconnectedComponents) {
    EvaluateDivision solution;
    std::vector<double> out = solution.calcEquation({{"a", "b"}, {"c", "d"}}, {1.5, 2.5}, {{"a", "d"}, {"d", "c"}});
    expectNear({-1.0, 0.4}, out, 1e-9);
}
