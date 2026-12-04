# GitHubで作業を共有し、復旧できるようにする

共有するのは成果物だけでなく、対象の版・決定・残作業を含む案件の文脈です。人格や私的な記憶と、共同作業用のコードは保存先を分けます。

| 保存先 | 入れるもの | 書く担当 |
|---|---|---|
| Museの確認済み保存領域 | 本人の人格・記憶の正本 | 本人が選んだ担当 |
| 本人専用の非公開バックアップ | 本人が保存対象に選んだファイルの確定版 | 正本の担当から同期 |
| 案件ごとのリポジトリ | コード、公開可能な資料、STATUS、検証、引き継ぎ | その案件の担当 |
| 各PCの案件クローン | 同じ案件の作業ファイルと文脈 | 割り当てられた作業の担当 |

公開キットのforkへ個人記憶を書き込む方法は使いません。非公開リポジトリでも、鍵・Cookie・認証設定はバックアップ対象から外します。

## ghを準備する

[GitHub CLI公式](https://github.com/cli/cli#installation)からOSに合う方法を選びます。例はMacで `brew install gh`、Windowsで `winget install --id GitHub.cli --exact`。Linuxは公式の対象ディストリビューション向け手順を使います。

```sh
gh --version
gh auth login --hostname github.com --web
gh auth status
```

本人が正規画面で認証します。GitのremoteがHTTPSなら認証時のGit連携を選び、必要なら `gh auth setup-git --hostname github.com` で設定します。SSHのremoteなら対応する公開鍵をGitHubへ登録します。APIの認証成功だけでGitのpushが通るとは限りません。CLIの対話認証はアカウント単位の権限になり得るため、自動化には対象リポジトリだけに絞った[Fine-grained PATやGitHub App](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)を検討します。トークンは秘密情報の仕組みから渡し、チャットやコマンド履歴へ値を貼りません。

## 最小の非公開バックアップ

新しい専用フォルダで、保存対象を明示して始めます。以下の `OWNER/agent-backup` は、本人の所有者と選んだリポジトリ名へ置き換えます。既存リポジトリでは新規作成せず、現在のremoteを照合してください。

```sh
git init --initial-branch=main
gh repo create OWNER/agent-backup --private --source . --remote origin
gh repo view OWNER/agent-backup --json nameWithOwner,visibility
```

最初のコミット前にリポジトリ単位の作成者名・メールを確認し、公開する可能性がある履歴には公開用IDやGitHubのnoreplyアドレスを選びます。グローバル設定を別案件のために変更する必要はありません。

次に、選んだファイルだけを `core/` などへコピーします。ホーム全体のコピー、`git add ~`、無差別な `git add .` は避け、対象一覧と差分を見ます。認証情報、日誌内の機微な内容、大きなデータはそれぞれの保管方法を選んでください。

```sh
git status --short
git add core/AGENTS.md
git diff --cached --stat
git diff --cached
# この確認は本人だけが見られる作業画面で行う
# ステージした内容を確認してから
git commit -m "Save selected agent settings"
git push -u origin main
```

この例で保存されるのは明示した1ファイルだけです。他の対象を加える時も一覧で確認します。同期で消すファイルも差分へ明示し、`rsync --delete` などを未確認の宛先へ実行しません。

別ディレクトリへcloneし、対象ファイルと参照先を開いて復元を試します。Gitの履歴があっても、保存していないDBや画像、鍵まで復元できるわけではありません。同期は意味のある変更時や区切りで行い、保存失敗は未反映として残します。

## PCや別のAIと同じ案件を進める

1. 案件のremote、ブランチ、コミット、未コミットの変更を確認する。
2. 担当が決まった仕事を別チャットから二重に起動しない。並列作業ではブランチやworktreeを分ける。
3. 担当へ依頼ID・対象・版・必要な資料だけを渡す。
4. 成果物とSTATUSを同じ変更で保存し、pushした版を依頼元へ返す。
5. 受け手はその版を取得し、成果物と次の操作を確かめる。

同じリポジトリでも、手元の未コミット変更、pushしていないコミット、未取得のremote更新は共有されません。開始前に `git status` と `git fetch` で確認し、必要なら `git pull --ff-only` を使います。分岐していたら変更を比べ、強制pushやhard resetで片方を消して解決しません。

作業を引き継げたことと、モデルの隠れた会話状態まで移ったことは別です。再開に必要な決定・資料・未確認点を案件に残します。

## 複数エージェントやクラウド実行と共有する構成

Museだけでなく、PC上のコーディング支援ツールやクラウド上の使い捨て実行環境とGitHub経由で同じ案件を触る場合は、リポジトリ内の置き方を揃えると競合とトークン消費を抑えられます。

- 案件直下の `STATUS.md`（または `INDEX.md`）は現在地・次の1手・確認コマンド・深追いをやめる条件だけに絞り、30行以内を目安にします。
- 1つの長い履歴ファイルに複数チャットが追記すると競合しやすいため、決定は `docs/decisions/YYYY-MM-DD-topic.md` のように1件1ファイルへ分け、必要なら `scripts/build_context_index.py` で軽い索引を生成します（`--check` でCI検査も可能）。
- 大量の調査原典や大きなバイナリを本体リポジトリへ混ぜるとクローンと検索が重くなるため別保管にし、リポジトリ側には要約とリンクだけを置きます。確定前の試行錯誤や見送った案は GitHub Issue / PR に残すと本体が汚れません。
- 自宅PCで試作が増える場合は、現役の `projects/`、自由に試す `lab/`、終えたものを残す `archive/` の3層に分けます。`lab/` から現役へ移す時だけ「Git初期化・短い入口文書・1コマンドの動作確認」を揃えると、試作の速さと整理を両立できます。

## やめる時

自動化のトークンやAppの権限はGitHub側で失効します。`gh auth logout` はローカルの認証を外す操作で、トークンのサーバー側失効とは異なります。バックアップの削除と認証の停止も別に判断します。
