#pragma once

#include <queue>
#include <vector>

class AveragePassRatio {
    struct Class {
        double gain;  // how much one more passing student raises the ratio
        double pass;
        double total;

        Class(double pass, double total) : gain((pass + 1) / (total + 1) - pass / total), pass(pass), total(total) {}

        bool operator<(const Class& o) const { return gain < o.gain; }
    };

public:
    double maxAverageRatio(const std::vector<std::vector<int>>& classes, int extraStudents) {
        std::priority_queue<Class> heap;  // largest gain on top
        for (const std::vector<int>& c : classes) heap.emplace(c[0], c[1]);
        while (extraStudents-- > 0) {
            Class best = heap.top();
            heap.pop();
            heap.emplace(best.pass + 1, best.total + 1);
        }
        double sum = 0;
        for (; !heap.empty(); heap.pop()) sum += heap.top().pass / heap.top().total;
        return sum / static_cast<double>(classes.size());
    }
};
