#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class ReconstructItinerary {
public:
    std::vector<std::string> findItinerary(const std::vector<std::vector<std::string>>& tickets) {
        std::vector<std::vector<std::string>> sorted = tickets;
        std::stable_sort(
            sorted.begin(), sorted.end(),
            [](const std::vector<std::string>& a, const std::vector<std::string>& b) { return a[1] < b[1]; });
        std::vector<std::string> way = {"JFK"};
        std::vector<bool> used(sorted.size());
        travel(sorted, used, way);
        return way;
    }

private:
    bool travel(const std::vector<std::vector<std::string>>& tickets, std::vector<bool>& used,
                std::vector<std::string>& way) {
        if (std::ssize(way) == std::ssize(tickets) + 1) return true;
        std::string here = way.back();
        for (int i = 0; i < std::ssize(used); ++i) {
            if (used[i] || tickets[i][0] != here) continue;
            used[i] = true;
            way.push_back(tickets[i][1]);
            if (travel(tickets, used, way)) return true;
            way.pop_back();
            used[i] = false;
        }
        return false;
    }
};
