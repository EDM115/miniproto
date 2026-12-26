# Project

Source: https://edm115.github.io/miniproto/project/

## Working on an Alpha SDK

`miniproto` is in active Alpha development. Its public protocol surface, schema layer, storage behavior, native capability routing and operational defaults can change before a stable release. Use plans and deterministic tests to track local behavior; check release gates and live Telegram evidence separately.

## Project operations

- [Contributing](https://github.com/EDM115/miniproto/blob/master/CONTRIBUTING.md) points to the repository contribution policy and canonical developer command reference.
- [Release](https://edm115.github.io/miniproto/project/release.md) explains the non-mutating release gate and the boundary between checks and user-controlled publishing.
- [Changelog](https://github.com/EDM115/miniproto/blob/master/CHANGELOG.md) records changes and compatibility notes for each Alpha release.
- [Migration](https://edm115.github.io/miniproto/project/migration.md) covers the current Alpha changes most likely to affect storage, session strings, custom backends and generated raw imports.
- [Deployment](https://edm115.github.io/miniproto/project/deployment.md) covers static hosting and the NGINX documentation image. For client services, see [Production operation](https://edm115.github.io/miniproto/guides/production-operation.md).
- [Security and reporting](https://github.com/EDM115/miniproto/security/policy) links to the canonical security policy and states what not to disclose publicly.
- [Brand assets](https://edm115.github.io/miniproto/project/brand.md) describes the Packet Loom production mark and the source-to-derivative workflow.

## Codebase map

Find the owning code and test commands by topic:

- [Technology stack](https://edm115.github.io/miniproto/project/codebase/stack.md) maps runtimes, dependencies, tooling, commands and environment constraints.
- [Structure](https://edm115.github.io/miniproto/project/codebase/structure.md) maps entry points, directory ownership, generated boundaries and naming.
- [Architecture](https://edm115.github.io/miniproto/project/codebase/architecture.md) traces request/response flow, module responsibilities, repeated patterns and risks.
- [Conventions](https://edm115.github.io/miniproto/project/codebase/conventions.md) records formatting, imports, public exports, errors, logs, docs and test rules.
- [Integrations](https://edm115.github.io/miniproto/project/codebase/integrations.md) records Telegram, storage, proxy, schema, registry and hosting boundaries.
- [Testing](https://edm115.github.io/miniproto/project/codebase/testing.md) maps the offline, fake-server, native, browser, live, stress, benchmark and wheel gates.
- [Concerns](https://edm115.github.io/miniproto/project/codebase/concerns.md) tracks current release evidence gaps, fragile areas, security/performance risks and intent-versus-reality divergences.

The existing [development guide](https://edm115.github.io/miniproto/project/development.md) remains the authoritative command reference. The [faked-method ledger](https://edm115.github.io/miniproto/project/testing/faked-methods.md) records where deterministic substitutions or credential-gated validation still limit an acceptance claim.
