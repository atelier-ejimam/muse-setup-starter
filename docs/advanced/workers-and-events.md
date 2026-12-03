# Workers・D1・イベント通知を使う

外部サービスの完了通知、個人用のWeb API、簡単なダッシュボードが必要な人向けです。初期設定では任意です。すでにMuseの標準機能で受け取れる通知なら、その経路を使う方が管理は少なくなります。

以下は実装時の手順と確認項目です。このキット自体は公開エンドポイントや通知先を作りません。Cloudflareの対象アカウント、料金、ドメイン、通知の範囲は本人が選びます。

## 受け口から、通知の到着まで

```text
送信元の完了イベント
  → 認証されたWorkersの受信口
  → イベントIDをキーにD1へ保存
  → Museが利用できる正式なイベント/通知経路、または選択した定期読取
  → 指定した会話で結果を確認
```

「Workerが200を返した」と「Museへ届いた」は別です。特定の私製ツール名や未確認のMuse内部URLを、全員が使える通知APIとして載せません。Museの現在の環境で、受信方法、認証、サイズ制限、再試行、配信先を調べます。接続先がまだない時は、イベントを保存できた段階として報告します。

## 1. 案件を作り、ローカルで動かす

[Workersの導入](https://developers.cloudflare.com/workers/get-started/guide/)に従い、専用の案件を作ります。Wranglerは案件の依存として版を管理します。

```sh
npm create cloudflare@latest -- event-inbox --no-deploy
cd event-inbox
npx wrangler login
npx wrangler whoami
npx wrangler dev
```

生成時にデプロイを尋ねられても「No」を選びます。公開はAccessと受信処理を整えてから行います。生成時の選択肢とログイン画面で、対象アカウント・用途を確認します。名前を受け取る公開フォームなどを自動で作る必要はありません。まず合成データでリクエストと応答を試します。

## 2. 記録が必要ならD1を追加する

[D1の手順](https://developers.cloudflare.com/d1/get-started/)に従い、対象案件のDBを作り、返ってきたIDを設定へ追加します。

```sh
npx wrangler d1 create event-inbox-db
npx wrangler d1 migrations create event-inbox-db init
```

イベントを1回だけ登録するための最小の例です。実際の業務データの項目は用途に合わせます。

```sql
CREATE TABLE events (
  id TEXT NOT NULL PRIMARY KEY,
  received_at TEXT NOT NULL,
  kind TEXT NOT NULL,
  payload TEXT NOT NULL,
  delivery_state TEXT NOT NULL DEFAULT 'pending'
);
```

ローカルでmigrationを適用し、Workerから[prepared statementとbind](https://developers.cloudflare.com/d1/worker-api/prepared-statements/)で書き込みます。入力文字列をSQLへ連結しません。同じ送信元とイベントを一意に識別できるIDを使い、再送は同じIDで扱います。`ON CONFLICT(id) DO NOTHING RETURNING id` などで新規登録を判定し、通知側もイベントIDで重複を防ぎます。主キーだけでは外部通知の二重送信は防げません。配信待ち・配信済みを保存し、失敗した配信を同じIDで再開します。

```sh
npx wrangler d1 migrations apply event-inbox-db --local
```

本番反映の時は、対象アカウントとDBを確認してから `--remote` を選びます。ローカルで通った結果を本番の確認と混ぜません。

## 3. 受信口を保護する

送信元が任意のHTTPSヘッダーを送れる場合は、[Cloudflare AccessのService Token](https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/service-tokens/)が選択肢です。

1. 対象アカウントの有効なCloudflareゾーン内で、未使用の専用ホスト名を選び、Self-hosted Access applicationを設定する。既存CNAMEなど他の用途のホスト名を上書きしない。
2. 送信元のService Tokenだけを対象にした **Service Auth** ポリシーを作る。
3. 送信元は `CF-Access-Client-Id` と `CF-Access-Client-Secret` を秘密情報から読み、HTTPSヘッダーで送る。
4. Worker側も `Cf-Access-Jwt-Assertion` の署名、issuer、audience、有効期間を[公式手順](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/)で検証してから処理する。

カスタムドメインだけを入口にする設定の例です。実際のホスト名とD1情報は本人の案件で設定します。`database_id` は認証用秘密ではありませんが、公開例ではダミーにしています。

```jsonc
{
  "name": "event-inbox",
  "main": "src/index.ts",
  "compatibility_date": "2026-12-03",
  "workers_dev": false,
  "preview_urls": false,
  "routes": [{"pattern": "hooks.example.com", "custom_domain": true}],
  "d1_databases": [{
    "binding": "DB",
    "database_name": "event-inbox-db",
    "database_id": "00000000-0000-0000-0000-000000000000"
  }]
}
```

カスタムホスト名をAccessで守っても、別の `workers.dev` URLやプレビューURL、別routeが開いていると別経路が残ります。[workers.dev](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/)、[プレビューURL](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/)、他のバインドを確認します。

送信元がService Tokenのヘッダーに対応していない場合は、そのサービスが提供する署名付きWebhookなどを検討します。未認証の公開口を用意して代用しません。署名を使う時は提供元の仕様どおりに生のリクエスト本文、タイムスタンプ、再送を検証します。

## 4. 秘密と処理範囲を決める

初回はローカルの `.dev.vars` で試し、デプロイ時に秘密を登録する正式な手順を選びます。Workerが必要とする秘密は[Wrangler secret](https://developers.cloudflare.com/workers/configuration/secrets/)へ登録します。`npx wrangler secret put WEBHOOK_SECRET` は対話入力ですが、デプロイ済みWorkerでは新しい版を反映する操作でもあるため、対象と時点を確認します。対象が存在しない時は新規作成を提案される場合があるため、名前の誤りをそのまま承認しません。ローカルの `.dev.vars` はGitへ入れません。送信側のAccessキーは送信側に保管します。

受信処理は対象のパス・メソッド、本文サイズ、必要な項目を確認します。イベント本文をシェルコマンドやMuseへの無条件の指示として実行しません。必要な結果と依頼IDを渡し、具体的な操作は元の依頼の範囲で判断します。

## 5. 検証してから接続を広げる

- 認証なし・誤った認証では保存されない。
- 正しい認証で合成イベントが1件保存される。
- 同じイベントを再送しても、保存や後続の実行・通知が重複しない。
- 別のURLから保護を回避できない。
- 保存したイベントIDと、指定したMuseの会話に届いたIDが一致する。
- 通知が失敗した場合は保存済みイベントを失わず、配信状態から再開できる。

必要な処理を実装しローカル検証してから、本番のmigrationと `npx wrangler deploy` を行います。製品の通知経路が使えない場合は、本人が選んだ定期読取で未配信分を扱います。イベントを外部へ届ける責務が増える時は、Queue等の正式な再試行機能も検討します。小さな受信口に、不要な基盤を先に作る必要はありません。

## 終了する時

対象のService Tokenとポリシーを失効し、不要なroute・予定を外します。新しい認証要求が拒否されることを確認します。すでに発行済みのセッションやJWTの扱いはAccessの設定で別に確かめます。DBを消すか保存するかは、データの保持方針に従って判断します。
