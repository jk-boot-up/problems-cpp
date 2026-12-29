#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

class LongestHappyString {
public:
    std::string longestDiverseString(int a, int b, int c) {
        auto heapOrder = [](const std::vector<int>& x, const std::vector<int>& y) { return y[1] > x[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<int> counts = {a, b, c};
        for (int i = 0; i < 3; ++i)
            if (counts[i] > 0) heap.push({'a' + i, counts[i]});
        std::string out;
        while (!heap.empty()) {
            std::vector<int> most = heap.top();
            heap.pop();
            int n = std::ssize(out);
            if (n >= 2 && out[n - 1] == most[0] && out[n - 2] == most[0]) {
                if (heap.empty()) break;
                std::vector<int> second = heap.top();
                heap.pop();
                heap.push(most);
                most = std::move(second);
            }
            out += static_cast<char>(most[0]);
            if (--most[1] > 0) heap.push(most);
        }
        return out;
    }
};
