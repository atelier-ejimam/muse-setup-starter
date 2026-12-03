# 調査ツールの導入レシピ

[使い分け](../04-information-gathering.md)から、必要な道具を1つ選んで試します。以下は2026-12-03に確認した公開資料と一部の匿名取得の例です。APIや料金は変わるため、導入時はリンク先を読み直してください。

端末のシェルで動く例は、Museがそのシェルを利用できる場合のものです。内蔵コネクタで足りる場合はそちらを使えます。鍵や追加契約を一括登録するスクリプトは用意していません。

## xAI API — X上で探す

Xの話題、投稿者、関連投稿を検索する用途です。Grokの画面での利用とAPIの請求設定は別に確認します。[Quickstart](https://docs.grok.com/developers/quickstart)からAPIキーと利用枠を準備し、秘密情報の仕組みで `XAI_API_KEY` を実行環境へ渡します。

[X Searchの仕様](https://docs.grok.com/developers/tools/x-search)ではResponses APIの `x_search` を使います。次は公開投稿を少数調べる例です。**実行にはAPI料金が発生します。** この例は公式資料と構文を確認し、有料APIの呼び出しは実行していません。モデル名は実行時に利用できるものを確認してください。コードを案件内のファイルへ保存し、キーの環境変数を準備してから `python3 ファイル名.py` で実行します。

```python
import json
import os
import urllib.request

payload = {
    "model": "grok-4.7",  # 2026-12-03に確認した公式例。実行時に再確認
    "input": "Find one public X post by @SpaceX about Starship. Cite its original URL.",
    "tools": [{"type": "x_search", "allowed_x_handles": ["SpaceX"]}],
    "max_turns": 2,
}
request = urllib.request.Request(
    "https://api.x.ai/v1/responses",
    data=json.dumps(payload).encode(),
    headers={"Authorization": "Bearer " + os.environ["XAI_API_KEY"],
             "Content-Type": "application/json"},
)
with urllib.request.urlopen(request, timeout=120) as response:
    result = json.load(response)
print(json.dumps({"output": result.get("output"), "usage": result.get("usage")},
                 ensure_ascii=False))
```

確認するのは検索ツールの呼び出し、元投稿への出典、使用量です。返答の引用URLを開き、投稿ID・日時・発言者を照合します。確認時の料金体系ではモデルのトークンと取得した投稿・プロフィールが計上され、親投稿や引用先、重複取得も対象です。`usage.server_side_tool_usage_details` の取得件数も確認します。`max_turns` は取得件数や金額の上限ではありません。[料金](https://docs.grok.com/developers/pricing)とConsoleの利用制限を確認してください。

確認時の仕様では、ハンドルや期間の指定はキーワード・意味検索に適用され、スレッド取得には適用されません。指定URLの本文を正確に読みたい時は、次の構造化取得と使い分けます。不要になったキーはConsoleで失効し、実行環境から外します。

## FxTwitter / FxEmbed — 指定された公開投稿を読む

投稿URLの数値IDを文字列として取り出し、[API v2](https://docs.fxembed.com/api/twitter/operations/2statusid/)を使います。第三者の公開サービスで、X公式APIではありません。

```sh
curl --fail --silent --show-error --max-time 30 \
  'https://api.fxtwitter.com/2/status/20'
```

HTTP成功だけでなく、本体の `code`、`status.id`、`status.text`、`status.url` を確認します。既存のv1では本文が `tweet` に入るため、v1とv2のレスポンスを混ぜません。引用元は返ってきた `status.quote` の範囲で読み、取得不能の表示は欠落として扱います。

[スレッド](https://docs.fxembed.com/api/twitter/operations/2threadid/)と[会話](https://docs.fxembed.com/api/twitter/operations/2conversationid/)は別の取得です。必要ならページングを追い、取れた範囲を示します。2026-12-03確認時の[仕様](https://github.com/FxEmbed/FxEmbed/blob/main/docs/specs/fxtwitter-openapi.json)では、検索と引用投稿の一覧は利用不可とされています。スレッド全文やリンク先記事まで常に取得できると約束しません。

公開投稿ID `20` は匿名で取得し、応答IDの一致、本文が空でないこと、元URLが含まれることを確認しました。ログインやキーは不要ですが、IP単位の制限や提供停止の可能性があります。本文の重要な判断は原投稿や公式発表で裏付けます。[公開元とMITライセンス](https://github.com/FxEmbed/FxEmbed)も参照してください。

## Firecrawl — 検索とページ本文

[Scrape](https://docs.firecrawl.dev/api-reference/endpoint/scrape)は既知URL、[Search](https://docs.firecrawl.dev/api-reference/endpoint/search)は候補探しに使います。公開ページを小さく試すなら、[Keyless](https://www.firecrawl.dev/blog/firecrawl-keyless-launch)の対象機能を匿名で利用できます。枠を超える利用や別機能は[プラン](https://www.firecrawl.dev/pricing)を確認します。

```sh
curl --fail --silent --show-error --max-time 60 \
  https://api.firecrawl.dev/v2/scrape \
  -H 'Content-Type: application/json' \
  --data '{"url":"https://www.iana.org/domains/reserved","formats":["markdown"]}'

curl --fail --silent --show-error --max-time 60 \
  https://api.firecrawl.dev/v2/search \
  -H 'Content-Type: application/json' \
  --data '{"query":"site:iana.org reserved domains IANA","limit":1}'
```

この2例は匿名で `success: true` と本文・検索結果を確認しました。Scrapeの `data.markdown`、元URL、`data.metadata.statusCode`、警告を読みます。Searchの `data.web` で候補が見つかったら必要な本文を開きます。

認証付きで使う時は `FIRECRAWL_API_KEY` を秘密情報から渡し、上のcurl例へ `-H "Authorization: Bearer ${FIRECRAWL_API_KEY:?Set FIRECRAWL_API_KEY}"` を加えます。認証ヘッダーをデバッグ出力へ記録しないでください。送るURLと本文の処理先はFirecrawlです。非公開URLやCookieの転送は別途判断します。自前運用を選ぶ場合は、[本体とSDKのライセンス・機能差](https://github.com/firecrawl/firecrawl)も確認します。クラウドAPIを使うためにサーバーを立てる必要はありません。

## Jina Reader — 公開ページをテキストにする

[Reader](https://jina.ai/reader/)は元の公開URLへ `https://r.jina.ai/` を付けて使えます。

```sh
curl --fail --silent --show-error --max-time 60 \
  -H 'Accept: application/json' \
  'https://r.jina.ai/https://www.iana.org/domains/reserved'
```

匿名取得で `data.url` と `data.content` を確認しました。本文があってもキャッシュや読込待ちの警告が付く場合があるため、警告も読みます。JinaへURLが渡ります。認証が必要な資料や署名付きURLは、この匿名例へ差し替えて使わないでください。

キーを使う場合は `JINA_API_KEY` を秘密情報から渡し、上のcurl例へ `-H "Authorization: Bearer ${JINA_API_KEY:?Set JINA_API_KEY}"` を加えます。[利用条件・料金](https://jina.ai/reader/)を確認してください。確認時の仕様では認証付きReaderは返却トークンが計上され、検索用の `s.jina.ai` はキーが必要な別機能です。[公開元](https://github.com/jina-ai/reader)はApache-2.0ですが、サービスや別配布モデルの条件はそれぞれ確認します。

## yt-dlp — 動画の字幕を取得する

字幕トラックを取得する道具です。字幕のない動画から自動で文字起こしを作る機能とは区別します。[公式インストール手順](https://github.com/yt-dlp/yt-dlp/wiki/Installation)から、既存のパッケージ管理方法かOS・CPUに合う配布物を選びます。Python環境なら専用venvへ `python -m pip install -U 'yt-dlp[default]'` が選択肢です。

YouTubeの完全なサポートには、EJSと対応するJavaScriptランタイムが必要です。[EJSの現行条件](https://github.com/yt-dlp/yt-dlp/wiki/EJS)を確認します。ブラウザCookieの取り込みは初期設定に含めません。

専用の出力フォルダで、利用者が選んだ公開動画URLを `VIDEO_URL` に設定して実行します。

```sh
yt-dlp --version
yt-dlp --ignore-config --no-playlist --list-subs -- "$VIDEO_URL"
yt-dlp --ignore-config --no-playlist --skip-download --write-subs \
  --sub-langs 'ja' --sub-format 'vtt/best' \
  -o '%(id)s.%(ext)s' -- "$VIDEO_URL"
```

字幕一覧にある正確な言語タグを使います。自動字幕を選ぶなら `--write-auto-subs` に替え、出力でも自動字幕と明記します。[字幕オプション](https://github.com/yt-dlp/yt-dlp#subtitle-options)を確認し、実ファイルの本文・言語・タイムコードを読みます。取得できない時は公開トランスクリプトや本人の字幕資料を使います。

このキットの検証ではインストール・字幕取得を実行していません。コードと配布バイナリで[ライセンス](https://github.com/yt-dlp/yt-dlp#licensing)が異なる場合があるため、バイナリは同梱していません。
