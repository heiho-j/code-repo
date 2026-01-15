
caesar_plaincode = input("请输入明文: ")
for p in caesar_plaincode:
    if 'a' <= p <= 'z':  # 判断小写字母
        base = ord('a')
        print(chr(base + (ord(p) - base + 3) % 26), end='')
    elif 'A' <= p <= 'Z':  # 判断大写字母
        base = ord('A')
        print(chr(base + (ord(p) - base + 3) % 26), end='')
    else:  # 非字母直接输出
        print(p, end='')


# 自定义异常类：密码错误异常
class PasswordError(Exception):
    """密码错误次数超过限制时引发的异常"""
    def __init__(self, message="密码输入错误次数超过限制"):
        self.message = message
        super().__init__(self.message)

# 模拟密码验证系统
def check_password():
    # 正确密码
    correct_password = "python123"
    
    # 最大尝试次数
    max_attempts = 3
    
    # 尝试计数器
    attempts = 0
    
    while attempts < max_attempts:
        try:
            # 获取用户输入
            user_input = input(f"请输入密码（第 {attempts + 1}/{max_attempts} 次尝试）: ")
            
            # 验证密码
            if user_input == correct_password:
                return True
            else:
                attempts += 1
                print("密码错误，请重新输入！")
        except KeyboardInterrupt:
            print("\n操作已取消")
            return False
    
    # 如果三次尝试都失败，抛出异常
    raise PasswordError()

# 主程序
if __name__ == "__main__":
    try:
        if check_password():
            print("密码正确，欢迎进入系统！")
    except PasswordError as e:
        print("密码错误！系统已锁定，请稍后再试。")
       


def check_divisibility(n):
    # 创建一个可能除数的列表
    divisors = [3, 5, 7, 13]
    # 记录能被哪些数整除
    divisible_by = []
    
    # 检查每个除数
    for d in divisors:
        if n % d == 0:
            divisible_by.append(d)
    
    return divisible_by

# 主程序
while True:
    try:
        # 获取用户输入
        num = int(input("请输入一个整数（输入0退出）: "))
        
        if num == 0:
            print("程序已退出")
            break
            
        # 调用检查函数
        result = check_divisibility(num)
        
        if len(result) > 0:
            # 格式化输出能被哪些数整除
            divisors_str = "、".join(str(x) for x in result)
            print(f"{num} 能被 {divisors_str} 整除")
            
            # 列出整除结果
            print("整除结果：")
            for d in result:
                print(f"  {num} ÷ {d} = {num // d}")
        else:
            print(f"{num} 不能被 3、5、7 或 13 整除")
        
        print("-" * 40)  # 分隔线
    
    except ValueError:
        print("输入错误，请输入有效整数！")
    except Exception as e:
        print(f"发生错误: {e}")


def expand_ipv6(ipv6):
    # 处理双冒号缩写（::）
    if "::" in ipv6:
        parts = ipv6.split("::")
        left = parts[0].split(":") if parts[0] else []
        right = parts[1].split(":") if parts[1] else []
        zeros = ["0000"] * (8 - len(left) - len(right))
        segments = left + zeros + right
    else:
        segments = ipv6.split(":")
    
    # 确保每组4字符（补全前导0）
    return [segment.zfill(4) for segment in segments]

def hex_segment_to_bin(hex_segment):
    """将4字符十六进制段转换为16位二进制"""
    # 将十六进制字符串转换为整数
    num = int(hex_segment, 16)
    # 转换为二进制并移除前导的'0b'
    bin_str = bin(num)[2:]
    # 补齐前导0到16位
    return bin_str.zfill(16)

def ipv6_to_binary():
    """主函数：将IPv6地址转换为二进制格式"""
    ipv6 = input("请输入IPv6地址: ")
    
    # 处理特殊字符
    if ipv6.lower() == "exit":
        return
    
    # 展开和规范化地址
    segments = expand_ipv6(ipv6)
    
    # 验证地址长度
    if len(segments) != 8:
        print(f"错误: 无效的IPv6地址 - 应有8组，实际有{len(segments)}组")
        return
    
    # 转换为二进制
    binary_segments = []
    for segment in segments:
        binary_segment = hex_segment_to_bin(segment)
        binary_segments.append(binary_segment)
    
    # 以每16位一组输出
    print("二进制形式: " + " ".join(binary_segments))

if __name__ == "__main__":
    print("IPv6地址转二进制（输入exit退出）")
    while True:
        try:
            ipv6_to_binary()
        except ValueError:
            print("错误：无效的IPv6格式！请重新输入。")
        except Exception as e:
            print(f"发生错误: {e}")

import time

# 定义计时装饰器
def CalTime(func):
    """计算函数执行时间的装饰器"""
    def wrapper(*args,**kwargs):
        # 记录开始时间
        start_time = time.perf_counter()
        
        # 执行被装饰的函数
        result = func(*args,**kwargs)
        
        # 记录结束时间
        end_time = time.perf_counter()
        
        # 计算耗时（毫秒）
        elapsed_time = (end_time - start_time) * 1000  # 转换为毫秒
        
        # 输出耗时信息
        print(f"函数 {func.__name__}() 执行时间: {elapsed_time:.4f} ms")
        return result
    
    return wrapper

# 使用示例
if __name__ == "__main__":
    # 测试装饰器
    @CalTime
    def test_function(n):
        """测试函数：计算1到n的和"""
        s = 0
        for i in range(1, n+1):
            s += i
        return s
    
    # 测试一个计算密集的函数
    @CalTime
    def prime_numbers(n):
        """返回小于n的所有质数"""
        primes = []
        for num in range(2, n):
            # 检查是否为质数
            for i in range(2, int(num**0.5)+1):
                if num % i == 0:
                    break
            else:
                primes.append(num)
        return primes
    
    # 测试装饰器效果
    print("测试1: 计算1到1000000的和")
    result = test_function(1000000)
    print(f"结果: {result}\n")
    
    print("测试2: 查找小于10000的质数")
    primes = prime_numbers(10000)
    print(f"找到 {len(primes)} 个质数\n")
    
    # 使用装饰器但不需要返回值的场景
    @CalTime
    def delayed_print(message, delay=0.1):
        """延时打印消息"""
        time.sleep(delay)
        print(message)
    
    print("测试3: 延时打印")
    delayed_print("你好，世界!")