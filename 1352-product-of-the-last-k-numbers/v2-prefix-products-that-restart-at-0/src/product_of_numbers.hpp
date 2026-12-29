#pragma once

#include <iterator>
#include <vector>

class ProductOfNumbers {
    std::vector<int> prefix = {1};

public:
    void add(int num) {
        if (num == 0) {
            prefix.clear();
            prefix.push_back(1);
        } else prefix.push_back(prefix.back() * num);
    }

    int getProduct(int k) {
        int n = std::ssize(prefix);
        return k >= n ? 0 : prefix.back() / prefix[n - 1 - k];
    }
};
