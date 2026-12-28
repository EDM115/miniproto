# Build a private checklist bot

Source: https://edm115.github.io/miniproto/tutorial/

You send `/add Buy tea`. The bot stores the task, replies with a list and puts a **Done** button below it. A tap removes the task and edits the original message. Send `/export` and you get a UTF-8 text file you can open on your phone.  
You'll build this in one Python file, using an ordinary SQLite database and miniproto. The first exercise works offline. You only need Telegram credentials once you want to connect.

## The conversation

```text
You    /add Buy tea
Bot    Open tasks (1)
       1. Buy tea
       [ Done · 1 ]

You    /add Call Sam
Bot    Open tasks (2)
       1. Buy tea
       2. Call Sam
       [ Done · 1 ]
       [ Done · 2 ]

You    Tap Done · 1
Bot    Open tasks (1)
       2. Call Sam
       [ Done · 2 ]

You    /export
Bot    checklist.txt
       [ ] Call Sam
```

## Start where you are

| Step                                  | What you'll be able to do                                                                |
| ------------------------------------- | ---------------------------------------------------------------------------------------- |
| [1. Run it locally](https://edm115.github.io/miniproto/tutorial/run-locally.md) | Install miniproto, run the demo and see a keyboard turn into bytes.                      |
| [2. Connect your bot](https://edm115.github.io/miniproto/tutorial/connect.md)   | Create a test bot, protect its session and identify the only user allowed to control it. |
| [3. Handle commands](https://edm115.github.io/miniproto/tutorial/commands.md)   | Receive updates, reply to your own messages and add a command.                           |
| [4. Save tasks](https://edm115.github.io/miniproto/tutorial/storage.md)         | Write a SQLite transaction and avoid adding a task twice after a replay.                 |
| [5. Add Done buttons](https://edm115.github.io/miniproto/tutorial/buttons.md)   | Build typed Telegram markup, answer a callback and edit a message.                       |
| [6. Export a file](https://edm115.github.io/miniproto/tutorial/export.md)       | Send bytes as a document and check how non-ASCII text survives the trip.                 |
| [7. Test a restart](https://edm115.github.io/miniproto/tutorial/testing.md)     | Simulate updates and callbacks, then check what happens after a crash.                   |
| [8. Run it reliably](https://edm115.github.io/miniproto/tutorial/deploy.md)     | Handle overload, server waits, shutdown and credentials.                                 |

[Download checklist_bot.py](https://edm115.github.io/miniproto/examples/checklist_bot.py) or [read the complete source](https://edm115.github.io/miniproto/tutorial/source.md). The lessons use this same file. Each local exercise runs beside it, so you can experiment without restarting a real bot.

## What you need

You should know how to run a Python file and define a function. When you see `await`, the function can pause while Telegram or a worker finishes. Other work can run in that time. The course introduces the Telegram concepts as you use them.  
Use a private test bot and non-sensitive sample data. Its Telegram session is encrypted. The example task list and any exported files are ordinary plaintext.  
**Start with [the offline demo](https://edm115.github.io/miniproto/tutorial/run-locally.md).**
