# Start Here

Source: https://edm115.github.io/miniproto/start/

miniproto connects Python applications directly to Telegram using MTProto. You can receive messages, call Telegram methods and move files through a single asynchronous client. The package includes a Rust extension and generated types for Telegram layer 238.

## Choose your first result

| If you want to…              | Start here                                           | What you'll need                                                  |
| ---------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------- |
| See a bot work locally       | [Run the checklist demo](https://edm115.github.io/miniproto/tutorial/run-locally.md) | Python 3.13 or later                                              |
| Confirm a bot login          | [Five-minute quickstart](https://edm115.github.io/miniproto/start/quickstart.md)            | An API ID, API hash and bot token                                 |
| Use an existing user account | [Phone or QR login](https://edm115.github.io/miniproto/start/authentication.md)             | Application credentials, a session key and a way to approve login |
| Call Telegram directly       | [Your first raw request](https://edm115.github.io/miniproto/start/raw-api.md)               | Application credentials                                           |
| Upgrade an older client      | [Migration guide](https://edm115.github.io/miniproto/project/migration.md)           | Your current version and a separate test session                  |

## Learn the client in order

1. [Install miniproto](https://edm115.github.io/miniproto/start/installation.md) and check which package Python imported.
2. [Connect a bot](https://edm115.github.io/miniproto/start/quickstart.md) and ask Telegram for its identity. The example sends no messages.
3. [Keep a login across restarts](https://edm115.github.io/miniproto/start/authentication.md). Give every account a separate encrypted session.
4. [Send a message](https://edm115.github.io/miniproto/start/high-level-operation.md) and understand its result.
5. [Call a generated method](https://edm115.github.io/miniproto/start/raw-api.md) when a high-level helper doesn't cover the operation.

If you'd like one project to carry through all of those ideas, the [eight-part bot tutorial](https://edm115.github.io/miniproto/tutorial.md) builds a private checklist with buttons and file exports.

## Find your way around

The [guides](https://edm115.github.io/miniproto/guides.md) solve a specific problem, such as a stalled update consumer or a large download. [Concepts](https://edm115.github.io/miniproto/concepts.md) explain the protocol and its limits. [Reference](https://edm115.github.io/miniproto/reference.md) lists signatures, fields and return types. The [engineering notes](https://edm115.github.io/miniproto/blog.md) explain the measurements behind the implementation.  
miniproto is in alpha. Pin the version you test, read the [coverage report](https://edm115.github.io/miniproto/concepts/protocol-coverage.md) and keep your credentials separate from example code.
