#include "../src/predict_the_winner.hpp"

#include "check.hpp"

static PredictTheWinner solution;

TEST(examples) {
    expectFalse(solution.predictTheWinner({1, 5, 2}));
    expectTrue(solution.predictTheWinner({1, 5, 233, 7}));
    expectTrue(solution.predictTheWinner({0}));
    expectTrue(solution.predictTheWinner({2, 2}));
}
