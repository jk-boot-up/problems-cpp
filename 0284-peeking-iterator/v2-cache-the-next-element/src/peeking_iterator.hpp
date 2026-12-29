#pragma once

#include <cstddef>
#include <optional>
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
    Iterator inner;
    std::optional<int> ahead;  // the next element, already taken from inner

public:
    explicit PeekingIterator(const Iterator& iterator) : inner(iterator) { advance(); }

    int peek() const {
        if (!ahead) throw std::out_of_range("no more elements");
        return *ahead;
    }

    int next() {
        int v = peek();
        advance();
        return v;
    }

    bool hasNext() const { return ahead.has_value(); }

private:
    void advance() {
        if (inner.hasNext()) ahead = inner.next();
        else ahead.reset();
    }
};
