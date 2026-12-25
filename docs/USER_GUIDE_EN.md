# mUGGINFACE: user guide

mUGGINFACE ranks Hugging Face AI models by what your Mac can run, watches for new ones, downloads them and can work with an AI agent. Version 1.0.14, macOS 15 or later, Apple Silicon. Languages: French, English, Spanish, Italian (follows the system).

## Install

1. Download the latest version from [github.com/starbudweiser/mUGGINFACE/releases](https://github.com/starbudweiser/mUGGINFACE/releases).
2. Unzip the archive and move mUGGINFACE to Applications.
3. Open the app. It detects your Mac and queries Hugging Face for the Text, Code and Voice domains. Tick more at the top of Recommendations.

No account is needed. A Hugging Face token is only useful for restricted models.

## The window

The sidebar leads to Recommendations, Favorites, Watch, Audit, Downloads, AI agent, My hardware and Settings. The top bar shows the watch status and the Refresh button. The "m" menu bar icon shows a download's progress or the number of unread updates; its menu offers Open, Refresh now, Settings, About and Quit.

## Choosing a model

Filters: search by name, size (5, 10, 20 by default, 40, 80 GB or no limit), licenses, formats (MLX, GGUF, safetensors). Sort: best trade-off, performance, lightness, newest, popularity.

The fit compares the memory needed with usable memory (total memory minus the system reserve, 16 GB by default):

| Label | Share of usable memory |
| --- | --- |
| Smooth | up to 60% |
| Compatible | up to 85% |
| Borderline | up to 100% |
| Too heavy | above that; hidden from the list |

The score out of 10 is 62% estimated performance (size, popularity, trend, freshness) and 38% lightness. It is an estimate, not a benchmark.

A model page lists its variants with their real size. For each one you can copy the `hf download` command, send it to the agent or download it. "Recommended" marks the largest variant that fits within 85% of usable memory. The Favorite star adds the model to Favorites.

## Watch

One scan a day at the chosen time (9 a.m. by default), caught up if the Mac was asleep. The top 10 of each domain is compared with the previous one: New, Enters, Rises (two ranks or more), Removed. Notifications are optional. With "Only my domains" off, the watch covers all eight domains. With "Only if compatible" off, too-heavy models can enter the top 10 as well.

## Downloading

Downloads run one at a time, with pause and resume. The cross removes the row and, for an unfinished download, deletes the partial files.

Before downloading, the app looks for the files on your Mac (chosen folder, "AI Models", Hugging Face cache, ComfyUI, LM Studio, audit folders) and compares size and checksum. A complete model is not downloaded again; large files found are linked. Disk space is checked, then each file is verified with SHA-256 (can be turned off). No existing file is overwritten.

The app does not block a download that is too heavy for your Mac: check the variant's fit.

Storage: the folder chosen in Settings, otherwise a detected shared folder (such as "AI Models"), otherwise the app's own folder (`~/Models`, or a localized name).

## Audit

The audit lists the models in the Hugging Face cache, the models folder, Ollama, LM Studio and the folders you added. Each known model gets a verdict: Up to date, Better available (15% estimated gain or more) or Not in catalog. The workshop index is 100% when nothing better is known. The history is kept day by day.

With "Analyze with the agent", the agent writes a review from the list and your hardware, without running anything.

To update: tick the models, prepare the plan, review it, run it (Claude Code or a custom command). The app first backs up the instruction files you added; new models are installed next to the old ones. "Undo this update" restores those files and moves to the Trash the models the plan downloaded into the app's own folder. Those in a shared folder or a cache are kept.

## AI agent

Three choices: Claude Code, Claude through the API (key entered in Settings) or a custom command. You can chat about models, or send a variant to the agent: review the prompt, send it, the app queues the model for download and the agent acts with its own permissions.

## Settings

Appearance, Dock or menu bar presence, open at login, models folder, Hugging Face token, agent, confirmation before sending, updates. The system memory reserve (4 to 64 GB) and manual memory are set in My hardware.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Empty list | widen size, formats or license, then Refresh |
| Download access denied | accept the terms on the model page and enter a token |
| Claude Code not found | install the `claude` command or switch agent |
| Corrupted file (SHA-256) | the partial file is removed; resume |

## Data and license

Catalogue, favorites, downloads, audits and plans stay in `~/Library/Application Support/fr.stephan.mugginface`. Tokens are in the Keychain. Only public requests go to the Hub; what you send to an agent follows that agent's own rules.

MIT license, no warranty. Optional support: [github.com/sponsors/starbudweiser](https://github.com/sponsors/starbudweiser).
