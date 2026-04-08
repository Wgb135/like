# 智能生日祝福小助手

一个基于Python的自动化生日祝福程序，能够识别当天过生日的联系人，并通过邮件和微信发送个性化祝福。

## 功能特点
- 自动从CSV文件读取联系人信息
- 识别当天过生日的联系人
- 根据不同关系类型发送个性化祝福
- 支持邮件和微信两种发送渠道
- 简单易用的配置界面

## 安装步骤

### 1. 克隆或下载项目

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置邮箱
编辑`智能生日祝福小助手.py`文件，修改以下邮箱配置：
```python
EMAIL_CONFIG = {
    'smtp_server': 'smtp.qq.com',    # SMTP服务器地址
    'smtp_port': 465,                # SMTP服务器端口
    'sender_email': '你的QQ邮箱@qq.com',  # 发件人邮箱
    'sender_password': '你的授权码',    # 邮箱授权码（非登录密码）
    'use_ssl': True                  # 是否使用SSL加密连接
}
```

**获取QQ邮箱授权码方法**：
1. 登录QQ邮箱
2. 进入设置 > 账户
3. 开启SMTP服务
4. 生成授权码

### 4. 添加联系人
编辑`contacts.csv`文件，添加联系人信息，格式如下：
```csv
name,birthday,email,wechat,relationship
张三,1990-05-20,zhangsan@example.com,zhangsan_wechat,friend
李四,1985-10-15,lisi@example.com,lisi_wechat,colleague
```

字段说明：
- name: 联系人姓名
- birthday: 生日日期（格式：YYYY-MM-DD）
- email: 邮箱地址
- wechat: 微信昵称或备注
- relationship: 关系类型（family/friend/colleague/default）

## 使用方法

### 直接运行
```bash
python 智能生日祝福小助手.py
```

### 定时运行
可以设置Windows任务计划或Linux cron任务，实现每天自动运行

## 注意事项
1. 首次运行微信功能时，需要扫描二维码登录
2. 确保联系人的生日格式正确（YYYY-MM-DD）
3. 邮箱授权码不是登录密码，需要单独申请
4. 程序会自动创建contacts.csv文件（如果不存在）

## 自定义祝福模板
可以在代码中修改BIRTHDAY_TEMPLATES字典来自定义祝福内容：
```python
BIRTHDAY_TEMPLATES = {
    'family': '{name}，今天是你的生日，家人祝你生日快乐，身体健康，万事如意！',
    'friend': '嗨，{name}！生日快乐！愿你每天都开开心心，友谊长存！',
    'colleague': '{name}同事，生日快乐！祝您工作顺利，事业有成！',
    'default': '{name}，生日快乐！愿今天充满快乐与惊喜！'
}
```