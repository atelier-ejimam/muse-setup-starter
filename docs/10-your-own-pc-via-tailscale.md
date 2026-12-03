# 10. 自分のPCへ接続する — Tailscale + SSH

PC上のファイル、開発ツール、アプリをMuseから使いたい人向けです。基本設定には不要です。端末は常時起動でなくても使えますが、スリープ・電源断・ログアウトなどで作業が止まる条件を確認します。

Tailscaleは端末同士の私設ネットワーク、SSHはその上でコマンドやファイルを扱う入口です。**Tailnetへの参加と、SSHのログイン成功は別の設定です。** GUIの操作権限も別途必要です。

## 1. 接続する範囲を選ぶ

本人が使いたい端末と操作を決めます。最初はMuseの実行環境から個人PCの1アカウントへ、SSHだけを許可する構成で十分です。ルーターのポート開放、公開IPへのSSH、サブネットルーターやexit nodeは、この用途の必須条件ではありません。

現在のMuseにVPN参加の正式な設定があれば、その入口を優先します。対応していない実行環境に、別クライアントや常駐サービスを無断で重ねないでください。[Tailscaleの公式配布](https://tailscale.com/download)から対象OS用を選び、本人が同じtailnetへ参加させます。

管理画面で対象端末を照合し、[アクセス制御](https://tailscale.com/docs/features/access-control/grants/grants-explained)を送信元、宛先、TCP 22など必要なポートに絞ります。既存の広い許可があると、狭い許可を追加しても全体は狭まりません。既存の管理経路を保って、実効的な許可を確認します。

Tailnetの規則は、LANや直接のインターネット接続には適用されません。OSのSSHは別の経路でも待ち受けるため、端末のファイアウォールも確認します。ルーターのポート転送がなくても、IPv6などで外から到達できる場合があります。

## 2. PCのSSHを用意する

標準的にはOSのOpenSSHをTailscaleの経路上で使います。[Tailscale SSH](https://tailscale.com/docs/features/tailscale-ssh)という別機能のサーバーは、Linuxと所定のmacOS CLI版が対象です。通常のmacOS GUI版やWindowsでも、OSのOpenSSHなら別の手順で利用できます。両方式を混ぜず、どちらが22番ポートを担当するか決めます。

### Mac

[Appleのリモートログイン手順](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac)に従い、「システム設定 → 一般 → 共有 → リモートログイン」を開きます。接続を許可するユーザーを限定します。全ディスクアクセスは必要性を確認してから選びます。

専用の標準ユーザーを使う場合は、そのユーザーが案件フォルダを扱えるようにします。管理者アカウントを既定の作業先にする必要はありません。

### Windows

[MicrosoftのOpenSSH導入手順](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse)に従います。次の管理者PowerShell操作は対象のWindowsで本人が許可した場合に実行します。

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'OpenSSH*'
# Serverが未導入の場合のみ
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
# 作られた規則の許可範囲を確認し、必要な送信元へ限定してから起動
Get-NetFirewallRule -Name OpenSSH-Server-In-TCP | Get-NetFirewallAddressFilter
Start-Service sshd
Get-Service sshd
# 再起動後も使うと決めた場合のみ
Set-Service -Name sshd -StartupType Automatic
```

インストールで作られる `OpenSSH-Server-In-TCP` のファイアウォール規則を確認します。アクセス範囲が広ければ、既存の管理経路を壊さないように許可するtailnet側の送信元へ限定します。[鍵の配置](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement)は標準ユーザーと管理者で異なります。標準ユーザーは自分の `.ssh/authorized_keys`、管理者は通常 `ProgramData` 配下の専用ファイルとACLが必要です。

### Linux

ディストリビューションの公式手順を使います。[Ubuntuの例](https://ubuntu.com/server/docs/how-to/security/openssh-server/)なら `openssh-server` を導入し、設定変更後は `sudo sshd -t` で構文を確認してから反映します。サービス名やsocket activationの有無を調べ、使っているファイアウォールで許可範囲を絞ります。

## 3. ログイン鍵とホスト鍵を分けて確認する

ログイン用の鍵は接続元で作り、**公開鍵だけ**を対象アカウントの `authorized_keys` へ追加します。既存の鍵を上書きせず、この用途の鍵を識別できるようにします。秘密鍵の保管とパスフレーズの扱いは、実行環境の正式な資格情報機能に合わせます。

初回接続では「接続先が本人のPCか」をホスト鍵で確認します。対象PCの信頼できる画面・コンソールで次を実行し、同じアルゴリズムの指紋を接続時の表示と比べます。

```sh
# macOS/Linuxの接続先
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

```powershell
# Windowsの接続先
ssh-keygen -lf "$env:ProgramData\ssh\ssh_host_ed25519_key.pub"
```

`ssh-keyscan` で取れた鍵は、取得できたことしか証明しません。上の独立した確認を済ませた鍵をknown_hostsへ保存します。鍵が変わった時も、この方法で確認し直します。`StrictHostKeyChecking=no` で通す方法は使いません。

確認済みの値を使うSSH設定の例です。`USER`、`HOST`、鍵・known_hostsの場所を本人の非公開設定で置き換えます。

```sshconfig
Host work-pc
    HostName HOST
    User USER
    IdentityFile ~/.ssh/agent_work_pc
    IdentitiesOnly yes
    StrictHostKeyChecking yes
    UserKnownHostsFile ~/.ssh/known_hosts_agent
    ConnectTimeout 10
```

SSH設定を置いたら、初回だけ本人が接続先のED25519指紋を照合して登録します。上で調べた鍵がこのアルゴリズムの場合の例です。予期しない鍵なら登録せず、対象PCの画面で調べ直します。

```sh
ssh -o StrictHostKeyChecking=ask -o HostKeyAlgorithms=ssh-ed25519 \
  -o PreferredAuthentications=publickey work-pc hostname
```

確認した鍵は、この設定の `UserKnownHostsFile` に保存されます。事前に別の経路で検証した公開ホスト鍵を、対応するHostNameとともにこのファイルへ登録する方法でも構いません。

## 4. VMから読み取って確かめる

```sh
tailscale status
tailscale ping HOST
ssh -o BatchMode=yes work-pc hostname
```

最後の `hostname` が想定した端末名と一致することを確認します。続いて、本人が指定した案件フォルダで無害な読み取りを1件試します。ネットワーク参加、SSH認証、ファイルへのアクセスを別々に記録します。Webサービスが目的なら、その実際のURLへHTTPリクエストを行います。

つながらない時は、端末の起動状態 → tailnetの同一性と許可 → OSのSSH待受・ファイアウォール → アカウントと鍵 → ファイル権限の順に確認します。秘密鍵や認証ヘッダーをログへ出さないようにします。

## TUNがない実行環境

製品が許可するLinux環境で、通常のネットワークインターフェースを作れない場合には、[userspace networking](https://tailscale.com/docs/concepts/userspace-networking)という選択肢があります。

```sh
tailscaled --tun=userspace-networking --socks5-server=localhost:1055
```

これは前面で動き続けるプロセスです。製品が対応する別セッションや監督機能で起動し、別のシェルから `tailscale up` を実行して本人が参加を承認します。クライアントの状態ファイルと再起動後の起動方法も、その環境に合わせます。

これはloopback上のプロキシであり、通常の `ssh` が自動でそこを通るわけではありません。導入先の既存クライアント、起動・保存条件、プロキシ対応を確認します。OpenBSD版 `nc` がある環境では次のProxyCommandをSSH設定の `Host work-pc` 節だけへ追加できます。他のnetcat実装ではオプションが異なります。

```sshconfig
ProxyCommand nc -X 5 -x 127.0.0.1:1055 %h %p
```

`localhost` 以外にプロキシを公開する必要はありません。初回のホスト鍵登録もこの経路で行います。通常のpingが通るとは限らないため、この経路でも実際のSSH読み取りまで成功させてから接続済みとします。

## 終了・失効

ヘッドレス環境の参加に[auth key](https://tailscale.com/docs/features/access-control/auth-keys)が必要なら、本人が短い有効期限と必要な権限を選び、秘密情報の入力方法で渡します。キーを失効しても、既に参加した端末が直ちに外れるとは限りません。

利用をやめる時は、対象ノードを管理画面から外し、不要なアクセス規則、ログイン公開鍵、関連する接続を片付けます。別用途のSSHを使っている端末では、サービス全体を止めず、この用途の許可だけを外します。必要に応じて既存セッションも終了し、新しい接続が拒否されることを確かめます。

GUI操作は[操作の道具](advanced/desktop-tools.md)、案件の受け渡しは[GitHub](advanced/github-and-backup.md)へ進みます。
