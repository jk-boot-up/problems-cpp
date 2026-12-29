#pragma once

#include <iterator>
#include <vector>

class NumberOfProvinces {
    std::vector<int> parent;

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    int findCircleNum(const std::vector<std::vector<int>>& isConnected) {
        int n = std::ssize(isConnected), provinces = n;
        parent = std::vector<int>(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                if (isConnected[i][j] == 1) {
                    int a = find(i), b = find(j);
                    if (a != b) {
                        parent[a] = b;
                        --provinces;
                    }
                }
            }
        }
        return provinces;
    }
};
