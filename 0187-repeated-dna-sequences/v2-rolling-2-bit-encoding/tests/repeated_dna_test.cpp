#include "../src/repeated_dna.hpp"

#include "check.hpp"

static RepeatedDNA solution;

TEST(examples) {
    expectEqual({"AAAAACCCCC", "CCCCCAAAAA"}, solution.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"));
    expectEqual({"AAAAAAAAAA"}, solution.findRepeatedDnaSequences("AAAAAAAAAAAAA"));
    expectEqual({}, solution.findRepeatedDnaSequences("ACGT"));
    expectEqual({}, solution.findRepeatedDnaSequences("ACGTACGTAC"));
}
