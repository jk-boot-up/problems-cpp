#pragma once

class PaintGrid {
public:
    int numOfWays(int n) {
        long long aba = 6, abc = 6;
        for (int row = 1; row < n; ++row) {
            long long next = (3 * aba + 2 * abc) % 1'000'000'007;
            abc = 2 * (aba + abc) % 1'000'000'007;
            aba = next;
        }
        return static_cast<int>((aba + abc) % 1'000'000'007);
    }
};
