# 08. 便利なスキルと、Museへの合わせ方

スキルは手順、コネクタはサービスへの接続、CLIは実行する道具です。スキルのファイルだけ置いてもAPIキーや端末の権限は増えません。まず必要な用途を選び、既存機能で足りるかを試します。初日でも役立つスキルは使えますが、全件をまとめて入れる必要はありません。

## このキットに同梱するもの

以下は本キット用に書いた汎用の手順です。第三者スキルの改変版ではなく、MITで配布しています。個人の人格や非公開設定を含みません。

| スキル | 使う時 | 調整する所 |
|---|---|---|
| [research-source-check](../skills/research-source-check/SKILL.md) | 検索結果から原文へ進み、出典を確認する調査 | 利用可能な検索・取得ツール、案件の保存先 |
| [request-handoff](../skills/request-handoff/SKILL.md) | 別チャットへの担当交代や、続きの再開 | 追跡機能、案件の入口、正式な送信経路 |
| [remote-job-follow-through](../skills/remote-job-follow-through/SKILL.md) | PC・外部サービスで続く処理を回収する | 実行サービスのrun ID、通知先、完了条件 |

これらは既存AGENTSの代替ではありません。用途が合う時だけ開き、導入先の正式なツールへ手順を対応付けます。

## 公開元から選べるスキル

外部スキルの本文・コードは本リポジトリへ複製していません。導入時に公開元の版とライセンスを確認してください。以下は2026-12-03に出典を確認した候補で、全件のMuse実機動作を保証する一覧ではありません。

| 用途 | 公開元・ライセンス | Museに合わせる方法 |
|---|---|---|
| 未知の分野を一次資料までたどる | [imozuru](https://github.com/MaryCache/imozuru) · [MIT](https://github.com/MaryCache/imozuru/blob/main/LICENSE) | `skills/imozuru/` を起点に、保存先を案件内へ設定。取得ツールを実際に利用できるものへ対応付ける |
| 日本語を推敲する | [yomiyasu](https://github.com/nanaism/yomiyasu) · [MIT](https://github.com/nanaism/yomiyasu/blob/main/LICENSE) | 読み手・文書の目的・保持する事実を渡す。付属スクリプトのパスを導入先で解決し、原文と最終稿を照合。データを再配布する時は[Unicodeの通知](https://github.com/nanaism/yomiyasu/blob/main/UNICODE-LICENSE.txt)も保持 |
| 英語の機械的な文章を直す | [Humanizer](https://github.com/blader/humanizer) · [MIT](https://github.com/blader/humanizer/blob/main/LICENSE) | 媒体と残す意味を指定。固有名詞・数値・引用を原文と照合。個人の口調は別資料へ |
| Xの投稿・スレッドを読む | [muse-tanのx_post_fetch](https://github.com/nyanshiba/muse-tan/tree/main/workspace/custom-skills/x_post_fetch) + [custom.x_thread](https://github.com/nyanshiba/muse-tan/tree/main/workspace/custom-connectors/custom.x_thread) · [MIT](https://github.com/nyanshiba/muse-tan/blob/main/LICENSE) | スキルとコネクタの両方が必要。選んだ版の登録方法を読む。既知の公開投稿1件でIDと本文を照合 |
| WorkersやWranglerを使う | [Cloudflare Skills](https://github.com/cloudflare/skills) · [Apache-2.0](https://github.com/cloudflare/skills/blob/main/LICENSE) | 使用する製品のスキルだけ選ぶ。案件内の設定・対象アカウント・DBを確認し、ローカル検証から進む |
| Terraform/Packerを扱う | [HashiCorp Agent Skills](https://github.com/hashicorp/agent-skills) · [MPL-2.0](https://github.com/hashicorp/agent-skills/blob/main/LICENSE) | 既に使う構成に必要なものだけ。対象workspaceとplanを確認してから適用 |
| UIの見た目・使いやすさを直す | [Impeccable](https://github.com/pbakaus/impeccable) · [Apache-2.0](https://github.com/pbakaus/impeccable/blob/main/LICENSE) | Muse向け案内を読み、対象画面と主な操作を指定。実際の表示で確かめる |

`x_post_fetch` のMuse向け移植版は、公開READMEで[OpenCode向け原版](https://github.com/nyanshiba/harness-bonsai/tree/6e32b76/.config/opencode/plugins/x-thread)を出典としています。非公式の取得経路は変更や停止があり得るため、FxTwitterや許可済みブラウザを含めて現在の取得範囲を確かめます。「x_thread」がMuseの標準機能として全員に入っているわけではありません。

## 独自の調整を加える時

たとえばX調査を強くしたい場合は、検索にxAI、指定投稿の読取にFxTwitterまたはx_post_fetch、リンク先の確認にページ読取、追加の一次資料探しにimozuruを組み合わせます。これは本キットの組み合わせ例で、既存スキルの改変版を配布するものではありません。

導入するスキルの版を固定して読み、必要なフォルダだけ取り込みます。自分の端末名、パス、鍵の登録名、役割分担は非公開設定で補います。原文を変更した場合は、原版URL・版・ライセンス・変更箇所をその配布物に残してください。出典を確認できない私製スキルは転載せず、公開資料を使った自分の手順として書き直します。

## 導入を確かめる

1. 現在のMuseで正式なスキルの保存先と登録・更新方法を調べる。CodexやClaudeのパスをそのまま流用しない。
2. `SKILL.md` と付属コードを読み、送信先、認証、依存物、既定の実行を確認する。
3. 名前とdescriptionなど、導入先が要求するメタデータをそろえる。
4. ローダーの一覧で認識され、適した依頼で本文が実際に読まれることを確認する。
5. 最小の合成データや公開資料で動作を試し、結果と制限をTOOLSの参照先に残す。

ファイル配置、ローダーでの認識、依頼での利用、実処理の成功は別の確認です。更新では版名だけでなく差分を読み、不要になったものは登録を外します。詳細な形式は[Agent Skills specification](https://agentskills.io/specification)と導入先の案内を参照します。
