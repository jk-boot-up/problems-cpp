#pragma once

#include <queue>
#include <string>
#include <vector>

class ReorganizeString {
public:
    std::string reorganizeString(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        auto heapOrder = [&](int a, int b) { return count[b] > count[a]; };
        std::priority_queue<int, std::vector<int>, decltype(heapOrder)> heap(heapOrder);
        for (int c = 0; c < 26; ++c)
            if (count[c] > 0) heap.push(c);
        std::string out;
        int waiting = -1;
        while (!heap.empty()) {
            int c = heap.top();
            heap.pop();
            out += static_cast<char>('a' + c);
            --count[c];
            if (waiting >= 0) heap.push(waiting);
            waiting = count[c] > 0 ? c : -1;
        }
        return waiting >= 0 ? "" : out;
    }
};
