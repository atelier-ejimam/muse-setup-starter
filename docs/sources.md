# 出典と検証範囲

確認日：2026-12-04。更新時は該当する公式資料を読み直します。内部のAPI名、VMの保存パス、スキルの登録場所は全利用者に共通とは限らないため、導入先で確認します。

## 根拠の種類

| 種類 | このキットでの扱い |
|---|---|
| 製品の公式仕様 | 下記と各手順の公式リンクを参照。版や適用範囲を確認する |
| 運用上の提案 | 基本/拡張の分離、ファイルの役割分担、容量の目安など。本キットの推奨であり製品の制限ではない |
| 実行確認 | 対象と確認内容を下表で限定する |
| 未確認 | 導入先の認証、権限、OS、プラン、通知などは実際に使う環境で試す |

## Muse

- [公式の開始案内](https://www.meta.com/help/superintelligence/1331373868832401/)
- [公式の機能紹介](https://ai.meta.com/muse/)

これらはMuseの利用とクラウド環境の案内です。本書の20KB/25KBという目安や、すべてのパス・ジョブの復旧を公式に保証する資料ではありません。

## 道具とスキル

各ガイドに、その操作を支える公式リンクを付けています。

- [調査](advanced/research-tools.md)：xAI/Grok開発者資料、FxEmbed API仕様、Firecrawl API、Jina Reader、yt-dlp。
- [端末接続](10-your-own-pc-via-tailscale.md)：Tailscale、Apple、Microsoft、Ubuntu。SSHの詳細は[OpenSSH設定](https://man.openbsd.org/ssh_config)も参照。
- [操作](advanced/desktop-tools.md)：Playwright、Vercel Labs agent-desktop。
- [GitHub](advanced/github-and-backup.md)：GitHub CLIとトークン管理。
- [Workersと通知](advanced/workers-and-events.md)：Cloudflare Workers、D1、Access、secrets。
- [スキルの出典と変更方法](08-skills-starter.md)：公開元とライセンス。外部の本文・バイナリは本キットへ転載していない。

## 今回の確認

| 対象 | 確認した範囲 | この結果だけでは確認できないこと |
|---|---|---|
| FxTwitter | 匿名の公開投稿取得で、本体code・ID・非空本文・元URLを確認 | X側との全文比較、全スレッド、常時可用性 |
| Firecrawl | 匿名のScrape/SearchでIANAの公開ページ本文・検索結果を確認 | 有料枠、認証付きサイト、全ページの取得 |
| Jina Reader | 匿名の公開ページ取得でURL・本文を確認 | 非公開資料、常時の鮮度 |
| xAI | 公式資料と例の構文 | 有料APIの実行、導入先の利用枠 |
| yt-dlp | 公式の導入・字幕オプション | 実際のインストールと字幕取得 |
| 端末・クラウド設定 | 公式資料との照合 | 友人のPCへの接続、GUI権限、Cloudflareへのデプロイ |
| 同梱スクリプト | 合成データのテストとリンク・メタデータ検査 | 個人データの完全な検出、Museのローダーでの実行 |

依頼IDと記録を使う会話間の引き継ぎは運用で試した手順ですが、他のアカウントへの動作保証ではありません。導入時に合成データで再確認します。公開版に個人の記憶、会話ID、端末名、非公開の検証記録を含めません。
