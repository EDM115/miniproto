---
title: "The complete bot"
description: "Download the tested Python program for the tutorial and inspect its handlers, SQLite storage, keyboard and export code."
slug: /tutorial/source/
generated: false
next: false
---

[Download checklist_bot.py](../../examples/checklist_bot.py) and run `uv run python checklist_bot.py --demo` from the directory containing it. This mode works without Telegram. The [first lesson](./run-locally.md) covers installation and the [second lesson](./connect.md) sets up private access.  
The program uses `Checklist.change()` for the data, `panel()` for the keyboard, `handle()` for commands and `handle_button()` for taps. `serve()` owns the connection. `demo()` runs locally. The source below comes from the same file as the download.

## checklist_bot.py

<!-- include checklist_bot.py -->
