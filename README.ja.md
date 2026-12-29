<div align="center">

<img src="assets/header.svg" alt="M3 Code Divisions" width="840">

<h1>M3 Code Divisions</h1>

<p><a href="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml"><img src="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml/badge.svg?branch=main" alt="Role checks"></a> <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.12-27639d" alt="Python 3.12"></a> <a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-24-326c44" alt="Node.js 24"></a></p>

<p><a href="README.md"><img src="https://img.shields.io/badge/English-263554" alt="English"></a> <a href="README.ja.md"><img src="https://img.shields.io/badge/日本語-6745a1" alt="日本語"></a></p>

</div>

ワークスペースの王冠はCEO、人と星は部長を示します。スレッドの左端に部長は紫、PMは青の線を表示します。

## 🖥️ サイドバーの表示例

上流のフォルダー見出しとスレッド行を単独で描画しました。データとファイル選択、翻訳、周辺のUI部品は試験用です。画像は各画面幅でサイドバーだけを撮影しています。

**PC · 1280px**

![PC · 1280px](assets/front-ja-desktop.png)

**スマホ · 390px**

![スマホ · 390px](assets/front-ja-mobile.png)

## 🧭 導入と復元

SOURCE に [b04a1049](https://github.com/pingdotgg/t3code/commit/b04a1049af3a1d33ac37f7da6d01d90894575278) の検証用コピーの絶対パスを指定します。4ファイルを直接編集するので、事前にバックアップしてください。各行は独立した操作です。上から全機能の適用、青線と自動更新だけへの切り替え、復元です。

```sh
python -B patch.py apply "$SOURCE"
python -B patch.py apply "$SOURCE" --only blue ledger
python -B patch.py restore "$SOURCE"
```

適用後は[対応版のビルド定義](https://github.com/pingdotgg/t3code/blob/b04a1049af3a1d33ac37f7da6d01d90894575278/package.json)に合わせ、上流のルートで pnpm 12.14.0 を使って `pnpm install --frozen-lockfile`、`pnpm run build` の順に実行します。復元後も再ビルドしてください。

## 🔎 自分の台帳を作る

[サンプル](divisions.example.json)のIDは架空です。実際のIDと一致しない行にはアイコンも色も付きません。

1. 台帳をリポジトリと配信フォルダーの外に私用コピーし、不要な行を削除します。
2. 自分が閲覧できる対象をローカル開発画面で開き、ブラウザーの開発者ツールのソースで `SidebarThreadRow.tsx` の `useDivisionStripe` 呼び出しにブレークポイントを置きます。対象行を再描画し、タイトルで行を確認して、`thread.environmentId`、`thread.projectId`、`thread.id` だけを順に私用コピーの2〜4列目へ転記します。表示名やパスは使いません。
3. ワークスペースは `DivisionWorkspaceIcon` で `group.memberProjects` が1件のとき、その要素の `environmentId` と `id` を2・3列目に使います。4列目は付けません。確認後はブレークポイントを外して実行を再開し、オブジェクト全体や認証情報を保存・共有しないでください。
4. UTF-8のJSONで保存し、ファイル選択に対応する安全なコンテキストで **Open local roles** から私用コピーを選びます。対象行の表示を確認し、切断には **Disconnect roles** を使います。

## 🎛️ 台帳の更新

各行は役割、環境ID、プロジェクトIDの順です。ceo と director はワークスペース用です。lead と pm は4番目にスレッドIDを指定します。PMは複数行にできます。複数プロジェクトをまとめた表示には役職アイコンを付けません。

crown、director、purple、status、blue、ledger の順に王冠、人と星、紫線、作業中リングの置換、青線、定期更新です。ledger は12秒ごとに再読込します。台帳の編集に再ビルドは不要です。重複、形式エラー、取得失敗、3秒のタイムアウトで表示を消します。バックグラウンドでは遅れる場合があります。再起動後は再選択してください。

## 🧪 検証

EMPTY_DIRECTORY に新規の空フォルダの絶対パスを指定します。Node 24 のテストは模擬ファイルを使います。実アプリ全体の動作は未確認です。

## 🎬 動画壁紙との併用

役職パッチ `29ba983` と動画壁紙パッチ `f3b0a34` を、既存の壁紙スクリプトがある場合とない場合で、適用順を入れ替えて検証しました。全4ケースでドライラン、適用、再適用、片方を復元してもう片方を保持する操作、両方の復元後に元ファイルとバイト単位で一致することを確認しました。

画面検証には保存済みのWeb配信ファイルと、独立したサイドバー部品、架空データを組み合わせた幅390pxのローカル試験ページを使いました。スマホ用動画の再生、初期静止画の読み込み、紫1行と青2行の表示を確認しました。一覧を開くと会話が隠れ、閉じるボタンと背景タップのどちらでも会話に戻れました。既存スクリプト用の画像2枚は試験用の定義から別途生成しました。時間経過による静止画の切り替えと上流アプリ全体は未検証です。

```sh
node test.mjs
python -B test_patch.py "$SOURCE" "$EMPTY_DIRECTORY"
```

## 📄 ライセンス

[MIT と上流の帰属表示](LICENSE)
