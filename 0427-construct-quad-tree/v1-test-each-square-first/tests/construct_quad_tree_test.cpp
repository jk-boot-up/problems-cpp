#include "../src/construct_quad_tree.hpp"

#include <queue>
#include <string>
#include <vector>

#include "check.hpp"

static ConstructQuadTree solution;

/** Serializes like LeetCode: [isLeaf, val] per node in level order. Frees the tree on the way. */
static std::vector<std::string> serialize(ConstructQuadTree::Node* root) {
    std::vector<std::string> out;
    std::queue<ConstructQuadTree::Node*> queue;
    queue.push(root);
    while (!queue.empty()) {
        ConstructQuadTree::Node* n = queue.front();
        queue.pop();
        out.push_back(n->isLeaf ? (n->val ? "[1,1]" : "[1,0]") : "[0,*]");
        if (!n->isLeaf) {
            for (ConstructQuadTree::Node* child : {n->topLeft, n->topRight, n->bottomLeft, n->bottomRight})
                queue.push(child);
        }
        delete n;
    }
    return out;
}

TEST(checkerboard) {
    expectEqual({"[0,*]", "[1,0]", "[1,1]", "[1,1]", "[1,0]"}, serialize(solution.construct({{0, 1}, {1, 0}})));
}

TEST(uniform) { expectEqual({"[1,1]"}, serialize(solution.construct({{1, 1}, {1, 1}}))); }

TEST(mixed) {
    expectEqual({"[0,*]", "[1,1]", "[1,0]", "[1,1]", "[1,1]"},
                serialize(solution.construct({{1, 1, 0, 0}, {1, 1, 0, 0}, {1, 1, 1, 1}, {1, 1, 1, 1}})));
}
