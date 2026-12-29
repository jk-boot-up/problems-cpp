#pragma once

#include <iterator>
#include <vector>

class MaxProbabilityPath {
public:
    double maxProbability(int n, const std::vector<std::vector<int>>& edges, const std::vector<double>& succProb,
                          int start, int end) {
        std::vector<double> best(n);
        best[start] = 1;
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < std::ssize(edges); ++i) {
                int a = edges[i][0], b = edges[i][1];
                if (best[a] * succProb[i] > best[b]) {
                    best[b] = best[a] * succProb[i];
                    changed = true;
                }
                if (best[b] * succProb[i] > best[a]) {
                    best[a] = best[b] * succProb[i];
                    changed = true;
                }
            }
        }
        return best[end];
    }
};
