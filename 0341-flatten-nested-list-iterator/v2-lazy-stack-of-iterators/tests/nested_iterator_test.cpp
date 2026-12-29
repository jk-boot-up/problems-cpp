#include "../src/nested_iterator.hpp"

#include <utility>
#include <vector>

#include "check.hpp"

static NestedInteger i(int value) { return NestedInteger::of(value); }

static NestedInteger l(std::vector<NestedInteger> items) { return NestedInteger::list(std::move(items)); }

static std::vector<int> drain(const std::vector<NestedInteger>& input) {
    NestedIterator it(input);
    std::vector<int> out;
    while (it.hasNext()) out.push_back(it.next());
    return out;
}

TEST(examples) {
    expectEqual({1, 1, 2, 1, 1}, drain({l({i(1), i(1)}), i(2), l({i(1), i(1)})}));
    expectEqual({1, 4, 6}, drain({i(1), l({i(4), l({i(6)})})}));
    expectEqual({}, drain({l({}), l({l({})})}));
    expectEqual({0, -3}, drain({l({l({l({i(0)})})}), l({}), i(-3)}));
}
