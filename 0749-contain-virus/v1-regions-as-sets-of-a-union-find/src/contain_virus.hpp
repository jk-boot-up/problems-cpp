#pragma once

#include <iterator>
#include <vector>

class ContainVirus {
    inline static const std::vector<std::vector<int>> DIRS = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
    std::vector<int> parent;

public:
    int containVirus(const std::vector<std::vector<int>>& isInfected) {
        int m = std::ssize(isInfected), n = std::ssize(isInfected[0]), total = 0;
        std::vector<std::vector<int>> g(m);
        for (int r = 0; r < m; ++r) g[r] = isInfected[r];
        while (true) {
            joinRegions(g);
            std::vector<int> threatened(m * n);
            std::vector<int> walls(m * n);
            int worst = 0;
            for (int r = 0; r < m; ++r) {
                for (int c = 0; c < n; ++c) {
                    if (g[r][c] != 0) continue;
                    std::vector<int> around = regionsAround(g, r, c);
                    for (int i = 0; i < 4; ++i) {
                        if (around[i] < 0) continue;
                        ++walls[around[i]];
                        bool known = false;
                        for (int j = 0; j < i; ++j) known |= around[j] == around[i];
                        if (!known) ++threatened[around[i]];
                    }
                }
            }
            for (int i = 0; i < m * n; ++i)
                if (threatened[i] > threatened[worst]) worst = i;
            if (threatened[worst] == 0) return total;
            total += walls[worst];
            g = nextDay(g, worst);
        }
    }

private:
    void joinRegions(const std::vector<std::vector<int>>& g) {
        int m = std::ssize(g), n = std::ssize(g[0]);
        parent = std::vector<int>(m * n);
        for (int i = 0; i < m * n; ++i) parent[i] = i;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] != 1) continue;
                if (r > 0 && g[r - 1][c] == 1) parent[find(r * n + c)] = find((r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) parent[find(r * n + c)] = find(r * n + c - 1);
            }
        }
    }

    std::vector<int> regionsAround(const std::vector<std::vector<int>>& g, int r, int c) {
        std::vector<int> around(4);
        for (int i = 0; i < 4; ++i) {
            int a = r + DIRS[i][0], b = c + DIRS[i][1];
            bool infected = a >= 0 && b >= 0 && a < std::ssize(g) && b < std::ssize(g[0]) && g[a][b] == 1;
            around[i] = infected ? find(a * static_cast<int>(g[0].size()) + b) : -1;
        }
        return around;
    }

    std::vector<std::vector<int>> nextDay(const std::vector<std::vector<int>>& g, int isolated) {
        int m = std::ssize(g), n = std::ssize(g[0]);
        std::vector<std::vector<int>> next(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                next[r][c] = g[r][c] == 1 && find(r * n + c) == isolated ? -1 : g[r][c];
                if (g[r][c] != 0) continue;
                for (int region : regionsAround(g, r, c))
                    if (region >= 0 && region != isolated) next[r][c] = 1;
            }
        }
        return next;
    }

    int find(int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
