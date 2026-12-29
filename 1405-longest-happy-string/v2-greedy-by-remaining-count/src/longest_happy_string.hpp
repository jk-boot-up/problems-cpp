#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestHappyString {
public:
    std::string longestDiverseString(int a, int b, int c) {
        std::vector<int> left = {a, b, c};
        std::string sb;
        while (true) {
            std::vector<int> order = {0, 1, 2};
            std::stable_sort(order.begin(), order.end(), [&](int x, int y) { return left[y] < left[x]; });
            bool placed = false;
            for (int i : order) {
                if (left[i] == 0) break;
                char ch = static_cast<char>('a' + i);
                int n = std::ssize(sb);
                if (n >= 2 && sb[n - 1] == ch && sb[n - 2] == ch) continue;
                sb += ch;
                --left[i];
                placed = true;
                break;
            }
            if (!placed) return sb;
        }
    }
};
