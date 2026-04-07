import smtplib
from email.mime.text import MIMEText
from email.header import Header
from email.utils import formatdate, make_msgid

#发送人要是qq邮箱
# ===================== 配置 =====================
sender = "发送人邮箱号"
auth_code = "邮箱许可证"
receivers = ["接受人邮箱号"]
smtp_server = "smtp.qq.com"
smtp_port = 465
# ===================== 配置结束 =====================

# 👉 用HTML格式写邮件，模拟正常客户端发送
mail_content = """
<p>嗨，</p>
<p>这是我给你发的一封测试邮件，主要是想确认下咱们的邮箱能不能正常收发信。</p>
<p>麻烦收到后回我一下哈，谢谢啦！</p>
<p>祝好，<br>mack</p>
"""

message = MIMEText(mail_content, "html", "utf-8")  

# 标准头部
message["From"] = f"mack <{sender}>"
message["To"] = Header(",".join(receivers), "utf-8")
message["Subject"] = Header("Gork", "utf-8")

# 补全所有标准邮件头
message["Date"] = formatdate(localtime=True)
message["Message-ID"] = make_msgid()
message["Reply-To"] = sender
message["X-Mailer"] = "Microsoft Outlook 16.0"  

try:
    server = smtplib.SMTP_SSL(smtp_server, smtp_port)
    server.login(sender, auth_code)
    server.sendmail(sender, receivers, message.as_string())
    print("✅ 邮件发送成功！")
except Exception as e:
    print(f"❌ 发送失败：{e}")
finally:
    server.quit()
