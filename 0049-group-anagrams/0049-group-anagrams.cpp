class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::vector<vector<string>> ans;
        std::unordered_map<string, vector<string>> hmap;

        for (int i = 0; i < strs.size(); ++i) {
            string key = strs[i];
            sort(key.begin(), key.end());

            if (hmap.contains(key)) {
                hmap[key].push_back(strs[i]);
            }
            else {
                hmap[key] = std::vector<string> {strs[i]};
            }
        }

        for (const auto& pair : hmap) {
            std::vector<string> vals;
            for (const auto& val : pair.second) {
                vals.push_back(val);
            }
            ans.push_back(vals);
        }

        return ans;
     }
};