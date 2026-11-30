---
title: A Python client core for Telegram MTProto
description: Connect to Telegram from Python, receive updates and transfer media with miniproto.
slug: /
template: splash
generated: false
hero:
  title: A Python client core for Telegram MTProto
  tagline: Send messages, stream media and receive updates from Python with a Rust-accelerated MTProto client.
  actions:
    - text: Five-minute quickstart
      link: ./start/quickstart/
      variant: primary
    - text: Browse the raw API
      link: ./reference/telegram/functions/
      variant: secondary
---

## Use miniproto

<div class="mp-journeys">
  <a href="./start/quickstart/"><strong>Connect a bot</strong><span>Start an in-memory session and retrieve your bot's identity.</span></a>
  <a href="./start/authentication/"><strong>Sign in a user</strong><span>Handle Telegram's login code and optional two-step password.</span></a>
  <a href="./guides/media/"><strong>Transfer files</strong><span>Upload, stream or resume downloads within your byte budget.</span></a>
  <a href="./guides/updates/"><strong>Receive updates</strong><span>Consume events in order and recover gaps after a disconnect.</span></a>
</div>

## Reference

<div class="mp-reference-links">
  <a href="./reference/python/miniproto/"><strong>Python reference</strong><span>Classes, methods and configuration options.</span></a>
  <a href="./reference/telegram/"><strong>Telegram reference</strong><span>Requests, constructors, results and RPC errors.</span></a>
  <a href="./reference/rust/miniproto-native/"><strong>Rust reference</strong><span>Native functions for encryption, framing and TL encoding.</span></a>
</div>

<style>
  .mp-journeys, .mp-reference-links { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; margin-block: 2rem 4rem; }
  .mp-journeys a, .mp-reference-links a { display: block; padding: 1.3rem; border: 1px solid var(--mp-seam-strong); border-radius: 0.9rem; background: var(--mp-surface-raised); text-decoration: none; }
  .mp-journeys strong, .mp-reference-links strong { display: block; color: var(--sl-color-white); font-family: var(--mp-display-font); font-size: 1.05rem; }
  .mp-journeys span, .mp-reference-links span { display: block; margin: 0.65rem 0 0; color: var(--mp-text-soft); line-height: 1.55; }
  .mp-journeys a:hover, .mp-reference-links a:hover { border-color: var(--mp-lime); }
  @media (max-width: 52rem) { .mp-journeys, .mp-reference-links { grid-template-columns: 1fr; } }
</style>
