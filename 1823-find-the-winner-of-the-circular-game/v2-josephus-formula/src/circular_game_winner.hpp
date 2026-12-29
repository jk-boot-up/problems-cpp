#pragma once

class CircularGameWinner {
public:
    int findTheWinner(int n, int k) {
        int winner = 0;
        for (int m = 2; m <= n; ++m) winner = (winner + k) % m;
        return winner + 1;
    }
};
