---
title: "Start Here"
description: "Choose a first project, connect a bot or user account, and learn how the Python and raw Telegram APIs fit together."
slug: /start/
generated: false
---

miniproto connects Python applications directly to Telegram using MTProto. You can receive messages, call Telegram methods and move files through a single asynchronous client. The package includes a Rust extension and generated types for Telegram layer 238.

## Choose your first result

| If you want to…              | Start here                                           | What you'll need                                                  |
| ---------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------- |
| See a bot work locally       | [Run the checklist demo](../tutorial/run-locally.md) | Python 3.13 or later                                              |
| Confirm a bot login          | [Five-minute quickstart](./quickstart.md)            | An API ID, API hash and bot token                                 |
| Use an existing user account | [Phone or QR login](./authentication.md)             | Application credentials, a session key and a way to approve login |
| Call Telegram directly       | [Your first raw request](./raw-api.md)               | Application credentials                                           |
| Upgrade an older client      | [Migration guide](../project/migration.md)           | Your current version and a separate test session                  |

## Learn the client in order

1. [Install miniproto](./installation.md) and check which package Python imported.
2. [Connect a bot](./quickstart.md) and ask Telegram for its identity. The example sends no messages.
3. [Keep a login across restarts](./authentication.md). Give every account a separate encrypted session.
4. [Send a message](./high-level-operation.md) and understand its result.
5. [Call a generated method](./raw-api.md) when a high-level helper doesn't cover the operation.

If you'd like one project to carry through all of those ideas, the [eight-part bot tutorial](../tutorial/index.md) builds a private checklist with buttons and file exports.

## Find your way around

The [guides](../guides/index.md) solve a specific problem, such as a stalled update consumer or a large download. [Concepts](../concepts/index.md) explain the protocol and its limits. [Reference](../reference.md) lists signatures, fields and return types. The [engineering notes](../blog/index.md) explain the measurements behind the implementation.  
miniproto is in alpha. Pin the version you test, read the [coverage report](../concepts/protocol-coverage.md) and keep your credentials separate from example code.
