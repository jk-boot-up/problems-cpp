#include "../src/minimum_genetic_mutation.hpp"

#include "check.hpp"

static MinimumGeneticMutation solution;

TEST(one) { expectEqual(1, solution.minMutation("AACCGGTT", "AACCGGTA", {"AACCGGTA"})); }

TEST(two) { expectEqual(2, solution.minMutation("AACCGGTT", "AAACGGTA", {"AACCGGTA", "AACCGCTA", "AAACGGTA"})); }

TEST(impossible) {
    expectEqual(-1, solution.minMutation("AAAAAAAA", "CCCCCCCC", {"AAAAAAAC", "CCCCCCCC"}));
    expectEqual(-1, solution.minMutation("AACCGGTT", "AACCGGTA", {}));
}
