<div align="center">

<img src="assets/header.svg" alt="M3 Code Divisions" width="840">

<h1>M3 Code Divisions</h1>

<p><a href="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml"><img src="https://github.com/Sunwood-ai-labs/m3code-divisions/actions/workflows/ci.yml/badge.svg?branch=main" alt="Role checks"></a> <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.12-27639d" alt="Python 3.12"></a> <a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-24-326c44" alt="Node.js 24"></a></p>

<p><a href="README.md"><img src="https://img.shields.io/badge/English-263554" alt="English"></a> <a href="README.ja.md"><img src="https://img.shields.io/badge/日本語-6745a1" alt="日本語"></a></p>

</div>

See who owns each AI project and which threads need attention. The crown marks the CEO workspace, purple marks directors, and blue marks project managers.

<p align="center"><img src="assets/front-en-mobile.png" width="390" alt="Speech AI and Developer tools grouped by division, with completed caption work and a voice search usage limit"></p>

**Mobile · 390 × 684**  Divisions adds the roles and groups. The video wallpaper patch supplies the translucent list. An optional third patch hides the Plugins button.

![Desktop review thread about duplicate comments beside the division list and timestamps](assets/front-en-desktop.png)

**Desktop · 1280 × 928**  Only Divisions is installed. We dragged the sidebar edge from 255 to 396 px. The standard Plugins button remains visible. Both captures use the actual web app in isolation with fictional projects, conversations and states supplied by a test connection.

## 🧭 Install and set up the sidebar

Set `SOURCE` to the absolute path of a clean working copy of [b04a1049](https://github.com/pingdotgg/t3code/commit/b04a1049af3a1d33ac37f7da6d01d90894575278). Back it up first. The patch edits four source files in place. Run this from the Divisions repository root.

```sh
python -B patch.py apply "$SOURCE"
```

For the mobile example, optionally save the [hide Plugins patch](https://github.com/Sunwood-ai-labs/m3code-hide-plugins-button-patch/blob/35488f8bca2cb57449a08ea8d76cdb35cec48407/patches/hide-plugins-button.patch) and run `git apply --check` then `git apply` with that file from the upstream root before building. In that root, use pnpm 12.14.0 to run `pnpm install --frozen-lockfile` followed by `pnpm run build`. Apply wallpaper after the build.

1. Choose the built-in **Iris** theme in dark mode. Include all projects and all environments.
2. Under **Settings → Labs**, turn **Boring sidebar (group by project)** on and **Two-line folder rows** off.
3. After loading a ledger, select a division heading to collapse or expand it. Its count shows the number of projects.

## 🔎 Connect your own ledger

Replace the fictional IDs in the [example ledger](divisions.example.json) with the IDs of your projects.

1. Copy the sample outside the repository and all served folders. Remove unused rows.
2. Open an authorized thread in a local development build. In browser DevTools Sources, break at the `useDivisionStripe` call in `SidebarThreadRow.tsx`. Trigger a row render and confirm the title. Copy only `thread.environmentId`, `thread.projectId` and `thread.id` into columns 2–4 of the private row, in that order. Display names and paths will not match.
3. For a workspace, inspect `group.memberProjects` in `DivisionWorkspaceIcon`. When it has exactly one member, use that member’s `environmentId` and `id` in columns 2 and 3. Omit column 4. Remove breakpoints and resume execution. Never save or share entire objects or credentials.
4. Save UTF-8 JSON where the phone’s file browser can reach it. Use **Open local roles** beside search, choose the file, then use **Disconnect roles** to remove it.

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

A `division` row takes an environment ID, project ID and division name. Matching names group together in first-seen order. Leave the CEO project outside divisions to put it first. Unclassified projects keep their normal rows. `director` adds the person and star to a project. `lead` and `pm` mark the thread in column four with purple and blue bands.

The optional fifth division field accepts `folder/code/book/boxes/palette/globe`. For initials, omit it on a project without a role icon. Under **Project icon → Choose icon → Monogram**, choose letters and a color, then **Save icon**. Leave ordinary progress threads out of the ledger. Green Done means an unread completion. Yellow Limited indicates a usage limit. The app supplies times and states.

Browsers with file handles reread the ledger every 12 seconds. Other browsers use a one-time file input. Disconnect and reselect after editing on those phones. Reselect after restarting. Duplicate or malformed rows, files over 2 MiB, read failures or a three-second timeout clear the role display.

## 🎬 Recreate the mobile night sky

Use [wallpaper b81e8a32](https://github.com/Sunwood-ai-labs/t3code-wallpaper/tree/b81e8a32b3a39b4613b3ad30b5766a384616cbe8) on `feat/mobile-list-contrast` as the configuration reference. The settings are also on `main` at `822d1f8`. The screenshot used a preview build. Its byte identity with either revision has not been verified.

1. Follow the night-sky recipe in the wallpaper README. Generate desktop `night.mp4` and phone `night-sky-mobile.mp4` from the bundled `wallpaper.jpg` in the wallpaper repository root.
2. Save the recipe’s JSON beside them as `demo.json`. Verify the values below. You create all three files. The bundled `config.json` uses different settings. `samples/sample-video.mp4` and `samples/sample-video-mobile.mp4` are generic examples.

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

After building, run these commands from the wallpaper repository root. Open the mobile list and check that the video plays and the conversation behind the list is hidden.

```sh
node patch.mjs "$SOURCE" apply --config demo.json
node patch.mjs "$SOURCE" check --config demo.json
```

## 🛠️ Upgrade, restore and compatibility

Existing four-role ledgers still work. Back up the ledger and source. Restore with the old `patch.py` before applying the new version. If an unknown change is rejected, stop and inspect the diff. Keep the hash checks enabled.

To undo the optional steps, run `node patch.mjs "$SOURCE" restore --config demo.json` from the wallpaper repository, then use `git apply -R` with the Plugins patch in the upstream root. Finally run `python -B patch.py restore "$SOURCE"` from this repository and rebuild upstream.

On a separate copy of the pinned source we applied Divisions, then [archive search 9fbfdc2](https://github.com/Sunwood-ai-labs/m3code-archive-search-patch/blob/9fbfdc2f23af98f4c7451b297e6a8d2647204582/patches/archive-search.patch). After reversing archive search with `git apply -R` and restoring Divisions, all 15 affected files matched their original SHA256 hashes. We did not test archive search at runtime.

## 🧪 Local checks

Use absolute paths to a clean unpatched source copy and an empty test directory. The Node 24 test simulates file updates.

```sh
node test.mjs
python -B test_patch.py "$SOURCE" "$EMPTY_DIRECTORY"
```

## 📄 License

[MIT and upstream notices](LICENSE)
