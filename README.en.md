<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<a href="README.ja.md">日本語</a>　·　<a href="README.md">English</a></p>

# Ticket Browser

This script explores a state-driven browser workflow: recognize login status, select a session and price tier by priority, then leave order review to the user. Its purpose is to study Selenium locators, wait conditions and flow control. The default entry point performs an offline configuration check.

### Configuration before interaction

With Python 3.12:

```sh
python -m pip install -r requirements.txt
python tickets/ticket_client.py
```

The command validates session indices, price-tier indices, ticket count and URLs. `tickets/config.example.json` documents the input structure. To investigate the browser workflow yourself, copy it to `config.local.json`, provide your configuration, and run:

```sh
python tickets/ticket_client.py --config config.local.json --live
```

In `tickets/ticket_client.py`, `validate_config` checks inputs; `Concert` manages priorities, login, saved sessions, waits and selections; and `main` chooses offline or live mode. Sessions are stored as JSON and element lookup uses Selenium's `By` interface. Order review and subsequent actions are manual.

`tests/test_tickets.py` checks the example configuration, invalid indices and the manual-review boundary. Run it with `python -m unittest discover -s tests -v`.

Website selectors can change, and the current live workflow has not been verified. No ticket-purchase success rate is claimed. The original script references [Entromorgan/Autoticket](https://github.com/Entromorgan/Autoticket); see [NOTICE.md](NOTICE.md).

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
