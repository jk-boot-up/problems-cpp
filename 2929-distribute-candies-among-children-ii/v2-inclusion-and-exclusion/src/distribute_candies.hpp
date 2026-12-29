#pragma once

class DistributeCandies {
public:
    long long distributeCandies(int n, int limit) {
        int over = limit + 1;
        return ways(n) - 3 * ways(n - over) + 3 * ways(n - 2LL * over) - ways(n - 3LL * over);
    }

private:
    long long ways(long long candies) { return candies < 0 ? 0 : (candies + 2) * (candies + 1) / 2; }
};
