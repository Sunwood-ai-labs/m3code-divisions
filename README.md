<div align="center">

<img src="assets/header.svg" alt="M3 Code Divisions" width="840">

<h1>M3 Code Divisions</h1>

<p><a href="https://github.com/Sunwood-ai-labs/m3code-divisions"><img src="https://img.shields.io/badge/status-local_candidate-7452bf" alt="Local candidate"></a> <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.12-27639d" alt="Python 3.12"></a> <a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-24-326c44" alt="Node.js 24"></a></p>

<p><a href="README.md"><img src="https://img.shields.io/badge/English-263554" alt="English"></a> <a href="README.ja.md"><img src="https://img.shields.io/badge/日本語-6745a1" alt="日本語"></a></p>

</div>

A crown identifies the CEO workspace. A person and star identify a director workspace. Purple marks director threads and blue marks PM threads.

## 🖥️ Sidebar examples

These captures show the upstream folder header and thread row components in isolation. The host supplies fictional data, file selection, translations and surrounding UI controls. Each image shows the sidebar region only.

**Desktop · 1280px**

![Desktop · 1280px](assets/front-en-desktop.png)

**Mobile · 390px**

![Mobile · 390px](assets/front-en-mobile.png)

## 🧭 Install and restore

Set SOURCE to the absolute path of a disposable copy of [b04a1049](https://github.com/pingdotgg/t3code/commit/b04a1049af3a1d33ac37f7da6d01d90894575278). Back up the four source files before editing in place. Choose one command to enable all features, replace the selection with live blue stripes, or restore the originals.

```sh
python -B patch.py apply "$SOURCE"
python -B patch.py apply "$SOURCE" --only blue ledger
python -B patch.py restore "$SOURCE"
```

Build the app after patching. In a secure context with file picker support, select Open local roles and choose the [fictional ledger](divisions.example.json). Keep private files outside the repository and served folders. Select Disconnect roles to stop.

## 🎛️ Update roles

Each row starts with role, environment ID and project ID. Use ceo and director for workspaces. Append a thread ID for lead and pm. Add one row per PM. Groups with multiple projects keep their original icons.

The flags crown, director, purple, status, blue and ledger control the crown, person with star, purple stripe, working ring replacement, blue stripe and polling respectively. With ledger enabled, edits are read every 12 seconds without rebuilding. Duplicate or malformed entries, read failures and a three-second timeout clear the roles. Background tabs may run late. Select the file again after restarting.

## 🧪 Check locally

Set EMPTY_DIRECTORY to a fresh absolute directory. The Node 24 test uses a simulated file. Full app behavior and wallpaper compatibility remain unverified.

```sh
node test.mjs
python -B test_patch.py "$SOURCE" "$EMPTY_DIRECTORY"
```

## 📄 License

[MIT and upstream notices](LICENSE)
