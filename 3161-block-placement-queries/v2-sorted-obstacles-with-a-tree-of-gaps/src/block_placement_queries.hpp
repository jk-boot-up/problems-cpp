#pragma once

#include <algorithm>
#include <iterator>
#include <set>
#include <vector>

class BlockPlacementQueries {
    int size = 1;
    std::vector<int> tree;  // maximum tree: at every obstacle, the free gap in front of it

public:
    std::vector<bool> getResults(const std::vector<std::vector<int>>& queries) {
        int max = 0;
        for (const std::vector<int>& q : queries) max = std::max(max, q[1]);
        size = 1;
        while (size <= max) size *= 2;
        tree.assign(2 * size, 0);
        std::set<int> obstacles = {0};
        std::vector<bool> answers;
        for (const std::vector<int>& q : queries) {
            int x = q[1];
            if (q[0] == 1) {
                auto next = obstacles.upper_bound(x);
                set(x, x - *std::prev(next));
                if (next != obstacles.end()) set(*next, *next - x);
                obstacles.insert(x);
            } else {
                int last = *std::prev(obstacles.upper_bound(x));  // the last obstacle at or before x
                answers.push_back(std::max(x - last, maxUpTo(last)) >= q[2]);
            }
        }
        return answers;
    }

private:
    void set(int i, int gap) {
        i += size;
        tree[i] = gap;
        for (; i > 1; i /= 2) tree[i / 2] = std::max(tree[i], tree[i ^ 1]);
    }

    int maxUpTo(int r) {
        int best = 0;
        for (int l = size, h = r + size + 1; l < h; l /= 2, h /= 2) {
            if (l % 2 == 1) best = std::max(best, tree[l++]);
            if (h % 2 == 1) best = std::max(best, tree[--h]);
        }
        return best;
    }
};
