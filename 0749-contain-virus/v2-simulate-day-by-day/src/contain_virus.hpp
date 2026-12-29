#pragma once

#include <iterator>
#include <vector>

class ContainVirus {
public:
    int containVirus(const std::vector<std::vector<int>>& isInfected) {
        std::vector<std::vector<int>> g(isInfected.size());
        for (int r = 0; r < std::ssize(g); ++r) g[r] = isInfected[r];
        for (int total = 0;;) {
            std::vector<Region*> regions;
            std::vector<std::vector<bool>> seen(g.size(), std::vector<bool>(g[0].size()));
            std::vector<std::vector<int>> stamp(g.size(), std::vector<int>(g[0].size()));
            for (int r = 0; r < std::ssize(g); ++r) {
                for (int c = 0; c < std::ssize(g[0]); ++c) {
                    if (g[r][c] != 1 || seen[r][c]) continue;
                    Region* region = new Region();
                    regions.push_back(region);
                    explore(g, r, c, seen, stamp, static_cast<int>(regions.size()), region);
                }
            }
            Region* worst = nullptr;
            for (Region* x : regions)
                if (worst == nullptr || std::ssize(x->threatened) > std::ssize(worst->threatened)) worst = x;
            if (worst == nullptr || worst->threatened.empty()) return total;
            total += worst->walls;
            for (const std::vector<int>& p : worst->cells) g[p[0]][p[1]] = -1;
            for (Region* x : regions)
                if (x != worst)
                    for (const std::vector<int>& p : x->threatened) g[p[0]][p[1]] = 1;
        }
    }

private:
    struct Region {
        std::vector<std::vector<int>> cells;
        std::vector<std::vector<int>> threatened;
        int walls = 0;
    };

    void explore(const std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<bool>>& seen,
                 std::vector<std::vector<int>>& stamp, int id, Region* region) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g[0]) || g[r][c] == -1) return;
        if (g[r][c] == 0) {
            ++region->walls;
            if (stamp[r][c] != id) region->threatened.push_back({r, c});
            stamp[r][c] = id;
            return;
        }
        if (seen[r][c]) return;
        seen[r][c] = true;
        region->cells.push_back({r, c});
        explore(g, r + 1, c, seen, stamp, id, region);
        explore(g, r - 1, c, seen, stamp, id, region);
        explore(g, r, c + 1, seen, stamp, id, region);
        explore(g, r, c - 1, seen, stamp, id, region);
    }
};
