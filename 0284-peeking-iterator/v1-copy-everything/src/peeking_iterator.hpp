#pragma once

#include <cstddef>
#include <iterator>
#include <stdexcept>
#include <utility>
#include <vector>

/** The plain iterator that LeetCode provides: it can only move forward. */
class Iterator {
    std::vector<int> nums;
    std::size_t at = 0;

public:
    explicit Iterator(std::vector<int> nums) : nums(std::move(nums)) {}

    int next() { return nums.at(at++); }

    bool hasNext() const { return at < nums.size(); }
};

class PeekingIterator {
    std::vector<int> values;
    int position = 0;

public:
    explicit PeekingIterator(Iterator iterator) {
        while (iterator.hasNext()) values.push_back(iterator.next());
    }

    int peek() const {
        if (!hasNext()) throw std::out_of_range("no more elements");
        return values[position];
    }

    int next() {
        int value = peek();
        ++position;
        return value;
    }

    bool hasNext() const { return position < std::ssize(values); }
};
