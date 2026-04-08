# 导入所需模块
import csv  # 用于读写CSV文件
import datetime  # 处理日期和时间
import smtplib  # 发送邮件
from email.mime.text import MIMEText  # 构建邮件内容
from email.header import Header  # 邮件头信息
import itchat  # 微信个人号接口
import os  # 操作系统功能
import time  # 时间相关功能
import platform  # 获取操作系统信息
import requests  # HTTP请求库

# 配置信息
CONTACTS_FILE = 'contacts.csv'  # 联系人数据文件
EMAIL_CONFIG = {  # 邮件服务器配置
    'smtp_server': 'smtp.qq.com',  # SMTP服务器地址
    'smtp_port': 465,  # SMTP端口
    'use_ssl': True,  # 使用SSL加密
    'sender_email': '1339235171@qq.com',  # 自己的邮箱
    'sender_password': 'hxkdtmvhqsyzjgid'  # 授权码
}

# 生日祝福模板
BIRTHDAY_TEMPLATES = {  # 不同关系的祝福语模板
    'stranger': '亲爱的{name}，祝你今天生日快乐！愿你每天都如今天这般开心快乐！',
    'family': '亲爱的{name}，生日快乐！愿{name}你今后每一天都如今天这般开心快乐！',
    'friend': '嘿，朋友！祝你生日快乐呀！',
    'colleague': '尊敬的{name}，祝您今天生日快乐，愿您今后工作顺利！'
}

class BirthdayAssistant:  # 生日祝福助手主类
    def __init__(self):  # 初始化方法
        self.contacts = self.load_contacts()  # 加载联系人
        self.wechat_logged_in = False  # 微信登录状态标记
        
    def load_contacts(self):  # 加载联系人信息
        """从CSV文件加载联系人信息"""
        contacts = []  # 联系人列表
        try:
            with open(CONTACTS_FILE, 'r', encoding='utf-8') as f:  # 打开CSV文件
                reader = csv.DictReader(f)  # 创建字典读取器
                for row in reader:  # 阅读每一行
                    contacts.append({  # 添加联系人信息到列表
                        'name': row['name'],  # 联系人姓名
                        'birthday': row['birthday'],  # 联系人生日
                        'email': row.get('email', ''),  # 联系人邮箱
                        'wechat': row.get('wechat', ''),  # 联系人微信
                        'relationship': row.get('relationship', 'default')  # 与联系人的关系
                    })
            print(f'成功加载{len(contacts)}个联系人')  # 打印加载结果
            return contacts
        except FileNotFoundError:  # 若文件不存在
            print(f'联系人文件{CONTACTS_FILE}不存在，将创建新文件')  # 提示文件不存在信息
            self.create_contacts_file()  # 创建新文件
            return []  # 返回空列表
        
    def create_contacts_file(self):  # 创建联系人文件
        """创建联系人CSV文件"""
        with open(CONTACTS_FILE, 'w', encoding='utf-8', newline='') as f:  # 创建文件
            writer = csv.DictWriter(f, fieldnames=['name', 'birthday', 'email', 'wechat', 'relationship'])  # 定义列名
            writer.writeheader()  # 写入表头
            # 添加示例联系人
            writer.writerow({  # 写入示例数据
                'name': '张三',
                'birthday': '1990-05-20',
                'email': 'zhangsan@example.com',
                'wechat': 'zhangsan_wechat',
                'relationship': 'friend'
            })
        
    def get_todays_birthdays(self):  # 获取今日生日联系人信息
        """获取今天过生日的联系人"""
        today = datetime.date.today()  # 获取今天日期
        today_month_day = (today.month, today.day)  # 提取月日
        
        birthdays = []  # 今日生日列表
        for contact in self.contacts:  # 阅读所有联系人
            try:
                birthday_date = datetime.datetime.strptime(contact['birthday'], '%Y-%m-%d').date()  # 转换生日日期
                contact_month_day = (birthday_date.month, birthday_date.day)  # 提取联系人生日日期
                
                if contact_month_day == today_month_day:  # 判断是否是今天生日
                    birthdays.append(contact)  # 添加到列表
            except ValueError:  # 日期格式错误
                print(f'联系人{contact["name"]}的生日格式不正确')  # 错误提示
        
        return birthdays  # 返回今日生日列表
        
    def generate_birthday_message(self, contact):  # 生成祝福消息
        """生成个性化生日祝福"""
        template = BIRTHDAY_TEMPLATES.get(contact['relationship'], BIRTHDAY_TEMPLATES['default'])  # 选择模板
        return template.format(name=contact['name'])  # 格式化消息
        
    def send_email(self, to_email, subject, message):  # 发送邮件
        """发送邮件祝福"""
        msg = MIMEText(message, 'plain', 'utf-8')  # 创建邮件内容
        msg['From'] = Header(EMAIL_CONFIG['sender_email'])  # 发件人
        msg['To'] = Header(to_email)  # 收件人
        msg['Subject'] = Header(subject, 'utf-8')  # 邮件主题
        
        try:
            if EMAIL_CONFIG.get('use_ssl', False):  # 使用SSL
                server = smtplib.SMTP_SSL(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port'])  # 创建SSL连接
            else:
                server = smtplib.SMTP(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port'])  # 创建普通连接
                server.starttls()  # 启用TLS加密
            server.login(EMAIL_CONFIG['sender_email'], EMAIL_CONFIG['sender_password'])  # 登录邮箱
            server.sendmail(EMAIL_CONFIG['sender_email'], to_email, msg.as_string())  # 发送邮件
            server.quit()  # 关闭连接
            print(f'邮件已发送至{to_email}')  # 发送成功提示
            return True
        except smtplib.SMTPAuthenticationError:  # 认证失败
            print(f'邮件发送失败: 邮箱认证失败，请检查邮箱账号和密码是否正确。注意：QQ邮箱需使用授权码而非登录密码。')
            return False
        except smtplib.SMTPConnectError:  # 连接失败
            print(f'邮件发送失败: 无法连接到SMTP服务器，请检查服务器地址和端口是否正确。QQ邮箱SMTP服务器: smtp.qq.com, 端口: 587')
            return False
        except smtplib.SMTPException as e:  # SMTP异常
            print(f'邮件发送失败: SMTP协议错误 - {str(e)}。请确保已开启SMTP服务并使用正确的授权码。')
            return False
        except Exception as e:  # 其他异常
            print(f'邮件发送失败: 其他错误 - {str(e)}')
            return False
        
    def login_wechat(self):  # 登录微信
        """登录微信（解决超时问题）"""
        try:
            # 清除旧的登录状态
            self.wechat_logged_in = False
            
            # 检查网络连接
            if not self.check_internet_connection():  # 检查网络
                print("网络连接不可用，无法登录微信")
                return False
            
            # 检查是否已有登录状态
            status_file = 'itchat.pkl'  # 登录状态文件
            if os.path.exists(status_file):  # 存在状态文件
                print("检测到已有微信登录状态，尝试恢复...")
                try:
                    # 尝试恢复登录状态
                    itchat.auto_login(hotReload=True, enableCmdQR=2, statusStorageDir=status_file)  # 热登录
                    
                    # 检查登录状态
                    if itchat.get_friends():  # 获取好友列表
                        print("微信登录状态恢复成功")
                        self.wechat_logged_in = True
                        return True
                    else:
                        print("登录状态已过期，需要重新登录")
                        os.remove(status_file)  # 删除过期状态文件
                except Exception as e:  # 恢复失败
                    print(f"恢复登录状态失败: {e}")
                    if os.path.exists(status_file):
                        os.remove(status_file)  # 删除无效状态文件
            
            # 需要全新登录
            print("开始微信登录流程...")
            
            # 设置二维码显示方式
            qr_display = 2  # 默认使用字符二维码
            if platform.system() == "Windows":  # Windows系统
                qr_display = True  # 使用图片二维码
            
            # 执行登录
            itchat.auto_login(  # 微信登录
                hotReload=True,  # 启用热登录
                enableCmdQR=2,  # 二维码显示方式
                statusStorageDir='wx.pkl',  # 状态存储文件
            )
            
            # 检查登录是否成功
            time.sleep(3)  # 等待登录完成
            if itchat.get_friends():  # 获取好友列表
                print("微信登录成功")
                self.wechat_logged_in = True
                return True
            else:
                print("微信登录失败")
                return False
        except Exception as e:  # 登录异常
            print(f'微信登录失败: {str(e)}')
            return False
    
    def check_internet_connection(self):  # 检查网络连接
        """检查网络连接是否正常"""
        try:
            # 尝试连接微信服务器
            response = requests.get("https://wx.qq.com", timeout=5)  # 测试连接
            return response.status_code == 200  # 返回连接状态
        except:
            return False  # 连接失败
        
    def send_wechat_message(self, wechat_name, message):  # 发送微信消息
        """发送微信祝福（修复版）"""
        try:
            # 确保微信已登录
            if not self.wechat_logged_in:  # 未登录状态
                if not self.login_wechat():  # 尝试登录
                    print("无法登录微信，消息发送失败")
                    return False
            
            # 改进用户查找逻辑（多维度匹配）
            friends = []  # 匹配结果列表
            
            # 1. 优先通过微信号(UserName)精确匹配
            friends = itchat.search_friends(userName=wechat_name)  # 微信号搜索
            print(f'微信号搜索结果: {friends}')
            
            # 2. 通过备注名(RemarkName)匹配
            if not friends:  # 无结果时
                friends = itchat.search_friends(remarkName=wechat_name)  # 备注名搜索
                print(f'备注名搜索结果: {friends}')
            
            # 3. 通过昵称(NickName)匹配
            if not friends:  # 无结果时
                friends = itchat.search_friends(nickName=wechat_name)  # 昵称搜索
                print(f'昵称搜索结果: {friends}')
            
            # 4. 通过昵称模糊匹配
            if not friends:  # 无结果时
                all_friends = itchat.get_friends(update=True)  # 获取所有好友
                friends = [f for f in all_friends if wechat_name in f.get('NickName', '')]  # 模糊匹配
                print(f'模糊匹配结果: {friends}')

            if friends:  # 找到匹配结果
                # 选择第一个匹配的联系人
                friend = friends[0]  # 取第一个结果
                itchat.send(message, toUserName=friend['UserName'])  # 发送消息
                print(f'微信消息已发送给: {friend.get("RemarkName") or friend.get("NickName")}')  # 发送确认
                return True
            else:
                print(f'未找到微信用户[{wechat_name}]，请检查联系人信息')  # 未找到提示
                return False
        except Exception as e:  # 发送异常
            print(f'微信消息发送失败: {str(e)}')
            return False
        
    def send_birthday_greetings(self):  # 发送生日祝福
        """发送今日生日祝福"""
        today_birthdays = self.get_todays_birthdays()  # 获取今日生日名单
        
        if not today_birthdays:  # 无人过生日
            print('今天没有人生日')
            return
        
        print(f'发现{len(today_birthdays)}个今天过生日的联系人:')  # 生日人数
        for contact in today_birthdays:  # 浏览生日联系人
            print(f'- 处理联系人: {contact["name"]}')  # 当前处理联系人
            message = self.generate_birthday_message(contact)  # 生成祝福语
               
            # 发送邮件
            if contact['email']:  # 有邮箱时
                print(f'准备发送邮件给{contact["name"]}，邮箱地址：{contact["email"]}')
                self.send_email(contact['email'], '生日祝福', message)  # 发送邮件
            else:
                print(f'联系人{contact["name"]}的邮箱地址为空，跳过发送邮件')  # 无邮箱提示
            
            # 发送微信
            if contact['wechat']:  # 有微信时
                print(f'准备发送微信消息给{contact["name"]}，微信标识：{contact["wechat"]}')
                self.send_wechat_message(contact['wechat'], message)  # 发送微信
        
if __name__ == '__main__':  # 主程序入口
    assistant = BirthdayAssistant()  # 创建助手实例
    assistant.send_birthday_greetings()  # 发送生日祝福

# 使用说明:
# 1. 安装所需依赖: pip install itchat requests
# 2. 配置EMAIL_CONFIG中的邮箱信息
# 3. 运行程序，首次使用微信功能需要扫描二维码登录
# 4. 联系人信息存储在contacts.csv文件中，可以手动编辑添加更多联系人（完）