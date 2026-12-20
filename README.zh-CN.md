<p align="center"><strong>简体中文</strong>　·　<a href="README.ja.md">日本語</a>　·　<a href="README.md">English</a></p>

# Ticket Browser

这个脚本围绕“页面状态变化后，下一步该做什么”展开：识别登录状态，按优先级选择场次和票档，再把订单核对交给用户。它用于学习 Selenium 元素定位、等待条件和流程控制；当前默认入口是离线配置检查。

### 先看配置，再看浏览器

Python 3.12 下执行：

```sh
python -m pip install -r requirements.txt
python tickets/ticket_client.py
```

命令会读取示例配置并检查场次、票档序号、票数和网址。`tickets/config.example.json` 展示字段格式。若需自行研究浏览器流程，可复制为 `config.local.json`，填写配置后运行：

```sh
python tickets/ticket_client.py --config config.local.json --live
```

`tickets/ticket_client.py` 中，`validate_config` 负责输入检查；`Concert` 保存场次和票价优先级，处理登录、会话载入、页面等待及选票；`main` 决定执行离线检查还是打开浏览器。会话使用 JSON 文件保存，定位调用使用 Selenium 的 `By` 接口。到达订单核对阶段后，后续操作由用户手动完成。

`tests/test_tickets.py` 验证配置示例、非法序号和手动核对边界。运行 `python -m unittest discover -s tests -v` 即可执行离线测试。

网站选择器具有时效性，当前线上流程未验证。这个项目不承诺购票成功率。原脚本参考 [Entromorgan/Autoticket](https://github.com/Entromorgan/Autoticket)，来源信息见 [NOTICE.md](NOTICE.md)。

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
