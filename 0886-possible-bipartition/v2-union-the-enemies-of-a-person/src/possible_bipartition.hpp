#pragma once

#include <vector>

class PossibleBipartition {
public:
    bool possibleBipartition(int n, const std::vector<std::vector<int>>& dislikes) {
        std::vector<int> parent(n + 1);
        std::vector<int> enemy(n + 1);
        for (int i = 0; i <= n; ++i) parent[i] = i;
        for (const std::vector<int>& d : dislikes) {
            int a = d[0], b = d[1];
            if (find(parent, a) == find(parent, b)) return false;
            if (enemy[a] == 0) enemy[a] = b;
            else parent[find(parent, b)] = find(parent, enemy[a]);
            if (enemy[b] == 0) enemy[b] = a;
            else parent[find(parent, a)] = find(parent, enemy[b]);
        }
        return true;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
