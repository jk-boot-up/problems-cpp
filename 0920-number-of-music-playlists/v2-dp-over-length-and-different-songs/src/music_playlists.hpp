#pragma once

#include <algorithm>
#include <vector>

class MusicPlaylists {
public:
    int numMusicPlaylists(int n, int goal, int k) {
        long long mod = 1'000'000'007;
        std::vector<long long> ways(n + 1);
        ways[0] = 1;
        for (int length = 1; length <= goal; ++length) {
            for (int j = n; j > 0; --j) ways[j] = (ways[j - 1] * (n - j + 1) + ways[j] * std::max(0, j - k)) % mod;
            ways[0] = 0;
        }
        return static_cast<int>(ways[n]);
    }
};
