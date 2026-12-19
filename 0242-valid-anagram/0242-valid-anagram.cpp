class Solution {
public:
    bool isAnagram(string s, string t) {
        if(static_cast<int>(s.size()) != static_cast<int>(t.size())) return false;
        unordered_map<int,int> mpp;
        for(int i = 0; i<static_cast<int>(s.size()); i++){ //TC : O(n)
            mpp[s[i]]++; //TC : O(1) 
            mpp[t[i]]--; //TC : O(1)
        }
        for(const auto& it : mpp){ //TC: O(26) -> O(1)
            if(it.second != 0) return false;
        }
        return true;
    }
};
// Total TC: O(n) average | SC: O(1) (at most 26 keys for lowercase a-z)