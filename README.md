<div align="center">

<img src="assets/header.svg" alt="M3 Code Divisions" width="840">

<h1>M3 Code Divisions</h1>

<p><a href="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml"><img src="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml/badge.svg?branch=main" alt="Role checks"></a> <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.12-27639d" alt="Python 3.12"></a> <a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-24-326c44" alt="Node.js 24"></a></p>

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

After applying the patch, follow the [pinned build definition](https://github.com/pingdotgg/t3code/blob/b04a1049af3a1d33ac37f7da6d01d90894575278/package.json). From the upstream root with pnpm 12.14.0, run `pnpm install --frozen-lockfile` followed by `pnpm run build`. Rebuild after restoring too.

## 🔎 Set up a private ledger

The [sample](divisions.example.json) uses fictional IDs. Rows that do not match your IDs show no role icon or stripe.

1. Copy the sample outside the repository and all served folders. Remove unused rows.
2. Open an authorized thread in a local development build. In browser DevTools Sources, break at the `useDivisionStripe` call in `SidebarThreadRow.tsx`. Trigger a row render and confirm the title. Copy only `thread.environmentId`, `thread.projectId` and `thread.id` into columns 2–4 of the private row, in that order. Display names and paths will not match.
3. For a workspace, inspect `group.memberProjects` in `DivisionWorkspaceIcon`. When it has exactly one member, use that member’s `environmentId` and `id` in columns 2 and 3. Omit column 4. Remove breakpoints and resume execution. Never save or share entire objects or credentials.
4. Save as UTF-8 JSON. In a secure context with file picker support, select **Open local roles** and choose your private copy. Check the intended rows. Select **Disconnect roles** to stop.

## 🎛️ Update roles

Each row starts with role, environment ID and project ID. Use ceo and director for workspaces. Append a thread ID for lead and pm. Add one row per PM. Groups with multiple projects keep their original icons.

The flags crown, director, purple, status, blue and ledger control the crown, person with star, purple stripe, working ring replacement, blue stripe and polling respectively. With ledger enabled, edits are read every 12 seconds without rebuilding. Duplicate or malformed entries, read failures and a three-second timeout clear the roles. Background tabs may run late. Select the file again after restarting.

## 🧪 Check locally

Set EMPTY_DIRECTORY to a fresh absolute directory. The Node 24 test uses a simulated file. Full app behavior remains unverified.

## 🎬 Wallpaper compatibility

We tested the roles patch `29ba983` with the video wallpaper patch `f3b0a34` in both orders, with and without an existing wallpaper script. All four file tests covered dry run, application, reapplication, restoring one patch while retaining the other, and byte-for-byte restoration of the original files.

At 390 px, we loaded the saved web builds in a local test page with isolated sidebar components and fictional data. Mobile video played, the initial still image loaded, and one purple and two blue stripes appeared. Opening the list hid the conversation. Both the close button and a tap on the backdrop returned to it. The script fixture used two separately generated sample images. We did not test timed image rotation or the full upstream app.

```sh
node test.mjs
python -B test_patch.py "$SOURCE" "$EMPTY_DIRECTORY"
```

## 📄 License

[MIT and upstream notices](LICENSE)
