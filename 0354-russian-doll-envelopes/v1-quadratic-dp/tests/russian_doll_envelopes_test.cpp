#include "../src/russian_doll_envelopes.hpp"

#include "check.hpp"

static RussianDollEnvelopes solution;

TEST(examples) {
    expectEqual(3, solution.maxEnvelopes({{5, 4}, {6, 4}, {6, 7}, {2, 3}}));
    expectEqual(1, solution.maxEnvelopes({{1, 1}, {1, 1}, {1, 1}}));
    expectEqual(5, solution.maxEnvelopes(
                       {{2, 100}, {3, 200}, {4, 300}, {5, 500}, {5, 400}, {5, 250}, {6, 370}, {6, 360}, {7, 380}}));
    expectEqual(1, solution.maxEnvelopes({{4, 5}, {4, 6}, {4, 7}}));
}
