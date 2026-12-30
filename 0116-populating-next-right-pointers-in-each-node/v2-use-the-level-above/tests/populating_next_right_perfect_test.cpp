#include "../src/populating_next_right_perfect.hpp"

#include <vector>

#include "check.hpp"

static PopulatingNextRightPerfect solution;

TEST(perfectTree) {
    std::vector<PopulatingNextRightPerfect::Node*> n(8);
    for (int i = 7; i >= 1; --i)
        n[i] = new PopulatingNextRightPerfect::Node(i, 2 * i < 8 ? n[2 * i] : nullptr,
                                                    2 * i + 1 < 8 ? n[2 * i + 1] : nullptr);
    solution.connect(n[1]);
    expectTrue(n[1]->next == nullptr);
    expectTrue(n[3] == n[2]->next);
    expectTrue(n[5] == n[4]->next);
    expectTrue(n[6] == n[5]->next);
    expectTrue(n[7] == n[6]->next);
    expectTrue(n[7]->next == nullptr);
    for (PopulatingNextRightPerfect::Node* node : n) delete node;
}
