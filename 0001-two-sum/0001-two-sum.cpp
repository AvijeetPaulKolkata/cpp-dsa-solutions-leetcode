class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> mpp;
        int remaining;
        for (size_t i = 0; i < nums.size(); i++) { //TC : O(n)
            remaining = target - nums[i]; 
            auto it = mpp.find(remaining); //TC: O(1) in BEst /AVG Case and Worst Case O(n)
            if (it != mpp.end()) {
                return {it->second, static_cast<int>(i)};
            }
            mpp[nums[i]] = i; // TC: O(1) avg, O(n) worst case
        }

        return {};
    }
};

// TC :O(n) in Best/Avg Case O(n^2) in Worse Case When Collision occurs , SC: O(n)