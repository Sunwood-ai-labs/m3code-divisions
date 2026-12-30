<div align="center">

<img src="assets/header.svg" alt="M3 Code Divisions" width="840">

<h1>M3 Code Divisions</h1>

<p><a href="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml"><img src="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml/badge.svg?branch=main" alt="Role checks"></a> <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.12-27639d" alt="Python 3.12"></a> <a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-24-326c44" alt="Node.js 24"></a></p>

<p><a href="README.md"><img src="https://img.shields.io/badge/English-263554" alt="English"></a> <a href="README.ja.md"><img src="https://img.shields.io/badge/日本語-6745a1" alt="日本語"></a></p>

</div>

並行するAI開発の一覧で、誰が判断し、どの案件が進んでいるかを見分けられます。王冠はCEO、紫は部長、青は担当PMです。

<p align="center"><img src="assets/front-ja-mobile.png" width="390" alt="音声AIと開発ツールの部門別一覧。字幕の修正は完了、音声検索は上限に到達"></p>

**スマホ · 390 × 684**　役職と部門はこのパッチ、半透明の一覧は動画壁紙パッチ、Pluginsボタンの非表示は別の任意パッチです。

![PCで差分レビューの重複防止を相談しながら、部門ごとの進捗と時刻を確認](assets/front-ja-desktop.png)

**PC · 1280 × 928**　このパッチだけを適用し、一覧の右端をドラッグして幅を255pxから396pxに広げました。標準のPluginsボタンも残ります。両画像は実際のWebアプリを隔離し、架空の案件・会話・状態をテスト接続から渡して撮影したものです。端末の実データは使っていません。

## 🧭 導入と画面設定

対応版 [b04a1049](https://github.com/pingdotgg/t3code/commit/b04a1049af3a1d33ac37f7da6d01d90894575278) のクリーンな作業コピーを用意し、絶対パスを `SOURCE` に設定します。4つのソースファイルを直接変更するので、先にバックアップしてください。このリポジトリのルートで実行します。

```sh
python -B patch.py apply "$SOURCE"
```

スマホ作例に合わせる場合は、ビルド前に任意の[Plugins非表示パッチ](https://github.com/Sunwood-ai-labs/m3code-hide-plugins-button-patch/blob/35488f8bca2cb57449a08ea8d76cdb35cec48407/patches/hide-plugins-button.patch)を保存し、上流ルートで `git apply --check`、`git apply` の順にそのファイルを指定します。次に上流ルートで pnpm 12.14.0 を使い、`pnpm install --frozen-lockfile`、`pnpm run build` を実行します。壁紙はビルドの後に設定します。

1. 組み込みの **Iris** をダークで使い、対象を全案件・全環境にします。
2. **Settings → Labs** で **Boring sidebar (group by project)** をオン、**Two-line folder rows** をオフにします。
3. 台帳を開いて部門名を選ぶと、その部門だけ折りたためます。右の件数は案件数です。

## 🔎 自分の台帳を作る

[台帳例](divisions.example.json)のIDは架空です。自分の案件と一致するように置き換えます。

1. 台帳をリポジトリと配信フォルダーの外に私用コピーし、不要な行を削除します。
2. 自分が閲覧できる対象をローカル開発画面で開き、ブラウザーの開発者ツールのソースで `SidebarThreadRow.tsx` の `useDivisionStripe` 呼び出しにブレークポイントを置きます。対象行を再描画し、タイトルで行を確認して、`thread.environmentId`、`thread.projectId`、`thread.id` だけを順に私用コピーの2〜4列目へ転記します。表示名やパスは使いません。
3. ワークスペースは `DivisionWorkspaceIcon` で `group.memberProjects` が1件のとき、その要素の `environmentId` と `id` を2・3列目に使います。4列目は付けません。確認後はブレークポイントを外して実行を再開し、オブジェクト全体や認証情報を保存・共有しないでください。
4. UTF-8のJSONで保存し、スマホでは端末のファイルアプリから選べる場所に置きます。一覧の検索欄の横にある **Open local roles** で読み込み、**Disconnect roles** で解除します。

```json
[
  ["ceo", "demo", "board"],
  ["division", "demo", "speech", "Speech AI"],
  ["director", "demo", "speech"],
  ["lead", "demo", "speech", "quality"],
  ["division", "demo", "captions", "Speech AI"],
  ["pm", "demo", "captions", "sync"]
]
```

部門は `division`、環境ID、案件ID、部門名の順です。同名の部門をまとめ、最初に出た順で表示します。CEOを先頭にするには部門行を付けません。未分類の案件は通常表示です。`director` は案件の人と星、`lead` と `pm` は4列目のスレッドIDに対応する紫と青の帯です。

部門行の5列目には `folder/code/book/boxes/palette/globe` のいずれかを指定できます。作例の略字は役職アイコンのない案件で5列目を省き、**Project icon → Choose icon → Monogram** で文字と色を選んで **Save icon** で保存します。一般行には役職を付けません。緑の完了は未読の完了、黄の上限は利用上限に達した実行の標準表示です。台帳で状態や時刻は指定できません。

ファイルハンドル対応環境では12秒ごとに再読込します。非対応のスマホでは通常のファイル選択で一度だけ読み込むため、編集後は解除して選び直してください。再起動後も再選択します。重複・不正な行、2 MiB超、読込失敗や3秒のタイムアウト時は役職表示を解除します。

## 🎬 スマホ作例の夜空を再現する

参照版は[動画壁紙 b81e8a32](https://github.com/Sunwood-ai-labs/t3code-wallpaper/tree/b81e8a32b3a39b4613b3ad30b5766a384616cbe8)（`feat/mobile-list-contrast`）です。撮影には事前検証用ビルドを使いました。設定は `main` の `822d1f8` にも反映されています。撮影版と各コミットのバイト一致は未確認です。

1. 壁紙リポジトリの日本語READMEにある夜空の手順で、同梱の `wallpaper.jpg` からルートにPC用 `night.mp4` とスマホ用 `night-sky-mobile.mp4` を生成します。
2. 同じ手順のJSONをルートに `demo.json` として保存し、下記の値を確認します。この3ファイルは同梱されていません。標準の `config.json` は設定が異なり、`samples/sample-video.mp4` と `samples/sample-video-mobile.mp4` は汎用見本です。

```json
{
  "image": "wallpaper.jpg",
  "video": "night.mp4",
  "mobileVideo": "night-sky-mobile.mp4",
  "veil": 66,
  "sidebar": true,
  "sidebarVeil": 46,
  "sidebarBlur": 18,
  "mobileList": true,
  "mobileListVeil": 55,
  "mobileListBlur": 4,
  "mobileListBackdrop": 8,
  "mobileListHideBehind": true,
  "mobileListHighContrast": true,
  "patch": {
    "dirs": [
      "apps/web/dist"
    ]
  }
}
```

ビルド後、壁紙リポジトリのルートで実行します。スマホの一覧を開いて、背景の動画が動き、会話が背面に見えないことを確認します。

```sh
node patch.mjs "$SOURCE" apply --config demo.json
node patch.mjs "$SOURCE" check --config demo.json
```

## 🛠️ 移行・復元と互換性

従来の4種類の行はそのまま使えます。台帳とソースをバックアップし、旧版の `patch.py` で復元してから新版を適用します。未知の変更で拒否されたら、作業を止めて差分を確認してください。ハッシュ検査は外さないでください。

元に戻すときは、使用した場合のみ壁紙側で `node patch.mjs "$SOURCE" restore --config demo.json`、上流でPlugins用パッチを `git apply -R` の順に戻します。最後にこのリポジトリで `python -B patch.py restore "$SOURCE"` を実行し、上流を再ビルドします。

別の作業コピーで、対応版にこのパッチ、次に[アーカイブ検索 9fbfdc2](https://github.com/Sunwood-ai-labs/m3code-archive-search-patch/blob/9fbfdc2f23af98f4c7451b297e6a8d2647204582/patches/archive-search.patch)を適用しました。検索を `git apply -R` で戻し、このパッチを復元すると対象15ファイルすべてが元のSHA256に一致しました。検索の実動作は未検証です。

## 🧪 ローカル検査

未適用の対応版と空の検査フォルダーの絶対パスを使います。Node 24のテストはファイル更新を模擬します。

```sh
node test.mjs
python -B test_patch.py "$SOURCE" "$EMPTY_DIRECTORY"
```

## 📄 ライセンス

[MIT と上流の帰属表示](LICENSE)
