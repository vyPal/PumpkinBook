# Plugin API versions

> [!WARNING]
> Pumpkin loads **v0.2 plugins only**. A v0.1 component needs to be ported and rebuilt. Changing its metadata alone leaves incompatible imports and callbacks.

The server checks the version on the component's `pumpkin:plugin/metadata` export. It accepts the `0.2.x` series and then checks that the component matches the host interfaces. The Rust SDK targets `pumpkin:plugin@0.2.0`. Cargo's package version follows Pumpkin releases, and the version in your own `PluginMetadata` identifies your plugin release.

## Porting a Rust plugin

1. Match your `pumpkin-plugin-api` revision to your server and target `wasm32-wasip3`. The host links WASI 0.3. See [Creating a new plugin](./plugin-101/creating-plugin.md).
2. Keep `Plugin::new` and `metadata` synchronous. Return a pure metadata snapshot without calling the host. Move setup into `async fn on_load`. Make unload, IPC, command, suggestion, event, AI and generation callbacks async too.
3. Use the [host call index](./advanced/host-calls.md) to look up new and async functions in the [WIT](./introduction.md#source-commits-this-book-is-verified-against). Await an `async func` and pass owned strings and lists where required. For example, use `sender.has_permission("example:use".into()).await`. Constructors, event registration and `sender.send_message(text)` stay synchronous.
4. Use [EventRef](./plugin-101/event-handlers.md) to read and write a live event. Only blocking handlers can write. For [scheduled work](./plugin-101/task-scheduler.md), use a free function that takes a closure returning a future.
5. Review state shared between callbacks. A second callback can run while the first awaits a host operation. Drop locks and mutable borrows before awaiting.
6. Build in release mode and test the resulting component on your target server. Rebuild when the [changelog](./changelog.md) shows a change to an interface you import or export.

## Generating bindings in other languages

Generate the `plugin` world from the pinned `v0.2` directory with a toolchain supporting component-model async and WASI 0.3. Include all required exports, even callbacks you never register. The Rust SDK generates these with `register_plugin!`.

### GameTest callbacks { data-since=0.2 data-status=unimplemented }

The world includes `gametest-callbacks` and the SDK provides registration helpers. The Wasm host still returns implementation errors for GameTest operations.

## Reading the badges

A *since* badge records when an item first appeared. Entries marked *since v0.1* are still available in v0.2. All examples target v0.2.
