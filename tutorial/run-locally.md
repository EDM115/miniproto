# 1. Run it locally

Source: https://edm115.github.io/miniproto/tutorial/run-locally/

In this lesson you'll run the finished bot without connecting to Telegram. You'll see where tasks live and what Telegram receives when a button is attached to a message.

## Set up an empty folder

Use Python 3.13 or newer. These examples use [uv](https://docs.astral.sh/uv/). If you prefer pip, see [installation](https://edm115.github.io/miniproto/start/installation.md) and replace `uv run python` with the Python executable from your environment.

```sh
mkdir tea-bot
cd tea-bot
uv init --bare --python 3.14
uv add 'miniproto>=0.3,<0.4'
```

[Download checklist_bot.py](https://edm115.github.io/miniproto/examples/checklist_bot.py) into `tea-bot`. Keep the filename so the other exercises can import it. The example uses the standard library and miniproto. You don't need a database server.  
Working from the miniproto repository before the release reaches PyPI? Use `uv sync --group docs` from the repository root, then `uv run python examples/checklist_bot.py --demo`. Put the practice scripts in `examples/` so their imports work too.

## Run the demo

```sh
uv run python checklist_bot.py --demo
```

The output for layer 238 is

```text
Open tasks (2)
1. Buy tea
2. Call Sam
Inline keyboard · 2 buttons, 112 wire bytes
checklist.txt
[ ] Call Sam
```

The demo creates a temporary database, adds two tasks and marks the first one done. It serializes a real Telegram keyboard and prints the text that would go in the file. The temporary directory disappears on exit. Run it twice and the second list starts empty again.

## Make a button

Save this exercise as `try_keyboard.py` in the same folder and run `uv run python try_keyboard.py`.

```python title="try_keyboard.py"
from checklist_bot import panel
from miniproto.raw import types

text, keyboard = panel([(7, "Buy tea")])
encoded = keyboard.serialize()
decoded = types.ReplyInlineMarkup.deserialize(encoded)
button = decoded.rows[0].buttons[0]
print(text)
print(button.text, button.type.data)
assert decoded == keyboard
assert button.type.data == b"done:7"
```

You should see `Done · 7 b'done:7'` on the last line. The visible text and the callback bytes are separate. Change the label to `Buy coffee` and rerun. The button still addresses task 7.  
A **constructor** is one concrete shape of data defined by Telegram. Here `ReplyInlineMarkup` contains rows, a row contains buttons and the callback holds bytes. miniproto can serialize these objects locally because the [raw types](https://edm115.github.io/miniproto/reference/telegram/types.md) ship with the library.

## Before going online

If the import fails, check `uv run python --version` and run the command from the folder containing `checklist_bot.py`. If a keyboard type is missing, verify your [installed release](https://edm115.github.io/miniproto/start/installation.md) and use the example for that release.  
Next, [connect your bot and find your user ID](https://edm115.github.io/miniproto/tutorial/connect.md).
