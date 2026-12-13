# Basic plugin logic

Each Pumpkin plugin is essentially just a single structure or class (depending on your programming language), that exposes a couple predefined methods, that the server can then invoke.

This structure can, but doesn't have to contain any actual data, this is purely up to the developer of the plugin. For now we will just use an empty struct:

```rust
use pumpkin_plugin_api::Plugin;

struct ExamplePlugin;

impl Plugin for ExamplePlugin {
  fn new() -> Self { ExamplePlugin }
}
```

## Plugin state, handles and reentrancy

Two things about how the SDK calls into your plugin shape every example in this book.

**Your plugin is shared.** The SDK keeps one instance. Its callbacks take `&self` and can overlap whenever an operation suspends. Use interior mutability for state that changes after construction, as in this counter:

```rust
use std::sync::atomic::{AtomicU32, Ordering};

struct ExamplePlugin {
  joins: AtomicU32,
}

impl Plugin for ExamplePlugin {
  fn new() -> Self { ExamplePlugin { joins: AtomicU32::new(0) } }
  // ...
}
```

> [!WARNING]
> Release locks and mutable borrows before `.await`. A host action can trigger another callback into your plugin while the first call is still pending. Copy the data you need into a local variable first.

**Most API types are handles.** `Player`, `World`, `Entity`, `TextComponent`, `CommandNode` and friends don't hold data themselves, they're handles to objects owned by the server. That has a rule you'll meet as a compiler error sooner or later: whenever the WIT declares a resource parameter as *owned* (the default), the Rust function takes it **by value** and the handle is spent by the call. `TextComponent::add_child(child)`, `CommandNode::then(child)` and `server.get_players_in_world(world)` all work this way, and the chapters point it out where it matters. Parameters that are borrowed in the WIT (written `&Thing` in Rust) leave your handle usable.

## Primary plugin methods

Keep `new` and `metadata` synchronous. The host reads metadata during startup, so avoid all host imports there. Use async lifecycle methods for setup and cleanup.

### `metadata() -> plugin_metadata` { data-since=0.1 }

The plugin metadata are made up of a single structure that plugins must return, so that the server knows which plugin this is and what to do with it. The plugin struct **must** expose a method that returns this `PluginMetadata` object.

```rust
use pumpkin_plugin_api::{Plugin, PluginMetadata, register_plugin};

struct ExamplePlugin;

impl Plugin for ExamplePlugin {
  fn new() -> Self { ExamplePlugin }

  fn metadata(&self) -> PluginMetadata {
    PluginMetadata {
      // Name of the plugin
      // This name is case sensitive
      // The plugin's namespace will be tied to this name
      name: "ExamplePlugin".into(),
      // The version of the plugin
      // This is only used when displaying plugin info (/plugins)
      version: "0.1.0".into(),
      // The plugin's authors
      // Also only used when showing plugin info
      authors: vec!["vyPal".into()],
      // The plugin's description
      // Unexpectedly also only used when displaying plugin info
      description: "An example plugin in rust".into(),
      // The plugin's dependency list
      // These are the names of other plugins to be loaded before this one
      // (a missing or circular dependency stops the whole plugin load, see below)
      dependencies: vec![],
      // The plugin's permissions
      // These are used to give the plugin access to system resouces
      // Not to be confused with command permissions
      // More about permissions will be in a separate chapter
      permissions: vec![],
    }
  }
}

register_plugin!(ExamplePlugin);
```

### `on_load(context) -> result<>` { data-since=0.1 data-changed=0.2 }

This is the most important method of each plugin. It is the method that is executed by the server when it's this plugin's turn to initialize. The server also provides a `Context` object which is how plugins can register further behavior (like commands and event handlers) with the server.

Register your handlers here and save any data needed later, such as the path from `context.get_data_folder()`.

The `on_load()` method returns a `result` object, with either an empty success response, or a error string if an error occurred during loading.

> [!NOTE]
> The `on_load()` method is optional (doesn't have to be implemented), but without it the plugin won't exactly do anything.

If `on_load()` returns `Err`, startup fails for that plugin. Validate configuration before registering commands and handlers.

```rust
use pumpkin_plugin_api::{Context, Plugin, PluginMetadata, Result};

struct ExamplePlugin;

impl Plugin for ExamplePlugin {
  fn new() -> Self { ExamplePlugin }

  fn metadata(&self) -> PluginMetadata {
    PluginMetadata {
      name: "ExamplePlugin".into(),
      version: "0.1.0".into(),
      authors: vec!["vyPal".into()],
      description: "An example plugin in rust".into(),
      dependencies: vec![],
      permissions: vec![],
    }
  }

  async fn on_load(&self, context: Context) -> Result<()> {
    // This is where your plugin will register all command executors and event handlers
    // Both of these will be addressed later in individual chapters

    // Get the path to the plugin's dedicated data folder
    // (this is the path inside the sandbox, see the Data persistence chapter)
    let data_dir = context.get_data_folder();
    tracing::info!("Data folder is {data_dir}");

    Ok(())
  }
}
```

### Dependencies and load order

`dependencies` lists plugin names (the `name` field of the other plugin's metadata) that must be loaded and initialized before this one. The server sorts all the plugins in `plugins/` by those lists before starting any of them.

> [!WARNING]
> Dependency problems are not per-plugin. If any plugin lists a dependency that isn't in the `plugins/` folder, or two plugins depend on each other, the server logs `Plugin X depends on missing plugin: Y` (or `Circular dependency detected involving plugin: X`) and **none** of the plugins from that scan are started. Only list dependencies you really need.

### `context.get_marketplace_metadata()` { data-since=0.1 }

Returns `Some(MarketplaceMetadata)` if the running plugin binary is signed and registered on a Pumpkin plugin marketplace, or `None` for an unsigned/self-built plugin. The record carries `marketplace_url`, `plugin_id`, `plugin_name`, `version`, `dev_id`, `dev_name`, `is_paid`, `user_id` (the buyer's id, `0` for free plugins), an optional `license_key`, and `issued_at` (an ISO-8601 timestamp). A paid plugin can use this to verify it's running under a legitimate license for the current server before enabling premium functionality, rather than trusting an unverifiable config flag.

### `on_unload(context) -> result<>` { data-since=0.1 data-changed=0.2 }

This method is similar to `on_load()`, except that it runs right before the plugin is unloaded (plugins can be unloaded for various reasons, like the server stopping, a crash, or just an admin running the unload command). The primary use of this method is to finalize and close out any open data sources (DBs, config/cache files, etc.), but can be used for anything the plugin author wants. No matter the result returned by this method, the plugin will be unloaded internally in the server, so when this method is called, it guarantees that no other methods of this plugin will be called later.

The arguments to this method are the same as `on_load()`, providing you with the same `Context` object.

Pumpkin clears event handlers and cancels scheduled tasks during unload. Command nodes can keep the plugin resident until restart. See [server configuration](./plugin-configuration.md#managing-plugins-while-the-server-runs).

```rust
use pumpkin_plugin_api::{Context, Plugin, PluginMetadata, Result};

struct ExamplePlugin;

impl Plugin for ExamplePlugin {
  fn new() -> Self { ExamplePlugin }

  fn metadata(&self) -> PluginMetadata {
    PluginMetadata {
      name: "ExamplePlugin".into(),
      version: "0.1.0".into(),
      authors: vec!["vyPal".into()],
      description: "An example plugin in rust".into(),
      dependencies: vec![],
      permissions: vec![],
    }
  }

  async fn on_load(&self, context: Context) -> Result<()> {
    Ok(())
  }

  async fn on_unload(&self, context: Context) -> Result<()> {
    // Save your database or anything else that needs persisting
    Ok(())
  }
}
```

### `handle_ipc_message(sender, message) -> result<message>` { data-since=0.1 data-changed=0.2 }

This method is called by the host when another plugin sends yours a message directly, letting plugins talk to each other without going through events or commands. Unlike the handler methods further down, there's no separate registration step for this one, you implement it directly on your plugin, the same way as `on_load` and `on_unload`.

`sender` is the name of the plugin the message came from, and `message` is a raw byte payload, its structure is entirely up to whatever the sending plugin and yours agree on. Return the (possibly empty) response to send back, or an error string if the message couldn't be handled.

> [!NOTE]
> Unlike `on_load`/`on_unload`, doing nothing isn't the default behavior here, if you don't implement this method, the default implementation rejects every message it receives. Implement it if your plugin should be reachable over IPC.

```rust
use pumpkin_plugin_api::{Context, Plugin, PluginMetadata, Result};

struct ExamplePlugin;

impl Plugin for ExamplePlugin {
  fn new() -> Self { ExamplePlugin }

  fn metadata(&self) -> PluginMetadata {
    PluginMetadata {
      name: "ExamplePlugin".into(),
      version: "0.1.0".into(),
      authors: vec!["vyPal".into()],
      description: "An example plugin in rust".into(),
      dependencies: vec![],
      permissions: vec![],
    }
  }

  async fn handle_ipc_message(&self, sender: String, message: Vec<u8>) -> Result<Vec<u8>> {
    tracing::info!("Got a message from {sender}: {message:?}");
    Ok(vec![])
  }
}
```

See [Sending and receiving IPC messages](../ipc/inter-plugin-communication.md) for the full picture, including how to send messages to other plugins.

## Other methods

The Rust SDK routes async exports to registered handlers. If you generate bindings yourself, implement the exports in `plugin.wit` and keep a table mapping handler IDs to callbacks.

### `handle_event(event_id, server, event)` { data-since=0.2 }

The host lends you an event resource for the duration of this callback. Read it with the getter matching the registered kind. A blocking callback can write the record back with the corresponding setter. The callback returns no value. See [Event handlers](./event-handlers.md).

### `handle_command(command_id, sender, server, args) -> result<s32>` { data-since=0.1 data-changed=0.2 }

This handler is similar to the event handler but has some additional arguments, namely the command sender (variant/enum representing either a player, the console, or a command block) and the command arguments (structure/class that exposes a `.get_value(key) -> arg` method to fetch the values of the arguments that were used when running the command).

One thing to keep in mind is that the `command_id` again corresponds to the id that the plugin used to register **the executor for the specific branch** of the command tree. The command tree of a specific command can have several executors at different parts of the tree, each needs it's own unique id. And like with the event handler, the plugin is responsible for tracking these ids and routing data to the proper internal handler for the command.

The returned result should either be `Ok(result_number)` if the command succeeded, or `Err(command_error)` if the command failed (the `CommandError` type is an enum with several reasons for why the command failed, which result in different errors being printed to the sender. If you want to send the sender a custom error, return `Ok(number)` instead and send your own message before returning). The `result_number` is a signed 32-bit integer corresponding to the result code of your command (like builtin java command handlers return). **If you do not know which value to return or don't care about this value, return `Ok(1)`.**

### `handle_task(handler_id, server)` { data-since=0.1 data-changed=0.2 }

This method is used with [Pumpkin's task scheduler](./task-scheduler.md), and is called by the host when is time to run one of your plugin's scheduled tasks. It is yet again the plugin's responsibility to remember which handler was registered with which id and to call it.

### `handle_command_suggestion(handler_id, sender, server, request)` { data-since=0.1 data-changed=0.2 }

Return the replacement range and suggested values for the current input. The SDK routes this async callback to [CommandSuggestionHandler](../commands/executors.md#server-side-suggestions).
