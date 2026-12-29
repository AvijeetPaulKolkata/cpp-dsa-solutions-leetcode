class Solution {
public:
    bool HelperFunc(vector<int>& nums, int count){
        if(count >= static_cast<int>(nums.size()) - 1) return false;
        nums.insert(nums.begin(),nums.back());
        nums.pop_back();
        if(is_sorted(nums.begin(), nums.end())) return true;// TC: O(N)
        return HelperFunc(nums, count +1); //SC: O(N)
    }
    bool check(vector<int>& nums) {
        int count = 0;
        if(is_sorted(nums.begin(), nums.end())) return true; // TC: O(N)
        return HelperFunc(nums, count);// TC: O(N^2)
    }
};

//TC : O(N^2) In worst case Helper function runs N times and check is_sorted N times.
//SC: O(N) Height of the stack.

//TODO : Revisit O(N)