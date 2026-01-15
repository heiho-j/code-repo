#1
import math

class Circle:
    def __init__(self, radius=1.0):
        self.radius = radius
    
    def set_radius(self, new_radius):
        self.radius = new_radius
    
    def show_radius(self):
        print(f"当前圆的半径: {self.radius}")
    
    def calculate_area(self):
        return math.pi * self.radius ** 2

class Cylinder(Circle):
    def __init__(self, radius=1.0, height=1.0):
        super().__init__(radius)
        self.height = height
    
    def set_height(self, new_height):
        self.height = new_height
    
    def set_radius_and_height(self, new_radius, new_height):
        self.set_radius(new_radius)
        self.height = new_height
    
    def show_dimensions(self):
        print(f"圆柱体尺寸 - 半径: {self.radius}, 高度: {self.height}")
    
    def calculate_volume(self):
        return self.calculate_area() * self.height

if __name__ == "__main__":
    print("=== 圆类操作 ===")
    circle1 = Circle(5.0)
    circle1.show_radius()
    print(f"圆面积: {circle1.calculate_area():.2f}")
    
    circle1.set_radius(7.5)
    circle1.show_radius()
    print(f"修改后的圆面积: {circle1.calculate_area():.2f}")
    
    print("\n=== 圆柱体类操作 ===")
    cylinder1 = Cylinder(3.0, 10.0)
    cylinder1.show_dimensions()
    print(f"圆柱体体积: {cylinder1.calculate_volume():.2f}")
    
    cylinder1.set_radius_and_height(4.0, 15.0)
    cylinder1.show_dimensions()
    print(f"修改后的圆柱体体积: {cylinder1.calculate_volume():.2f}")





#2

import socket
import threading

def receive_messages(sock):
    """接收消息的线程函数"""
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            if not data:
                print("客户端断开连接")
                break
            print(f"\n收到来自 {addr} 的消息: {data.decode('utf-8')}")
            print("> ", end="", flush=True)  # 保持输入提示符
        except ConnectionResetError:
            print("客户端异常断开")
            break

def start_server(host='0.0.0.0', port=5005):
    """启动UDP服务器"""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))
    print(f"服务器已启动，监听 {host}:{port}...")
    
    # 获取客户端地址（UDP是无连接的，需要先接收一个消息才能知道客户端地址）
    print("等待客户端连接...")
    _, client_addr = server_socket.recvfrom(1024)
    print(f"客户端已连接: {client_addr}")
    
    # 启动接收消息线程
    recv_thread = threading.Thread(target=receive_messages, args=(server_socket,))
    recv_thread.daemon = True
    recv_thread.start()
    
    try:
        while True:
            message = input("> ")
            if not message:
                continue
            if message.lower() == 'exit':
                break
            server_socket.sendto(message.encode('utf-8'), client_addr)
    except KeyboardInterrupt:
        print("\n服务器正在关闭...")
    finally:
        server_socket.close()
        print("服务器已关闭")

if __name__ == "__main__":
    start_server()

###################################################


import socket
import threading

def receive_messages(sock, server_addr):
    """接收消息的线程函数"""
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            if addr != server_addr:  # 只接受来自服务器的消息
                continue
            if not data:
                print("服务器断开连接")
                break
            print(f"\n收到来自服务器的消息: {data.decode('utf-8')}")
            print("> ", end="", flush=True)  # 保持输入提示符
        except ConnectionResetError:
            print("服务器异常断开")
            break

def start_client(server_host='127.0.0.1', server_port=5005):
    """启动UDP客户端"""
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_addr = (server_host, server_port)
    
    # 发送初始消息以建立"连接"（UDP是无连接的，这只是让服务器知道客户端地址）
    client_socket.sendto(b"CONNECT", server_addr)
    print(f"已连接到服务器 {server_host}:{server_port}...")
    
    # 启动接收消息线程
    recv_thread = threading.Thread(target=receive_messages, args=(client_socket, server_addr))
    recv_thread.daemon = True
    recv_thread.start()
    
    try:
        while True:
            message = input("> ")
            if not message:
                continue
            if message.lower() == 'exit':
                break
            client_socket.sendto(message.encode('utf-8'), server_addr)
    except KeyboardInterrupt:
        print("\n客户端正在关闭...")
    finally:
        client_socket.close()
        print("客户端已关闭")

if __name__ == "__main__":
    start_client()



#3

import socket
import threading

def handle_client(connection, client_address):
    """
    处理单个客户端的函数
    """
    print(f"与客户端 {client_address} 建立连接")
    
    # 给客户端发送欢迎消息
    welcome_message = "欢迎连接到TCP服务器！请输入消息 (输入 'bye' 结束对话): "
    connection.send(welcome_message.encode('utf-8'))
    
    while True:
        try:
            # 接收来自客户端的消息
            client_message = connection.recv(1024).decode('utf-8')
            
            # 检查客户端是否想结束对话
            if client_message.lower() == 'bye':
                print(f"客户端 {client_address} 请求断开连接")
                break
            
            # 打印客户端消息
            print(f"来自 {client_address} 的消息: {client_message}")
            
            # 生成回复消息
            if "你好" in client_message:
                reply = "你好！有什么我可以帮助您的？"
            elif "名字" in client_message:
                reply = "我是Python TCP服务器"
            elif "时间" in client_message:
                from datetime import datetime
                reply = f"当前时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            else:
                reply = f"已收到您的消息: '{client_message}'. 还有别的事吗？"
                
            # 发送回复给客户端
            connection.send(reply.encode('utf-8'))
            
        except Exception as e:
            print(f"处理客户端 {client_address} 时发生错误: {e}")
            break
    
    # 关闭客户端连接
    print(f"关闭与 {client_address} 的连接")
    connection.close()

def start_server(host='127.0.0.1', port=12345):
    """
    启动TCP服务器的函数
    """
    # 创建TCP套接字
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 允许地址重用
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # 绑定服务器地址和端口
        server_socket.bind((host, port))
        print(f"服务器启动在 {host}:{port}...")
        
        # 开始监听连接（最多允许5个等待连接）
        server_socket.listen(5)
        print("等待客户端连接...")
        print("输入 'exit' 可以关闭服务器")
        
        # 创建一个线程来监控服务器关闭命令
        def server_control():
            while True:
                cmd = input()
                if cmd.lower() == 'exit':
                    print("收到关闭指令，正在关闭服务器...")
                    server_socket.close()
                    break
        
        # 启动服务器控制线程
        control_thread = threading.Thread(target=server_control, daemon=True)
        control_thread.start()
        
        while True:
            try:
                # 接受客户端连接
                connection, client_address = server_socket.accept()
                print(f"收到来自 {client_address} 的连接请求")
                
                # 为每个客户端创建新线程
                client_thread = threading.Thread(target=handle_client, args=(connection, client_address))
                client_thread.daemon = True
                client_thread.start()
                
            except OSError:
                # 服务器套接字关闭时的异常
                print("服务器已关闭")
                break
    
    except Exception as e:
        print(f"服务器启动失败: {e}")
    finally:
        server_socket.close()
        print("服务器已完全关闭")

# 主程序入口
if __name__ == "__main__":
    # 可以修改这里的IP和端口
    start_server(host='0.0.0.0', port=12345)


    import socket
import threading

def receive_messages(connection):
    """
    接收服务器消息的函数
    """
    while True:
        try:
            # 接收服务器消息
            server_message = connection.recv(1024).decode('utf-8')
            if not server_message:
                # 没有收到消息说明连接已关闭
                print("\n服务器连接已关闭")
                return
            
            print(f"\n[服务器]: {server_message}")
            print("\n输入消息 (或输入 'bye' 退出): ", end='')
            
        except Exception as e:
            print(f"\n接收消息出错: {e}")
            return

def start_client(server_ip='127.0.0.1', server_port=12345):
    """
    启动TCP客户端的函数
    """
    try:
        # 创建TCP套接字
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # 连接到服务器
        print(f"尝试连接到服务器 {server_ip}:{server_port}...")
        client_socket.connect((server_ip, server_port))
        print("连接成功!")
        
        # 启动接收消息的线程
        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
        receive_thread.daemon = True
        receive_thread.start()
        
        print("\n输入消息 (或输入 'bye' 退出): ", end='')
        
        while True:
            try:
                # 获取用户输入
                user_input = input()
                
                # 发送消息给服务器
                client_socket.send(user_input.encode('utf-8'))
                
                # 检查用户是否想结束对话
                if user_input.lower() == 'bye':
                    print("正在关闭客户端连接...")
                    break
                    
            except Exception as e:
                print(f"\n发送消息出错: {e}")
                break
    
    except Exception as e:
        print(f"连接失败: {e}")
    finally:
        client_socket.close()
        print("客户端已关闭")

# 主程序入口
if __name__ == "__main__":
    print("==== TCP客户端程序 ====")
    print("提示: 输入 'bye' 退出程序")
    
    # 获取服务器IP地址
    server_ip = input("请输入服务器IP地址 (默认 127.0.0.1): ") or '127.0.0.1'
    server_port = int(input("请输入服务器端口号 (默认 12345): ") or '12345')
    
    start_client(server_ip=server_ip, server_port=server_port)

#4


import urllib.request

print("网站信息获取程序")
print("这个程序可以帮助你查看一个网站的基本信息\n")

website_url = " https://www.baidu.com/index.php?tn=75144485_4_dg&ch=1 "
try:
    print("\n正在尝试连接网站...")
    with urllib.request.urlopen(website_url, timeout=5) as response:
        print("\n连接成功")
        
        final_url = response.geturl()
        print(f" 实际访问网址: {final_url}")
        status_code = response.status
        if status_code == 200:
            print(" 访问状态: 200 (成功)")
        elif status_code == 404:
            print(" 访问状态: 404 (找不到页面)")
        else:
            print(f" 访问状态: {status_code} (特殊状态码)")
        
        print("\n下面是一些基本的网站头部信息:")
        print("===============================")
        
        headers = response.headers
        
        server_type = headers.get('Server', '未知')
        print(f"• 服务器类型: {server_type}")
        
        content_type = headers.get('Content-Type', '未知')
        print(f"• 内容类型: {content_type}")
        
        content_length = headers.get('Content-Length', '未知')
        print(f"• 网页大小: {content_length} 字节")
    
        last_modified = headers.get('Last-Modified', '未知')
        print(f"• 最后修改日期: {last_modified}")
        
        if 'WWW-Authenticate' in headers:
            print("• 需要登录才能访问!")
        
        print("\n==== 获取完成! ====")
        print("恭喜你成功获取了网站的基本信息!")

except Exception as e:
    print("\n连接网站时出现问题:")
    
    if "urlopen error timed out" in str(e):
        print("连接超时了！请检查网络连接或者网址是否正确。")
    elif "Name or service not known" in str(e):
        print("这个网址好像不存在！请检查拼写是否正确。")
    elif "Forbidden" in str(e):
        print("你没有访问这个网站的权限！")
    elif "Not Found" in str(e):
        print("找不到这个网页！请确认网址是否正确。")
    else:
        print(f"发生了未知错误：{str(e)}")
    
    print("建议：")
    print("1. 检查网址格式是否正确（需要包含 http:// 或 https://）")
    print("2. 确认你连接了互联网")
    print("3. 如果使用学校/公司网络，可能有些网站被限制了访问")
    
    print("\n请再试一次!")

print("\n程序结束。感谢使用！")





#5


from bs4 import BeautifulSoup

html_content = """
<html>
  <body>
    <div class="post">
      <h2 class="title">第一篇文章</h2>
      <p class="summary">文章摘要一，简短介绍内容。</p>
      <div class="meta">
        <span class="author">作者：张三</span>
        <span class="date">2025-07-09</span>
      </div>
    </div>
    <div class="post">
      <h2 class="title">第二篇文章</h2>
      <p class="summary">文章摘要二，内容更加详细。</p>
      <div class="meta">
        <span class="author">作者：李四</span>
        <span class="date">2025-07-08</span>
      </div>
    </div>
    <div class="post">
      <h2 class="title">第三篇文章</h2>
      <p class="summary">这是第三篇文章的摘要信息。</p>
      <div class="meta">
        <span class="author">作者：王五</span>
        <span class="date">2025-07-07</span>
      </div>
    </div>
  </body>
</html>
"""

soup = BeautifulSoup(html_content, 'html.parser')
posts = soup.find_all('div', class_='post')


for i, post in enumerate(posts, 1):
    title = post.find('h2', class_='title').text.strip()
    summary = post.find('p', class_='summary').text.strip()
    author = post.find('span', class_='author').text.strip()
    date = post.find('span', class_='date').text.strip()

    print(f"文章 {i}:")
    print(f"标题: {title}")
    print(f"摘要: {summary}")
    print(f"作者: {author}")
    print(f"日期: {date}")
    print("-" * 30)  # 分隔线