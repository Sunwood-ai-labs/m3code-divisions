<div align="center">

<img src="assets/header.svg" alt="M3 Code Divisions" width="840">

<h1>M3 Code Divisions</h1>

<p><a href="https://github.com/Sunwood-ai-labs/m3code-divisions"><img src="https://img.shields.io/badge/status-local_candidate-7452bf" alt="Local candidate"></a> <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.12-27639d" alt="Python 3.12"></a> <a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-24-326c44" alt="Node.js 24"></a></p>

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

適用後にアプリをビルドします。安全なコンテキストでファイル選択に対応するブラウザを使い、Open local roles から[架空の台帳](divisions.example.json)を開きます。実データは配信先やリポジトリの外に保管してください。Disconnect roles で切断します。

## 🎛️ 台帳の更新

各行は役割、環境ID、プロジェクトIDの順です。ceo と director はワークスペース用です。lead と pm は4番目にスレッドIDを指定します。PMは複数行にできます。複数プロジェクトをまとめた表示には役職アイコンを付けません。

crown、director、purple、status、blue、ledger の順に王冠、人と星、紫線、作業中リングの置換、青線、定期更新です。ledger は12秒ごとに再読込します。台帳の編集に再ビルドは不要です。重複、形式エラー、取得失敗、3秒のタイムアウトで表示を消します。バックグラウンドでは遅れる場合があります。再起動後は再選択してください。

## 🧪 検証

EMPTY_DIRECTORY に新規の空フォルダの絶対パスを指定します。Node 24 のテストは模擬ファイルを使います。実アプリでの操作と壁紙併用は未確認です。

```sh
node test.mjs
python -B test_patch.py "$SOURCE" "$EMPTY_DIRECTORY"
```

## 📄 ライセンス

[MIT と上流の帰属表示](LICENSE)
