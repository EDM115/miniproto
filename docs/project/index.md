---
title: Project
description: Contribution, release, migration, deployment and security-reporting entry points for miniproto.
slug: /project/
generated: false
---

## Working on an Alpha SDK

`miniproto` is in active Alpha development. Its public protocol surface, schema layer, storage behavior, native capability routing and operational defaults can change before a stable release. Use plans and deterministic tests to track local behavior; check release gates and live Telegram evidence separately.

## Project operations

- [Contributing](https://github.com/EDM115/miniproto/blob/master/CONTRIBUTING.md) points to the repository contribution policy and canonical developer command reference.
- [Release](./release.md) explains the non-mutating release gate and the boundary between checks and user-controlled publishing.
- [Changelog](https://github.com/EDM115/miniproto/blob/master/CHANGELOG.md) records changes and compatibility notes for each Alpha release.
- [Migration](./migration.md) covers the current Alpha changes most likely to affect storage, session strings, custom backends and generated raw imports.
- [Deployment](./deployment.md) covers static hosting and the NGINX documentation image. For client services, see [Production operation](../guides/production-operation.md).
- [Security and reporting](https://github.com/EDM115/miniproto/security/policy) links to the canonical security policy and states what not to disclose publicly.
- [Brand assets](./brand.md) describes the Packet Loom production mark and the source-to-derivative workflow.

## Codebase map

Find the owning code and test commands by topic:

- [Technology stack](../codebase/STACK.md) maps runtimes, dependencies, tooling, commands and environment constraints.
- [Structure](../codebase/STRUCTURE.md) maps entry points, directory ownership, generated boundaries and naming.
- [Architecture](../codebase/ARCHITECTURE.md) traces request/response flow, module responsibilities, repeated patterns and risks.
- [Conventions](../codebase/CONVENTIONS.md) records formatting, imports, public exports, errors, logs, docs and test rules.
- [Integrations](../codebase/INTEGRATIONS.md) records Telegram, storage, proxy, schema, registry and hosting boundaries.
- [Testing](../codebase/TESTING.md) maps the offline, fake-server, native, browser, live, stress, benchmark and wheel gates.
- [Concerns](../codebase/CONCERNS.md) tracks current release evidence gaps, fragile areas, security/performance risks and intent-versus-reality divergences.

The existing [development guide](./development.md) remains the authoritative command reference. The [faked-method ledger](testing/faked-methods.md) records where deterministic substitutions or credential-gated validation still limit an acceptance claim.
