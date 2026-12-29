#include "../src/recipes_from_supplies.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static RecipesFromSupplies solution;

static std::vector<std::string> solve(const std::vector<std::string>& r, const std::vector<std::vector<std::string>>& i,
                                      const std::vector<std::string>& s) {
    std::vector<std::string> out = solution.findAllRecipes(r, i, s);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({"bread"},
                solve(std::vector<std::string>{"bread"}, std::vector<std::vector<std::string>>{{"yeast", "flour"}},
                      {"yeast", "flour", "corn"}));
    expectEqual({"bread", "burger", "sandwich"},
                solve(std::vector<std::string>{"bread", "sandwich", "burger"},
                      std::vector<std::vector<std::string>>{
                          {"yeast", "flour"}, {"bread", "meat"}, {"sandwich", "meat", "bread"}},
                      {"yeast", "flour", "meat"}));
    expectEqual({},
                solve(std::vector<std::string>{"a", "b"}, std::vector<std::vector<std::string>>{{"b"}, {"a"}}, {"c"}));
    expectEqual({"a"}, solve(std::vector<std::string>{"a", "b"},
                             std::vector<std::vector<std::string>>{{"c"}, {"a", "d"}}, {"c"}));
}
