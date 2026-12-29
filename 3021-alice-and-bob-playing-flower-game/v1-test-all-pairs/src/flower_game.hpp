#pragma once

class FlowerGame {
public:
    long long flowerGame(int n, int m) {
        long long wins = 0;
        for (int x = 1; x <= n; ++x)
            for (int y = 1; y <= m; ++y)
                if ((x + y) % 2 == 1) ++wins;
        return wins;
    }
};
