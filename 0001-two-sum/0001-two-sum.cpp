class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        std::unordered_map<int, int> hmap;
        std::vector<int> ans;
        for (int i = 0; i < nums.size(); ++i) {
            int complement = target - nums[i];
            if (hmap.contains(complement)) {
                ans = {i, hmap[complement]};
                return ans;
            }
            hmap[nums[i]] = i;
        }
        return ans;
    }
};