#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>
#include <vector>

class FrequencyDifference {
public:
    int maxDifference(const std::string& s, int k) {
        int best = INT_MIN;
        for (char a = '0'; a <= '4'; ++a)
            for (char b = '0'; b <= '4'; ++b)
                if (a != b) best = std::max(best, difference(s, k, a, b));
        return best;
    }

private:
    int difference(const std::string& s, int k, char a, char b) {
        int none = INT_MAX / 2, best = INT_MIN;
        std::vector<int> min = {none, none, none, none};
        int endA = 0, endB = 0, startA = 0, startB = 0;
        for (int end = 1, start = 0; end <= std::ssize(s); ++end) {
            if (s[end - 1] == a) ++endA;
            if (s[end - 1] == b) ++endB;
            while (end - start >= k && endB > startB) {
                int parity = startA % 2 * 2 + startB % 2;
                min[parity] = std::min(min[parity], startA - startB);
                if (s[start] == a) ++startA;
                if (s[start] == b) ++startB;
                ++start;
            }
            int fitting = min[(endA + 1) % 2 * 2 + endB % 2];
            if (fitting != none) best = std::max(best, endA - endB - fitting);
        }
        return best;
    }
};
