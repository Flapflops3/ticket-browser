<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<a href="README.ja.md">日本語</a>　·　<strong>English</strong> <a href="README.en.md">(extended notes)</a></p>

![Ticket Browser · A ticket checking its watch](.github/cover.png)

**Ticket Browser** is a Selenium exercise in explicit waits. Check the configuration offline, then follow the steps from a login check to session and price selection. A person reviews the order

## Configuration before interaction

Use Python 3.12

```sh
python -m pip install -r requirements.txt
python tickets/ticket_client.py
```

The command validates session indices, price-tier indices, ticket count and URLs. `tickets/config.example.json` documents the input structure. To investigate the browser workflow yourself, copy it to `config.local.json`, provide your configuration, and run:

```sh
python tickets/ticket_client.py --config config.local.json --live
```

In `tickets/ticket_client.py`, `validate_config` checks inputs; `Concert` manages priorities, login, saved sessions, waits and selections; and `main` chooses offline or live mode. Sessions are stored as JSON and element lookup uses Selenium's `By` interface. Order review and subsequent actions are manual

`tests/test_tickets.py` checks the example configuration, invalid indices and the manual-review boundary. Run it with `python -m unittest discover -s tests -v`

Website selectors can change, and the current live workflow has not been verified. No ticket-purchase success rate is claimed. The original script references [Entromorgan/Autoticket](https://github.com/Entromorgan/Autoticket). See [NOTICE.md](NOTICE.md)

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
