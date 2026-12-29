#pragma once

#include <utility>
#include <vector>

class BeautifulArrangement {
public:
    int countArrangement(int n) {
        std::vector<int> numbers(n + 1);
        for (int i = 1; i <= n; ++i) numbers[i] = i;
        return fill(numbers, n);
    }

private:
    int fill(std::vector<int>& a, int position) {
        if (position < 2) return 1;
        int ways = 0;
        for (int i = 1; i <= position; ++i) {
            if (a[i] % position != 0 && position % a[i] != 0) continue;
            swap(a, i, position);
            ways += fill(a, position - 1);
            swap(a, i, position);
        }
        return ways;
    }

    void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
