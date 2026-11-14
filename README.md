# 选票脚本练习

这是一份历史浏览器脚本的整理记录。曾经围绕场次、票档与登录状态编写的自动化流程，如今保留下来供阅读和研究。默认入口仅检查配置，既不登录也不下单；旧选择器是否适配当前网站没有验证。源码保留原参考项目署名。

使用 Python 3.12，在虚拟环境中执行 `python -m pip install -r requirements.txt`。验证命令：`python -m unittest discover -s tests -v`。

历史 Selenium 浏览器脚本，原说明注明参考：
https://github.com/Entromorgan/Autoticket

默认只执行离线配置检查，不启动浏览器、不登录、不发送订单：

```sh
python tickets/ticket_client.py
```

若需自行研究浏览器流程，复制 `config.example.json` 为 `config.local.json`，填入自己的配置后指定 `--config` 和 `--live`。私人配置和 `cookies.json` 已加入忽略规则。配置示例中的昵称与项目编号均为虚构占位符。

已将旧 Selenium 调用改为 `By` 接口，替换 pickle 会话文件并去掉自动提交订单。选票完成后由用户手动核对订单和支付。没有在真实账号或售票页面验证过，不保证当前网站选择器仍然有效，也不作抢票成功率承诺。
