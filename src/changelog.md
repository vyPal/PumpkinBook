# API changelog

> [!WARNING]
> **Rebuild for v0.2 and WASI 0.3.** Pumpkin removed the v0.1 host on December 10 and the WASI 0.2 bindings on December 11. See the [migration guide](./api-versions.md).

> [!WARNING]
> **Earlier v0.2 components can also need a rebuild.** The event callback now borrows a resource, protection event records have new fields, and the Java and Bedrock packet bindings changed. Match the [pinned sources](./introduction.md#source-commits-this-book-is-verified-against).

## WIT changes since November 5

- 2026-12-12 [`87a544a5d`](https://github.com/Pumpkin-MC/Pumpkin/commit/87a544a5d4638bd959aede4e3bea71ac2b19e22f) Added `entity.get-body-yaw` so you can read body rotation separately from the facing direction.
- 2026-12-11 [`206526e09`](https://github.com/Pumpkin-MC/Pumpkin/commit/206526e098ed6eb4d78e10e59ac62061629ecfcb) Updated the Java bindings and vanilla registries for Minecraft 26.4.
- 2026-12-10 [`78a398a07`](https://github.com/Pumpkin-MC/Pumpkin/commit/78a398a077bf4dbc74e42f718a9b042478a47a65) Removed v0.1. The default Rust SDK and Wasm host now use the v0.2 world.
- 2026-12-10 [`39f5c3887`](https://github.com/Pumpkin-MC/Pumpkin/commit/39f5c38879d20468e0a39d303f8a29ff20937714) Added `block-destroy-event`, world and position context for protection checks, affected block lists, shooter and interaction details, and `create-world-with-seed`.
- 2026-12-09 [`1fbe8ff30`](https://github.com/Pumpkin-MC/Pumpkin/commit/1fbe8ff3029e64564152a4c6390ad33199524c63) Updated Bedrock packet bindings for 1.26.70.
- 2026-12-05 [`41e56d94f`](https://github.com/Pumpkin-MC/Pumpkin/commit/41e56d94f210d3b23b2d9da42a064fe2d133f402) Added server tick controls, shutdown, command refresh, item and entity helpers, chunk operations and additional event records.
- 2026-11-26 [`2b573c1a0`](https://github.com/Pumpkin-MC/Pumpkin/commit/2b573c1a0c65207ec2a6a4082747adb736d06396) Changed `handle-event` to accept a borrowed resource. Use typed getters and setters. Notification handlers have read-only access.
- 2026-11-24 [`7784c3e75`](https://github.com/Pumpkin-MC/Pumpkin/commit/7784c3e750c5ce74aa08d546a282f9b4c7dfdf92) Separated command input (`PlayerCommandPreprocessEvent`) from the advertised command list (`PlayerCommandSendEvent`).
- 2026-11-21 [`a9911664a`](https://github.com/Pumpkin-MC/Pumpkin/commit/a9911664a99f4281f040221f60236e2170b27b35) Added cancellable `PlayerTransferEvent` with the destination host and port.
- 2026-11-14 [`7df7220e9`](https://github.com/Pumpkin-MC/Pumpkin/commit/7df7220e93b1bb8aea464d9caf9e79e5c25822b9) Reverted the accidental change to the retired ABI. The v0.2 translation hooks remain.
- 2026-11-14 [`cc64f12a3`](https://github.com/Pumpkin-MC/Pumpkin/commit/cc64f12a33effcef552dcc49cd1d7615bf714990) Added Java and Bedrock version registration, connection packet events and raw packet support for protocol translation.
- 2026-11-12 [`5b2025ed2`](https://github.com/Pumpkin-MC/Pumpkin/commit/5b2025ed27f11dfa269eeca15af0e82a27759f11) Expanded player, item, scoreboard, entity, chunk and world APIs, including score queries and registry tags.
- 2026-11-11 [`68b337052`](https://github.com/Pumpkin-MC/Pumpkin/commit/68b337052e19442719d020630c5267a96168aa95) Added `server.get-all-permissions` for inspecting registered permission nodes.
- 2026-11-07 [`ddd13a220`](https://github.com/Pumpkin-MC/Pumpkin/commit/ddd13a22052767dcd6fbe461bf659e3a1455f7ab) Added Bedrock mount equipment packet data, including the slot description as NBT.

## Server and SDK changes outside the WIT

The host now uses a concurrent component store. The Rust SDK accepts async callbacks, registers custom AI goals and provides typed event access. Native WIT plugins also have a loader. The examples here target Wasm.

- 2026-12-13 [`44e9d2282`](https://github.com/Pumpkin-MC/Pumpkin/commit/44e9d228220d8864e0fb7343874590cd55e11581) use the world spawn dimension for spawn protection and player spawning (#4935)
- 2026-12-12 [`0e1fa04a3`](https://github.com/Pumpkin-MC/Pumpkin/commit/0e1fa04a3762c8eb554212fd8c82939344434611) fire PlayerInteractEntityEvent on the Attack packet (#4906)
- 2026-12-11 [`417e282b3`](https://github.com/Pumpkin-MC/Pumpkin/commit/417e282b3db96b26c26622503dfca7a7f21986ae) remove WASI 0.2 host bindings (#4899)
- 2026-12-10 [`a28a4d071`](https://github.com/Pumpkin-MC/Pumpkin/commit/a28a4d07153067f225cbf14799f965f57205fa1e) lighting engine flood, shape occlusion, and sky cut height (#3238)
- 2026-12-10 [`e908d6fa7`](https://github.com/Pumpkin-MC/Pumpkin/commit/e908d6fa759aa9dfe9ef40b2917a9104a4c92c80) flush dirty block entities before chunk save and unload (#4857)
- 2026-12-08 [`64eed118f`](https://github.com/Pumpkin-MC/Pumpkin/commit/64eed118ff91d30ec0cb264e8f39eed68a8ded7d) vanilla parity for vindicator (#4801)
- 2026-12-07 [`ec0f85f34`](https://github.com/Pumpkin-MC/Pumpkin/commit/ec0f85f34175e7ed1ed5dff40577b77399d19602) exercise Wasm component draining on shutdown (#4804)
- 2026-12-05 [`ada412f8f`](https://github.com/Pumpkin-MC/Pumpkin/commit/ada412f8f30d5c6cabcce5492794ea8a26dfd2d7) add native WIT runtime and host loader (#4748)
- 2026-12-02 [`e70ebc8de`](https://github.com/Pumpkin-MC/Pumpkin/commit/e70ebc8ded2453b168622518faaba1cab52cb2ce) support structure spawn overrides and fix mob spawner parity (#4802)
- 2026-11-30 [`b03d8a4d0`](https://github.com/Pumpkin-MC/Pumpkin/commit/b03d8a4d018a839979abc87568dc095033a5204f) port vanilla minecart behavior (2nd) (#4742)
- 2026-11-29 [`80e5c0bdf`](https://github.com/Pumpkin-MC/Pumpkin/commit/80e5c0bdfa2f36ee96263a339459918af0d61f9e) register the reentry scope before spawning a blocking host call (#4162)
- 2026-11-29 [`dd40298a2`](https://github.com/Pumpkin-MC/Pumpkin/commit/dd40298a261e6be747c1e2fe2fe4c961a392e118) include players in get_nearby_entities (#4605)
- 2026-11-28 [`17c054241`](https://github.com/Pumpkin-MC/Pumpkin/commit/17c0542410000d47ddf37da2ac535b13b930688c) make plugin load, reload and unload race-free (#3355)
- 2026-11-28 [`8cdbfbcd0`](https://github.com/Pumpkin-MC/Pumpkin/commit/8cdbfbcd0b7b976d1883ac2963884d134b32f97f) allow /effect give and clear to target living entities (#4669)
- 2026-11-28 [`6cabc0189`](https://github.com/Pumpkin-MC/Pumpkin/commit/6cabc0189f98d7c51a3e8a1422315e1841b24e26) map WIT sounds to pumpkin-data sounds by index (#4160)
- 2026-11-28 [`ccece3b92`](https://github.com/Pumpkin-MC/Pumpkin/commit/ccece3b92e11df9df2cb4ef343d9d8fc10c5296a) pass game-profile command arguments to wasm plugins (#4150)
- 2026-11-28 [`5cba962bb`](https://github.com/Pumpkin-MC/Pumpkin/commit/5cba962bb6146209b3a32c4e01c524de985936b7) apply set-block-entity-nbt to a loaded block entity (#4161)
- 2026-11-28 [`baf84cbbd`](https://github.com/Pumpkin-MC/Pumpkin/commit/baf84cbbdcc62c1da502350ff50fba15de687d90) run wasm command suggestions on the server runtime (#4149)
- 2026-11-26 [`9b4c00eab`](https://github.com/Pumpkin-MC/Pumpkin/commit/9b4c00eab828504d73d3da4e449a0669e13a242b) upgrade in-game testing system (#4480)
- 2026-11-26 [`032332feb`](https://github.com/Pumpkin-MC/Pumpkin/commit/032332febfc7795a8ee3e5bab25ecd7627920451) add v0.2 guest SDK (#4606)
- 2026-11-25 [`e29f4b585`](https://github.com/Pumpkin-MC/Pumpkin/commit/e29f4b585154e7b1645bc3407bf9eeec77dd009c) keep the chunk tags this server does not model (#3707)
- 2026-11-25 [`d50cfcb00`](https://github.com/Pumpkin-MC/Pumpkin/commit/d50cfcb006d1bb64daee6c7254d390cc43364c5e) verify plugin signatures against the trusted key only (#3914)
- 2026-11-16 [`fd3bb125a`](https://github.com/Pumpkin-MC/Pumpkin/commit/fd3bb125a427bf35a3919c57b45a7d29ad51f8b8) complete 26.3 item data component codegen, codecs, and runtime parity
- 2026-11-13 [`f7e4339b4`](https://github.com/Pumpkin-MC/Pumpkin/commit/f7e4339b4bd1cb339a2d044c7d84bf130e2a9957) bound out-of-range enchantment levels (#4572)
- 2026-11-12 [`c48fa2510`](https://github.com/Pumpkin-MC/Pumpkin/commit/c48fa2510c7f22aa146d1e6c9caf062800099fdd) resolve Rust 1.100 lints and replace cargo-machete (#4571)
- 2026-11-12 [`ba093c85a`](https://github.com/Pumpkin-MC/Pumpkin/commit/ba093c85af3021087fee986f66ed18153e7ce495) free the text component passed in a fixed number format (#4554)
- 2026-11-12 [`0dceae375`](https://github.com/Pumpkin-MC/Pumpkin/commit/0dceae375b37ea87eceec36a33eba2d01dcda76c) queue Java packets from host calls instead of waiting for the client (#4553)
- 2026-11-12 [`eeb33da00`](https://github.com/Pumpkin-MC/Pumpkin/commit/eeb33da00074cd0127048e194aa13064d5a67c57) decode received packets by connection state (#4549)
- 2026-11-12 [`0f27d7ed9`](https://github.com/Pumpkin-MC/Pumpkin/commit/0f27d7ed9316bfc93d67102c65be135711cedebb) report plugin binding language in heartbeats
- 2026-11-11 [`0293ddbda`](https://github.com/Pumpkin-MC/Pumpkin/commit/0293ddbdac8eb6a3366b89e44d70d0db5d756330) add crashlytics reporting and metadata signature proof
- 2026-11-09 [`0a35a87c3`](https://github.com/Pumpkin-MC/Pumpkin/commit/0a35a87c3a0a4dd7a21e8f08ac67849656759a51) use Weak references for entity cycles and AI targets
- 2026-11-08 [`3ea7d2816`](https://github.com/Pumpkin-MC/Pumpkin/commit/3ea7d281654a03fdc4f4fee43734c098acd1fb52) vanilla parity for cat (#4493)

## Earlier v0.2 changes


### 2026-10-29 to 2026-11-02 · Bedrock 26.60 and more Bedrock packets

[`68d1217`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/68d1217) (pull request #4407), [`c3af8a6`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/c3af8a6) (#4428), [`7876442`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/7876442), [`51dbdc7`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/51dbdc7), and before them [`c30a96e`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/c30a96e) and [`182c4c8`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/182c4c8) (2026-10-23).

- **Changed (v0.2 Bedrock packets):** ported to Bedrock 1.26.60, with packets added for resource pack streaming, block actor data and sign editing, cursor item drags, item stack requests, container properties, entity equipment and entity links. One Java packet record was added too.
- **Breaking:** raw packet users of v0.2.

### 2026-10-30 · [`15d751b`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/15d751b) · protocol `i8` fields are `s8`

Pull request #4413.

- **Changed (v0.2 packets):** about thirty Java and Bedrock packet fields that the protocol encodes as a signed byte were declared with the wrong integer type. They are now `s8`.
- **Breaking:** raw packet users of v0.2.

### 2026-10-29 · [`27401e3`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/27401e3) · mob AI event details

Pull request #4107.

- **Added (v0.2):** `entity-toggle-sit-event` (`entity-id`, `sitting`, `cancelled`), fired when a tameable mob sits down or stands up.
- **Changed (v0.2):** `entity-target-event-data` gained `reason: target-reason` (closest player, attacked, owner attacked, angry, forgot target, and so on), and `entity-breed-event-data` gained `experience`.
- **Breaking:** yes, for every v0.2 plugin built earlier.

### 2026-10-26 · [`332fd86`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/332fd86) · more player and inventory API

Described as "Bukkit parity".

- **Added (v0.2):** inventory helpers (`add-item`, `remove-matching`, `contains-at-least`, `first-empty`, `has-space-for`, `give-item`, cursor item access, storage and armor contents), item stack helpers (damage, unbreakable, repair cost, item model, enchantment glint), player methods (`perform-command`, `chat`, custom chat completions, `look-at`, sneaking and sprinting, sleeping, `close-inventory`, `drop-item`, post effects), world methods (`is-chunk-loaded`, `break-block`, `drop-item-naturally`, `spawn-experience-orb`, entity lookup by id, UUID and box), item entity access, and `get-score`/`get-objectives` on scoreboards.
- **Breaking:** no, additions only.

### 2026-10-16 · [`deb215c`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/deb215c) · async ABI

Pull request #3713.

- **Changed (v0.2):** every plugin export except `init-plugin` and `metadata` is now an `async func` (`on-load`, `on-unload`, `handle-event`, `handle-command`, `handle-task`, `handle-ipc-message`, the AI goal and world generation callbacks). Host calls that may wait on the server became `async` too, among them `send-ipc-message`, `set-gamemode` and most inventory and item stack writes.
- **Changed (v0.2):** `command-sender.has-permission` no longer takes a `server` argument.
- **Documented:** `get-metadata` must not call into the host, and `init-plugin` only wires up the plugin, so setup that needs host calls belongs in `on-load`.
- **Breaking:** yes, for every v0.2 plugin. A toolchain targeting v0.2 now needs component-model async support throughout.

### 2026-10-16 · [`79cc4f0`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/79cc4f0) · v0.2 code generation

Pull request #4074.

- **Changed:** the code generator now only produces v0.2.
- **Added (v0.2):** a placeholder enum `inexpressible-host-type` in `common.wit`, used where a server type has no WIT equivalent yet, and adjustments to several v0.2 packet records.
- **Breaking:** raw packet users of v0.2.

### 2026-10-04 · [`de0cfdb`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/de0cfdb) · GameTest interface

Pull request #3770.

- **Added** `gametest.wit`: an interface for registering in-game tests, simulated players and test sequences, plus the callback interface `gametest-callbacks` that the server calls back into.
- **Added** to the v0.2 plugin world: `import gametest` and `export gametest-callbacks`. Every v0.2 plugin must now export the callbacks, even if it never uses GameTest, and one of them is an `async` function.
- **Not usable yet.** The host methods all return a "not implemented" error, and a failing host call kills the plugin that made it.
- **Breaking:** Anything built against v0.2 before this commit needs the new export.

### 2026-09-29 · [`8e38811`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/commit/8e38811)

Created the `v0.2` directory and the `pumpkin:plugin@0.2.0` package.
