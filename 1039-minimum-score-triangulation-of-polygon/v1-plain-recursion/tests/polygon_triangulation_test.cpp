#include "../src/polygon_triangulation.hpp"

#include "check.hpp"

static PolygonTriangulation solution;

TEST(examples) {
    expectEqual(6, solution.minScoreTriangulation({1, 2, 3}));
    expectEqual(144, solution.minScoreTriangulation({3, 7, 4, 5}));
    expectEqual(13, solution.minScoreTriangulation({1, 3, 1, 4, 1, 5}));
}
