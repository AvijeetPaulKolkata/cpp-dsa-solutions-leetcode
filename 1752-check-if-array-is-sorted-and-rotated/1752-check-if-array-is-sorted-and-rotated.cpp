class Solution {
public:
    bool check(vector<int>& nums) {
        if(is_sorted(nums.begin() , nums.end())) return true;
        int hitCount = 0;
        for(int i = 0; i< static_cast<int>(nums.size())-1; i++){//TC : O(N)
            if(nums[i]>nums[i+1]) {
                hitCount++;
            }
        }
        if(hitCount == 0) return true;
        if(hitCount > 1) return false; 
        return nums[static_cast<int>(nums.size())-1]<=nums[0];
    }
    
};

//Revisited TC: O(N), SC : O(1)