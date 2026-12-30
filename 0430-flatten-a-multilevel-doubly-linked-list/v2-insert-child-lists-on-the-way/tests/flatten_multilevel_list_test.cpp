#include "../src/flatten_multilevel_list.hpp"

#include <deque>
#include <vector>

#include "check.hpp"

static FlattenMultilevelList solution;

/* The nodes live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<FlattenMultilevelList::Node> nodes;

static FlattenMultilevelList::Node* list(const std::vector<int>& values) {
    FlattenMultilevelList::Node* head = nullptr;
    FlattenMultilevelList::Node* last = nullptr;
    for (int v : values) {
        FlattenMultilevelList::Node* n = &nodes.emplace_back(v);
        n->prev = last;
        if (last == nullptr) head = n;
        else last->next = n;
        last = n;
    }
    return head;
}

static std::vector<int> read(FlattenMultilevelList::Node* n) {
    std::vector<int> out;
    for (; n != nullptr; n = n->next) {
        expectTrue(n->child == nullptr);
        if (n->next != nullptr) expectTrue(n == n->next->prev);
        out.push_back(n->val);
    }
    return out;
}

TEST(examples) {
    FlattenMultilevelList::Node* a = list({1, 2, 3, 4, 5, 6});
    FlattenMultilevelList::Node* b = list({7, 8, 9, 10});
    FlattenMultilevelList::Node* c = list({11, 12});
    a->next->next->child = b;
    b->next->child = c;
    expectEqual({1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6}, read(solution.flatten(a)));
    FlattenMultilevelList::Node* d = list({1, 2});
    d->child = list({3});
    expectEqual({1, 3, 2}, read(solution.flatten(d)));
    expectTrue(solution.flatten(nullptr) == nullptr);
}
