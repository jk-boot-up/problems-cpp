#pragma once

#include <deque>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class ClearStars {
public:
    std::string clearStars(const std::string& s) {
        std::vector<std::deque<int>> places;
        for (int i = 0; i < 26; ++i) places.emplace_back();
        std::string a = s;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] != '*') {
                places[a[i] - 'a'].push_front(i);
                continue;
            }
            int smallest = 0;
            while (places[smallest].empty()) ++smallest;
            const int front = places[smallest].front();
            places[smallest].pop_front();
            a[front] = '*';
        }
        return replaceAll(a, "*", "");
    }
};
