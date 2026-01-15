import time

def greedy_knapsack(C, w, v):
    n = len(w)
    if n == 0 or C <= 0:
        return 0.0
    
    item_list = []
    for i in range(n):
        if w[i] <= 0:
            continue
        unit_value = v[i] / w[i]
        item_list.append( (-unit_value, w[i], v[i]) )
    
    item_list.sort()
    
    max_value = 0.0
    remain_C = C
    
    for item in item_list:
        unit_val = -item[0]
        weight = item[1]
        value = item[2]
        
        if remain_C <= 0:
            break
        
        if weight <= remain_C:
            max_value += value
            remain_C -= weight
        else:
            ratio = remain_C / weight
            max_value += ratio * value
            remain_C = 0
    
    return max_value

def dp_01_knapsack_2d(C, w, v):
    n = len(w)
    if n == 0 or C <= 0:
        return 0
    
    dp = [[0 for _ in range(C + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        cur_w = w[i-1]
        cur_v = v[i-1]
        for j in range(1, C + 1):
            if cur_w > j:
                dp[i][j] = dp[i-1][j]
            else:
                no_load = dp[i-1][j]
                load = dp[i-1][j - cur_w] + cur_v
                dp[i][j] = max(no_load, load)
    
    return dp[n][C]

def dp_01_knapsack_1d(C, w, v):
    n = len(w)
    if n == 0 or C <= 0:
        return 0
    
    dp = [0 for _ in range(C + 1)]
    
    for i in range(n):
        cur_w = w[i]
        cur_v = v[i]
        for j in range(C, cur_w - 1, -1):
            dp[j] = max(dp[j], dp[j - cur_w] + cur_v)
    
    return dp[C]

if __name__ == "__main__":
    test_cases = [
        {"type": "partial", "C": 10, "w": [2,3,5], "v": [10,15,20], "desc": "部分背包-全部装入"},
        {"type": "partial", "C": 8, "w": [2,3,5], "v": [10,15,20], "desc": "部分背包-部分装入"},
        {"type": "01", "C": 10, "w": [2,3,5], "v": [10,15,20], "desc": "0-1背包-全部装入"},
        {"type": "01", "C": 8, "w": [2,3,5], "v": [10,15,20], "desc": "0-1背包-选择装入"},
        {"type": "both", "C": 1000, "w": [i+1 for i in range(100)], "v": [i*2 for i in range(100)], "desc": "大规模数据测试"}
    ]
    
    for idx, case in enumerate(test_cases, 1):
        print(f"===== 测试用例{idx}：{case['desc']} =====")
        C = case["C"]
        w = case["w"]
        v = case["v"]
        
        if case["type"] == "partial" or case["type"] == "both":
            start_time = time.time()
            greedy_result = greedy_knapsack(C, w, v)
            greedy_time = (time.time() - start_time) * 1000
            print(f"贪婪算法（部分背包）结果：{greedy_result:.2f}，运行时间：{greedy_time:.4f} ms")
        
        if case["type"] == "01" or case["type"] == "both":
            start_time = time.time()
            dp_2d_result = dp_01_knapsack_2d(C, w, v)
            dp_2d_time = (time.time() - start_time) * 1000
            print(f"动态规划（二维数组）结果：{dp_2d_result}，运行时间：{dp_2d_time:.4f} ms")
            
            start_time = time.time()
            dp_1d_result = dp_01_knapsack_1d(C, w, v)
            dp_1d_time = (time.time() - start_time) * 1000
            print(f"动态规划（一维数组）结果：{dp_1d_result}，运行时间：{dp_1d_time:.4f} ms")
        
        print("-" * 50 + "\n")
