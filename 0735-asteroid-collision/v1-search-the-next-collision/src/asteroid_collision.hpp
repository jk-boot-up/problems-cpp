#pragma once

#include <iterator>
#include <vector>

class AsteroidCollision {
public:
    std::vector<int> asteroidCollision(const std::vector<int>& asteroids) {
        std::vector<int> row(asteroids.begin(), asteroids.end());
        int i;
        while ((i = nextCollision(row)) >= 0) {
            int sum = row[i] + row[i + 1];  // the sign shows the winner
            if (sum >= 0) row.erase(row.begin() + i + 1);
            if (sum <= 0) row.erase(row.begin() + i);
        }
        return row;
    }

private:
    int nextCollision(const std::vector<int>& row) {
        for (int i = 0; i + 1 < std::ssize(row); ++i)
            if (row[i] > 0 && row[i + 1] < 0) return i;
        return -1;
    }
};
