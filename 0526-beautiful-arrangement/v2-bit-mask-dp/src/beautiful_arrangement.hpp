#pragma once

#include <bit>
#include <iterator>
#include <vector>

class BeautifulArrangement {
public:
    int countArrangement(int n) {
        std::vector<int> ways(1 << n);
        ways[0] = 1;
        for (int set = 0; set < std::ssize(ways); ++set) {
            if (ways[set] == 0) continue;
            int position = std::popcount(static_cast<unsigned>(set)) + 1;
            for (int x = 1; x <= n; ++x)
                if (((set >> (x - 1)) & 1) == 0 && (x % position == 0 || position % x == 0))
                    ways[set | (1 << (x - 1))] += ways[set];
        }
        return ways.back();
    }
};
