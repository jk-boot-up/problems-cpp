#include "../src/queue_reconstruction.hpp"

#include "check.hpp"

static QueueReconstruction solution;

TEST(examples) {
    expectEqual({{5, 0}, {7, 0}, {5, 2}, {6, 1}, {4, 4}, {7, 1}},
                solution.reconstructQueue({{7, 0}, {4, 4}, {7, 1}, {5, 0}, {6, 1}, {5, 2}}));
    expectEqual({{4, 0}, {5, 0}, {2, 2}, {3, 2}, {1, 4}, {6, 0}},
                solution.reconstructQueue({{6, 0}, {5, 0}, {4, 0}, {3, 2}, {2, 2}, {1, 4}}));
}
