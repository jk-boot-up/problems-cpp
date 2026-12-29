#include "../src/count_square_triples.hpp"

#include "check.hpp"

static CountSquareTriples solution;

TEST(examples) {
    expectEqual(2, solution.countTriples(5));
    expectEqual(4, solution.countTriples(10));
    expectEqual(0, solution.countTriples(4));
    expectEqual(8, solution.countTriples(15));
    expectEqual(330, solution.countTriples(250));
}
