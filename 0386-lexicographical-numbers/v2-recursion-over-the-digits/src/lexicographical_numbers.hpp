#pragma once

#include <vector>

class LexicographicalNumbers {
public:
    std::vector<int> lexicalOrder(int n) {
        std::vector<int> out;
        for (int first = 1; first <= 9; ++first) visit(first, n, out);
        return out;
    }

private:
    void visit(int x, int n, std::vector<int>& out) {
        if (x > n) return;
        out.push_back(x);
        for (int digit = 0; digit <= 9; ++digit) visit(10 * x + digit, n, out);
    }
};
