#include "../src/shortest_path_all_keys.hpp"

#include "check.hpp"

static ShortestPathAllKeys solution;

TEST(examples) {
    expectEqual(8, solution.shortestPathAllKeys({"@.a..", "###.#", "b.A.B"}));
    expectEqual(6, solution.shortestPathAllKeys({"@..aA", "..B#.", "....b"}));
    expectEqual(-1, solution.shortestPathAllKeys({"@Aa"}));
    expectEqual(1, solution.shortestPathAllKeys({"@a"}));
}
