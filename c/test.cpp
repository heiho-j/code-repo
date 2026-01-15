#include <bits/stdc++.h>
using namespace std;
const int MAX_N = 2005;  // 常量名使用大写+下划线分隔[1,6](@ref)
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int test_count;  // 描述性变量名[1](@ref)
    cin >> test_count;

    while (test_count--) {
        int n;
        cin >> n;
        vector<int> permutation(n + 1);  // 描述性变量名[1](@ref)
        vector<int> position_map(n + 1);  // 描述性变量名[1](@ref)

        for (int i = 1; i <= n; ++i) {  // 统一前置自增[5](@ref)
            cin >> permutation[i];
            position_map[permutation[i]] = i;
        }

        long long total_answer = 0;  // 描述性变量名[1](@ref)

        // 主计算逻辑
        for (int current = 1; current <= n; ++current) {  // 描述性变量名[1](@ref)
            int current_pos = position_map[current];
            vector<int> value_arr(n + 1, 0);  // 初始化提高可读性[3](@ref)

            // 创建数值映射数组
            for (int i = 1; i <= n; ++i) {
                if (permutation[i] < current) {
                    value_arr[i] = -1;
                } else if (permutation[i] > current) {
                    value_arr[i] = 1;
                }
                // 默认0无需else
            }

            // 计算前缀和
            vector<int> prefix_sum(n + 1);
            prefix_sum[0] = 0;
            for (int i = 1; i <= n; ++i) {
                prefix_sum[i] = prefix_sum[i - 1] + value_arr[i];
            }

            // 初始化左右部分统计
            const int offset = n;
            const int buffer_size = 2 * n + 1;  // 常量描述[1](@ref)
            vector<long long> left_odd_sum(buffer_size, 0);
            vector<long long> left_even_sum(buffer_size, 0);

            // 处理左半部分
            for (int k = 0; k < current_pos; ++k) {
                int sum_val = prefix_sum[k];
                int index = sum_val + offset;
                
                if (index < 0 || index >= buffer_size) continue;
                
                if (k % 2 == 0) {
                    left_even_sum[index] += (k + 1);
                } else {
                    left_odd_sum[index] += (k + 1);
                }
            }

            // 计算配对结果
            long long pair_sum = 0;  // 描述性变量名[1](@ref)
            for (int k = current_pos; k <= n; ++k) {
                int sum_val = prefix_sum[k];
                int index = sum_val + offset;
                
                if (index < 0 || index >= buffer_size) continue;
                
                if (k % 2 == 0) {
                    pair_sum += left_odd_sum[index] * k;
                } else {
                    pair_sum += left_even_sum[index] * k;
                }
            }
            total_answer += static_cast<long long>(current) * pair_sum;
        }
        cout << total_answer << '\n';
    }
    return 0;
}