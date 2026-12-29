#pragma once

#include <iterator>
#include <random>
#include <utility>
#include <vector>

class KClosestPoints {
public:
    std::vector<std::vector<int>> kClosest(std::vector<std::vector<int>> points, int k) {
        int left = 0, right = std::ssize(points) - 1;
        std::mt19937 random(1);
        while (left < right) {
            std::swap(points[std::uniform_int_distribution<int>(left, right)(random)], points[right]);
            int pivot = distance(points[right]), next = left;
            for (int i = left; i < right; ++i)
                if (distance(points[i]) < pivot) std::swap(points[i], points[next++]);
            std::swap(points[next], points[right]);
            if (next == k) break;
            if (next < k) left = next + 1;
            else right = next - 1;
        }
        return {points.begin(), points.begin() + k};
    }

private:
    int distance(const std::vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; }
};
