# ブラウザとPCアプリを操作する

Webの構造化操作は公式API・コネクタを確認し、画面が必要な部分にブラウザ操作を使います。PCのネイティブなメニューやダイアログにはagent-desktopが選択肢です。導入先のOS、ログイン中の画面、現在の権限で動くか確かめます。

## Playwright — 自分のWebアプリの確認

[公式の導入手順](https://playwright.dev/docs/intro)から、対応するNode.jsを用意します。新しい試験用プロジェクトなら次を使えます。既存案件では、そのpackage.jsonとロックファイルを優先します。

```sh
npm init playwright@latest
npx playwright install chromium
```

Linuxでシステム依存物が不足する場合は、必要な変更を確認してから[ブラウザの導入](https://playwright.dev/docs/browsers)に従います。`--with-deps` はシステムパッケージも変更し得るため、単なるブラウザダウンロードと分けて扱います。

生成されたテストの接続先を先に読み、最初の試験は `page.setContent()` で作る合成ページや自分の開発サーバーへ替えます。その後、次のコマンドで目的の表示・操作結果を確認します。

```sh
npx playwright test --project=chromium
```

[BrowserContext](https://playwright.dev/docs/browser-contexts)で試験ごとに状態を分けます。個人の普段使いプロファイルをテスト用にコピーしません。ログインを保存した [storageState](https://playwright.dev/docs/auth) はCookieなどを含む認証情報として扱い、Gitから除外します。

第三者のログイン済みサイトでは、製品が提供する許可済みブラウザ操作が適する場合があります。Playwrightを入れればあらゆるサイトや認証を操作できる、という意味ではありません。

## agent-desktop — 対象端末のアプリを操作する

公開元は[Vercel Labsのagent-desktop](https://github.com/vercel-labs/agent-desktop)です。導入時は[公式インストール方法](https://agent-browser.dev/desktop/installation)と[リリース](https://github.com/vercel-labs/agent-desktop/releases/latest)で、OS・CPU・必要権限を確認します。2026-12-03に確認した版はv1.4.0です。

Node.jsがある場合の公式配布経路の一例です。既に導入済みなら、先にその版と導入方法を確認します。

```sh
npm install -g agent-desktop
agent-desktop version
agent-desktop status
agent-desktop skills get platform
```

別の導入方法を使う場合は同じバイナリが複数箇所へ入らないようにします。CLIの詳しい操作はインストールした版の `--help` と付属スキルで確認し、本書に古いコマンドを固定しません。

Macのアクセシビリティや画面収録などは、実際に操作を起動するアプリ・プロセスに対して本人が許可します。SSHでコマンドが通っても、GUIの権限やログイン中のデスクトップを使えるとは限りません。WindowsやLinuxでも、対象のグラフィカルセッションと対応するAPIを確認してください。

## 操作の試験

1. 対象端末とアプリ、現在のウィンドウを確認する。
2. 機密を含まない試験用画面を読めるか確かめる。
3. 無害な入力を1件行い、画面を読み戻して実際の変化を確かめる。
4. この作業の制御セッションと試験用画面を閉じる。

複数のセッションIDがあっても、同じデスクトップのフォーカスや物理入力は共有されることがあります。同じ画面を同時に操作せず、他の担当から制御を受け取ってから入力します。`ok`という配送結果だけで、ボタンが押せたと判断しません。

本人の認証やOS側の操作が必要な時は、その画面と手順を案内します。利用をやめる時は、この用途の権限と登録を外し、他の作業用ツールやセッションは保ちます。スクリーンショットや操作ログも公開対象に含めないようにします。
