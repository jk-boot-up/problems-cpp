#include "../src/maximum_spell_damage.hpp"

#include "check.hpp"

static MaximumSpellDamage solution;

TEST(examples) {
    expectEqual(6LL, solution.maximumTotalDamage({1, 1, 3, 4}));
    expectEqual(13LL, solution.maximumTotalDamage({7, 1, 6, 6}));
    expectEqual(3000000000LL, solution.maximumTotalDamage({1000000000, 1000000000, 1000000000}));
    expectEqual(26LL, solution.maximumTotalDamage({5, 9, 2, 10, 2, 1, 6, 6, 3}));
}
