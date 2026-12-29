#include "../src/number_of_atoms.hpp"

#include "check.hpp"

static NumberOfAtoms solution;

TEST(examples) {
    expectEqual("H2O", solution.countOfAtoms("H2O"));
    expectEqual("H2MgO2", solution.countOfAtoms("Mg(OH)2"));
    expectEqual("K4N2O14S4", solution.countOfAtoms("K4(ON(SO3)2)2"));
    expectEqual("Be32", solution.countOfAtoms("Be32"));
    expectEqual("HO", solution.countOfAtoms("(OH)"));
}
