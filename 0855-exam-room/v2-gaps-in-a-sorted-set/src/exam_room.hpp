#pragma once

#include <iterator>
#include <set>

class ExamRoom {
    /** Free seats between two students; from = -1 and to = n stand for the walls. */
    struct Gap {
        int distance;
        int from;
        int to;

        /** Largest distance first, then the smallest seat. */
        bool operator<(const Gap& o) const { return distance != o.distance ? distance > o.distance : from < o.from; }
    };

    int n;
    std::set<int> students;
    std::set<Gap> gaps;

public:
    explicit ExamRoom(int n) : n(n) { gaps.insert(gap(-1, n)); }

    int seat() {
        Gap g = *gaps.begin();
        gaps.erase(gaps.begin());
        int p = g.from == -1 ? 0 : g.to == n ? n - 1 : (g.from + g.to) / 2;
        gaps.insert(gap(g.from, p));
        gaps.insert(gap(p, g.to));
        students.insert(p);
        return p;
    }

    void leave(int p) {
        auto at = students.find(p);
        int left = at == students.begin() ? -1 : *std::prev(at);
        int right = std::next(at) == students.end() ? n : *std::next(at);
        students.erase(at);
        gaps.erase(gap(left, p));
        gaps.erase(gap(p, right));
        gaps.insert(gap(left, right));
    }

private:
    Gap gap(int from, int to) const {
        int distance = from == -1 && to == n ? n : from == -1 ? to : to == n ? n - 1 - from : (to - from) / 2;
        return {distance, from, to};
    }
};
