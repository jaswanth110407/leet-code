
class Solution {
    public int longestArithmetic(int[] nums) {

        int n = nums.length;
        int m = n - 1;

        long[] diff = new long[m];
        int[] left = new int[m];
        int[] right = new int[m];

        // Calculate differences
        for (int i = 0; i < m; i++) {
            diff[i] = (long) nums[i + 1] - nums[i];
        }

        // Calculate left lengths
        for (int i = 0; i < m; i++) {
            left[i] = 1;

            if (i > 0 && diff[i] == diff[i - 1]) {
                left[i] = left[i - 1] + 1;
            }
        }

        // Calculate right lengths
        for (int i = m - 1; i >= 0; i--) {
            right[i] = 1;

            if (i < m - 1 && diff[i] == diff[i + 1]) {
                right[i] = right[i + 1] + 1;
            }
        }

        int ans = 3;

        // Existing arithmetic subarray
        for (int i = 0; i < m; i++) {
            ans = Math.max(ans, left[i] + 2);
        }

        // Replace one element
        for (int i = 1; i < n - 1; i++) {

            long sum = (long) nums[i - 1] + nums[i + 1];

            if (sum % 2 != 0) {
                continue;
            }

            long d = ((long) nums[i + 1] - nums[i - 1]) / 2;

            int l = 0;
            int r = 0;

            if (i >= 2 && diff[i - 2] == d) {
                l = left[i - 2];
            }

            if (i + 1 < m && diff[i + 1] == d) {
                r = right[i + 1];
            }

            ans = Math.max(ans, l + r + 3);
        }

        return Math.min(ans, n);
    }
}
