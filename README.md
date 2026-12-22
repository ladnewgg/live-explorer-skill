# live-explorer

A Claude Code skill for teams of agents that build against an existing live system: a web app in a logged-in browser, a phone, a test account.

One agent, the explorer, owns the live system. The others ask it questions through a folder of Markdown files, go on with a provisional behaviour, and receive a measured answer. The main session launches the explorer, so there is never more than one.

## Install

Copy or symlink `live-explorer/` into `~/.claude/skills/`. The queue script needs Python 3.8 or later.

## Use

- "Set up a live explorer for this project, the original app is open in the test browser."
- "Which questions are waiting for the explorer?"

It works alone, or with [night-shift](https://github.com/ladnewgg/night-shift-skill) for long unattended runs.

The skill grants no permission by itself: you state what the explorer may do on the live system. Use a dedicated test account.

## Status

Drawn from a real project where three questions made the full round trip. The packaged skill itself has not yet been used on a second project.
