#pragma once

#include <iterator>
#include <vector>

class ConstructQuadTree {
public:
    /** Quad tree node. */
    struct Node {
        bool val;
        bool isLeaf;
        Node* topLeft = nullptr;
        Node* topRight = nullptr;
        Node* bottomLeft = nullptr;
        Node* bottomRight = nullptr;
    };

    Node* construct(const std::vector<std::vector<int>>& grid) { return build(grid, 0, 0, std::ssize(grid)); }

private:
    Node* build(const std::vector<std::vector<int>>& g, int r, int c, int size) {
        if (size == 1) return new Node{g[r][c] == 1, true};
        int h = size / 2;
        Node *tl = build(g, r, c, h), *tr = build(g, r, c + h, h);
        Node *bl = build(g, r + h, c, h), *br = build(g, r + h, c + h, h);
        if (tl->isLeaf && tr->isLeaf && bl->isLeaf && br->isLeaf && tl->val == tr->val && tr->val == bl->val &&
            bl->val == br->val) {
            return new Node{tl->val, true};
        }
        return new Node{true, false, tl, tr, bl, br};
    }
};
