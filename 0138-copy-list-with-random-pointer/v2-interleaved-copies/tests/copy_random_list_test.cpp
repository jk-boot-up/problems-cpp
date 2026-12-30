#include "../src/copy_random_list.hpp"

#include <iterator>
#include <map>
#include <utility>
#include <vector>

#include "check.hpp"

static CopyRandomList solution;

using Node = CopyRandomList::Node;

/** Builds a list from {val, randomIndex} pairs (randomIndex -1 = null). */
static Node* build(const std::vector<std::vector<int>>& spec) {
    std::vector<Node*> nodes;
    for (const std::vector<int>& s : spec) nodes.push_back(new Node(s[0]));
    for (int i = 0; i < std::ssize(spec); ++i) {
        if (i + 1 < std::ssize(spec)) nodes[i]->next = nodes[i + 1];
        if (spec[i][1] >= 0) nodes[i]->random = nodes[spec[i][1]];
    }
    return nodes[0];
}

/** The reverse of build: {val, randomIndex} for every node. */
static std::vector<std::vector<int>> describe(const Node* head) {
    std::map<const Node*, int> index;
    for (const Node* n = head; n != nullptr; n = n->next) index.emplace(n, static_cast<int>(index.size()));
    std::vector<std::vector<int>> out;
    for (const Node* n = head; n != nullptr; n = n->next) {
        out.push_back({n->val, n->random == nullptr ? -1 : index.at(n->random)});
    }
    return out;
}

static void freeList(Node* head) {
    while (head != nullptr) delete std::exchange(head, head->next);
}

TEST(deepCopy) {
    const std::vector<std::vector<int>> spec = {{7, -1}, {13, 0}, {11, 4}, {10, 2}, {1, 0}};
    Node* original = build(spec);
    Node* copy = solution.copyRandomList(original);
    expectEqual(spec, describe(copy));
    expectEqual(spec, describe(original));  // the original must be restored
    for (Node *a = original, *b = copy; a != nullptr; a = a->next, b = b->next) expectTrue(a != b);
    freeList(original);
    freeList(copy);
}

TEST(empty) { expectTrue(solution.copyRandomList(nullptr) == nullptr); }
