#include "../src/variable_operations.hpp"

#include "check.hpp"

static VariableOperations solution;

TEST(examples) {
    expectEqual(1, solution.finalValueAfterOperations({"--X", "X++", "X++"}));
    expectEqual(3, solution.finalValueAfterOperations({"++X", "++X", "X++"}));
    expectEqual(0, solution.finalValueAfterOperations({"X++", "++X", "--X", "X--"}));
}
