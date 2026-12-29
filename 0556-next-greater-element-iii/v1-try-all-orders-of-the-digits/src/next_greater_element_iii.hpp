#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>

class NextGreaterElementIII {
    long long best = 0;

public:
    int nextGreaterElement(int n) {
        best = LLONG_MAX;
        build(std::to_string(n), 0, n);
        return best > INT_MAX ? -1 : static_cast<int>(best);
    }

private:
    void build(const std::string& rest, long long number, int n) {
        if (rest.empty()) {
            if (number > n) best = std::min(best, number);
            return;
        }
        for (int i = 0; i < std::ssize(rest); ++i)
            if (static_cast<int>(rest.find(rest[i])) == i)
                build(rest.substr(0, i) + rest.substr(i + 1), 10 * number + rest[i] - '0', n);
    }
};
