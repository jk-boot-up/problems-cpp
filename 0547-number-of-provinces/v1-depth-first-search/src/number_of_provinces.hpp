#pragma once

#include <iterator>
#include <vector>

class NumberOfProvinces {
public:
    int findCircleNum(const std::vector<std::vector<int>>& isConnected) {
        std::vector<bool> seen(isConnected.size());
        int provinces = 0;
        for (int city = 0; city < std::ssize(seen); ++city) {
            if (seen[city]) continue;
            ++provinces;
            visit(isConnected, city, seen);
        }
        return provinces;
    }

private:
    void visit(const std::vector<std::vector<int>>& isConnected, int city, std::vector<bool>& seen) {
        seen[city] = true;
        for (int next = 0; next < std::ssize(seen); ++next)
            if (isConnected[city][next] == 1 && !seen[next]) visit(isConnected, next, seen);
    }
};
