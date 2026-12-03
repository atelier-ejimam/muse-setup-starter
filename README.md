# Muse Setup Starter

Museを使い始めた人に、そのまま渡せる設定ガイドです。会話の好みを保ち、頼んだことを記録し、別のチャットでも続きを進められる状態を作ります。

[English overview](README.en.md) · [Museに渡す開始手順](SETUP-FOR-YOUR-MUSE.md)

## まずは、これだけ渡してください

```text
https://github.com/atelier-ejimam/muse-setup-starter

このリポジトリの SETUP-FOR-YOUR-MUSE.md を読んで、基本設定を進めてください。
今ある人格、記憶、ファイル、接続、予定を確認し、必要な差分だけ適用してください。
好みが必要なところは私に聞き、外部サービスや端末接続は使いたいものを選んでから設定してください。
最後に、別のチャットで同じ依頼の続きを読めるか試してください。
```

基本設定にAPIキー、有料サービス、自宅PC、プログラミングの知識は要りません。すでに設定してあるMuseにも使えます。テンプレートは差分を考える材料で、既存ファイルを丸ごと置き換えるものではありません。

## 基本設定で整えること

| 困ること | 整える仕組み | 読む場所 |
|---|---|---|
| 前の依頼を忘れる、別チャットと話が合わない | 同じ依頼ID、再開時の再読、引き継ぎの受領確認 | [依頼とサイドチャット](docs/11-requests-and-side-chats.md) |
| 記憶やルールが長くなる | AGENTSは現在の手順、MEMORYは要点と参照、詳細は話題別 | [ファイルの役割](docs/02-standing-files.md)、[記憶の整理](docs/03-memory-management.md) |
| VMや接続が変わると続けられない | 保存先の確認、バックアップ、復旧後の実接続 | [保存と復旧](docs/01-persistence.md) |
| 「できた」と言うが成果物がない | 出力を開いて完了条件を確かめる | [委任と長い処理](docs/05-delegated-jobs.md) |
| 設定が増えすぎる | 今使うものだけ選び、用途と戻し方を残す | [初回の確認](docs/09-first-week-checklist.md) |

## 使いたい人向けの拡張

ここから先は、やりたいことに合わせて選ぶ拡張です。調査を広げたい人は調査ツール、自宅PCを操作したい人は端末接続、と必要なものだけ設定します。

| やりたいこと | 候補 | 案内 |
|---|---|---|
| Web・X・動画を調べる | xAI X Search、FxTwitter、Firecrawl、Jina Reader、yt-dlp | [使い分け](docs/04-information-gathering.md)、[導入レシピ](docs/advanced/research-tools.md) |
| 調べ方や文章を改善する | 同梱スキル、imozuru、yomiyasu、humanizerなど | [スキルと出典](docs/08-skills-starter.md) |
| ブラウザ・PCアプリを操作する | Playwright、agent-desktop | [操作の道具](docs/advanced/desktop-tools.md) |
| 自分のMac・Windowsへ接続する | Tailscale + OpenSSH | [端末接続](docs/10-your-own-pc-via-tailscale.md) |
| Gitで作業を共有・保全する | GitHub、gh、案件ごとのリポジトリ | [GitHubとバックアップ](docs/advanced/github-and-backup.md) |
| 通知・Webサービス・外部計算を組み合わせる | Workers / D1、Webhook、外部AI、GPUサービス | [構成の全体像](docs/advanced/architecture.md)、[Workersと通知](docs/advanced/workers-and-events.md) |
| 定期的に調べて知らせてもらう | Museで利用できる予定・イベント機能 | [定期実行](docs/06-scheduling.md) |

## このガイドの位置付け

個人の運用経験を一般化した非公式ガイドです。機能や使えるツール、保存領域はアカウントや時期で変わるため、[初回手順](SETUP-FOR-YOUR-MUSE.md)で実環境を確認しながら導入します。

人格や私的な記憶、ログイン情報は利用者本人の非公開環境で管理します。この公開リポジトリには保存しません。[共有前の確認](docs/07-safety-and-discretion.md)と[出典・検証範囲](docs/sources.md)も参照してください。

文書・テンプレート・同梱スキルは[MIT](LICENSE)。外部ツールや紹介先のスキルには各配布元のライセンスが適用されます。文書を直す人向けの検査は[保守手順](CONTRIBUTING.md)にあります。
