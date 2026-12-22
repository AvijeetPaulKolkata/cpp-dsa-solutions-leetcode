class Solution {
public:
    int minDeletion(string s, int k) {
        unordered_map<char, int> mpp;
        int target = INT_MAX;
        int output = 0;
        for(int i = 0; i<static_cast<int>(s.length()); i++){ //TC : O(n)
            mpp[s[i]]++; //TC: O(1) BEst & Avg case and Worst Case O(n) , SC: O(k) where k <= 26 distinct chars.
        }
        vector<pair<char, int>> vec(mpp.begin(), mpp.end());
        sort(vec.begin(), vec.end(), [](const auto& a, const auto& b){ // TC : O(klogk) where k<=26 distinct chars , so O(26log26) = O(1)
            if(a.second == b.second){
                return a.first < b.first;
            }else{
                return a.second < b.second;
            }
        });
        if(static_cast<int>(vec.size()) <= k){
            return output;
        }
        target = static_cast<int>(vec.size()) - k;
        for(auto it = 0 ; it < target; it++){ //TC: O(k) where k<= 26 distinct characters, so O(26) => O(1)
            output += vec[it].second;
        }
        return output;
    }
}; 
// Total TC : O(n) and SC : O(1) [O(k) where k <= 26 distinct chars.]