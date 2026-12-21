class Solution {
public:
    string frequencySort(string s) {
        unordered_map<int, int> mpp;
        for (int i = 0; i < static_cast<int>(s.size()); i++) { // TC : O(n)
            mpp[s[i]]++;                                       // SC: O(1)
        }
        vector<pair<int, int>> vec(mpp.begin(), mpp.end()); // SC : O(n)
        sort(vec.begin(), vec.end(), [](const auto& a, const auto& b) {
            if (a.second == b.second) {
                return a.first < b.first;
            }
            return a.second > b.second;
        });
        string ans;
        for (const auto& it : vec) {
            ans.append(it.second, static_cast<char>(it.first)); //TC:O(n)
        }
        return ans;
    }
};

// Total TC:O(n) , SC : O(n)