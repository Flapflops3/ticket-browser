<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<strong>日本語</strong>　·　<a href="README.md">English</a></p>

![Ticket Browser · 腕時計を確かめるチケット](.github/cover.png)

**Ticket Browser** は、チケットの選択を題材に Selenium の明示的な待機を学ぶためのサンプルです。まずオフラインで設定を確認し、ログイン状態の確認から公演回と料金区分の選択までの処理をたどれます。注文内容の確認は利用者が行います

## ブラウザを開く前に設定を確認する

Python 3.12 で実行します

```sh
python -m pip install -r requirements.txt
python tickets/ticket_client.py
```

既定ではサンプル設定を読み込み、公演回と料金区分のインデックス、チケットの枚数、URL が有効かどうかをオフラインで確認します。各項目の書き方は `tickets/config.example.json` で確認できます

ブラウザでの動作を調べる場合は、サンプルをリポジトリ直下の `config.local.json` にコピーし、設定を記入してから次のコマンドを実行します

```sh
python tickets/ticket_client.py --config config.local.json --live
```

`tickets/ticket_client.py` では、`validate_config` が入力内容を検証します。`Concert` が公演回と料金区分の優先順位を管理し、ログイン、保存したセッションの読み込み、ページの状態が変わるまでの待機、チケットの選択を担当します。`main` はオフラインでの確認とブラウザでの実行を切り替えます

セッションは JSON ファイルに保存し、ページ内の要素の検索には Selenium の `By` インターフェースを使います。注文内容の確認と、それ以降の操作はすべて手動で行います

`tests/test_tickets.py` では、サンプル設定、不正なインデックス、注文確認を手動に切り替える箇所をテストします。オフラインテストは `python -m unittest discover -s tests -v` で実行できます

サイトの変更によって、要素を指定するセレクターが使えなくなることがあります。現在のサイトでの動作は未検証で、チケット購入の成功率については保証していません。元のスクリプトは [Entromorgan/Autoticket](https://github.com/Entromorgan/Autoticket) を参照しています。出典の詳細は [NOTICE.md](NOTICE.md) をご覧ください

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
