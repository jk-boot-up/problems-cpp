#include "../src/permutation_sequence.hpp"

#include <string>

#include "check.hpp"

static PermutationSequence solution;

static void finds(int n, int k, const std::string& expected) { expectEqual(expected, solution.getPermutation(n, k)); }

TEST(findsTable) {
    finds(3, 3, "213");
    finds(4, 9, "2314");
    finds(3, 1, "123");
    finds(3, 6, "321");
    finds(9, 362880, "987654321");
}
