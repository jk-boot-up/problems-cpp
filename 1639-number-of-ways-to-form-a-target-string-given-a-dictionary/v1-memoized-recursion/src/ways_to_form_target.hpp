#pragma once

#include <iterator>
#include <string>
#include <vector>

class WaysToFormTarget {
    std::vector<std::vector<int>> count;
    std::vector<std::vector<long long>> memo;
    std::string target;

public:
    int numWays(const std::vector<std::string>& words, const std::string& target) {
        int length = std::ssize(words[0]);
        this->target = target;
        count = std::vector<std::vector<int>>(length, std::vector<int>(26));
        for (const std::string& w : words)
            for (int c = 0; c < length; ++c) ++count[c][w[c] - 'a'];
        memo.assign(target.size(), std::vector<long long>(length, -1));
        return static_cast<int>(ways(0, 0));
    }

private:
    long long ways(int j, int column) {
        if (j == std::ssize(target)) return 1;
        if (std::ssize(count) - column < std::ssize(target) - j) return 0;
        if (memo[j][column] >= 0) return memo[j][column];
        long long use = count[column][target[j] - 'a'], sum = ways(j, column + 1);
        if (use > 0) sum += use * ways(j + 1, column + 1);
        return memo[j][column] = sum % 1'000'000'007;
    }
};
