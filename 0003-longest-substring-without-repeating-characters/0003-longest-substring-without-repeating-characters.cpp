class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        unordered_set <char> hmap;
        int ans = 0;
        int left = 0;
        for (int right = 0; right < s.size(); ++right) {
            while (hmap.find(s[right]) != hmap.end()) {
                hmap.erase(s[left]);
                left += 1;
            }
            hmap.insert(s[right]);
            
            ans = max(ans, right - left + 1);
        }

        return ans;

    }
};