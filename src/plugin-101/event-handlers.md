# Event handlers

As mentioned in [Basic plugin logic](./plugin-logic.md), the `Context` object passed to `on_load()` is how a plugin registers behavior with the server. Event handlers are the most common thing you'll register there: small pieces of code that the server calls whenever something happens in the game — a player joins, a block breaks, a chat message is sent, and so on.

Since a WASM plugin has no way to poll the game state on its own, events are the primary way your plugin finds out that something happened and gets a chance to react to (or even prevent) it.

## Registering a handler

To handle an event, define a type and implement the `EventHandler<E>` trait for it, where `E` is the event you want to listen for (for example `PlayerJoinEvent`). Then hand an instance of that type to `context.register_event_handler()` inside `on_load()`.

```rust
use pumpkin_plugin_api::{EventHandler, Server};
use pumpkin_plugin_api::events::{EventRef, PlayerJoinEvent};

struct WelcomeHandler;

impl EventHandler<PlayerJoinEvent> for WelcomeHandler {
  async fn handle(&self, _server: Server, handle: EventRef<'_, PlayerJoinEvent>) {
    let Ok(event) = handle.get() else { return };
    tracing::info!("{} joined", event.player.get_name());
  }
}
```

The callback receives a server handle and a borrowed event. You can use the event across awaits inside this callback. Save owned data from `get()` if you need it later.

### `context.register_event_handler(handler, priority, blocking) -> u32` { data-since=0.1 data-changed=0.2 }

This method, available on the `Context` object, registers a handler with the server.

```rust
async fn on_load(&self, context: Context) -> Result<()> {
  context.register_event_handler(WelcomeHandler, EventPriority::Normal, true);
  Ok(())
}
```

- `handler` is any value whose type implements `EventHandler<E>`. The event type `E` is inferred from the handler, so you don't need to specify it explicitly.
- `priority` controls the order in which multiple handlers for the same event run, see [Event priority](#event-priority) below.
- `blocking` controls whether your handler can actually affect the outcome of the event, see [Blocking vs. non-blocking](#blocking-vs-non-blocking) below.

Like `handle_event`'s `event_id`, the returned `u32` uniquely identifies this specific handler registration.

### `events::unregister_event_handler(handler_id)` { data-since=0.2 }

Pass the ID from registration to remove the callback from the SDK registry. The function returns whether it found the handler. A callback already in progress can finish. The host can still dispatch that ID until unload, but the SDK skips it.

## Event priority

`EventPriority` is a simple enum with five levels, from first to last:

```rust
pub enum EventPriority {
  Highest,
  High,
  Normal,
  Low,
  Lowest,
}
```

`priority` tells the server how this handler should be weighted against other handlers registered for the same event, from `Highest` down to `Lowest`. This matters when more than one plugin (or more than one handler in your own plugin) reacts to the same event, and you need your handler to run before or after another one.

If you don't have a specific reason to pick something else, `EventPriority::Normal` is a reasonable default.

## Blocking vs. non-blocking

The `blocking` flag decides whether the server waits for your handler to finish before moving on:

- A **blocking** handler pauses the corresponding action until it returns. Only a blocking handler can reliably cancel an event or have its modifications to the event data actually change what happens.
- A **non-blocking** handler runs without the server waiting on it. The handle is read-only. Attempting to write returns `EventAccessError`.

If your handler needs to cancel an event, or change data that affects gameplay (like a chat message or a join message), register it with `blocking: true`. Non-blocking handlers are a good fit for read-only side effects, like logging or updating your plugin's own state.

> [!WARNING]
> A blocking handler holds up the action it's attached to until it returns, so keep the work inside one fast. If you need to do something slow (a network request, heavy computation, disk I/O), consider deferring it to the task scheduler instead of doing it directly inside the handler.

### Events can arrive in the middle of your own calls

A broadcast can trigger a broadcast handler while the original call is pending. Avoid recursive broadcasts and [release locks before awaiting](./plugin-logic.md#plugin-state-handles-and-reentrancy).

## Reading and modifying event data

Each event has an associated data record, containing the details of what happened, alongside any fields that can be changed to affect it. Most (but not all) event data records also have a `cancelled: bool` field, letting you cancel the event outright.

```rust
use pumpkin_plugin_api::{EventHandler, Server};
use pumpkin_plugin_api::events::{BlockBreakEvent, EventRef};

struct ProtectSpawnChest;

impl EventHandler<BlockBreakEvent> for ProtectSpawnChest {
  async fn handle(&self, _server: Server, handle: EventRef<'_, BlockBreakEvent>) {
    let Ok(mut event) = handle.get() else { return };
    let pos = event.block_pos;
    let is_protected = event.target_world.get_name() == "world"
      && pos.x == 0 && pos.y == 64 && pos.z == 0;

    if is_protected {
      event.cancelled = true;

      // block-break-event.player is `option<player>`, since some breaks
      // (e.g. explosions) aren't caused by a player at all
      if let Some(player) = &event.player {
        tracing::info!("Blocked a break attempt on the spawn chest by {}", player.get_name());
      }
    }

    if let Err(err) = handle.set(event) { tracing::warn!("{err}"); }
  }
}
```

### `EventRef::update(change)` { data-since=0.2 }

For a short synchronous edit, `handle.update(|event| event.cancelled = true)` combines the read and write. Check its result. If you need to await a permission check first, read the fields you need, await the check and then apply the edit.


## Putting it together

### Example: greeting players

A minimal plugin that overwrites the default join message with its own.

```rust
use pumpkin_plugin_api::{
  register_plugin, Context, EventHandler, Plugin, PluginMetadata, Result, Server,
};
use pumpkin_plugin_api::events::{EventRef, EventPriority, PlayerJoinEvent};
use pumpkin_plugin_api::text::TextComponent;

struct WelcomeHandler;

impl EventHandler<PlayerJoinEvent> for WelcomeHandler {
  async fn handle(&self, _server: Server, handle: EventRef<'_, PlayerJoinEvent>) {
    let Ok(mut event) = handle.get() else { return };
    let name = event.player.get_name();
    event.join_message = TextComponent::text(&format!("Welcome to the server, {name}!"));
    if let Err(err) = handle.set(event) { tracing::warn!("{err}"); }
  }
}

struct WelcomePlugin;

impl Plugin for WelcomePlugin {
  fn new() -> Self { WelcomePlugin }

  fn metadata(&self) -> PluginMetadata {
    PluginMetadata {
      name: "WelcomePlugin".into(),
      version: "0.1.0".into(),
      authors: vec!["vyPal".into()],
      description: "Greets players with a custom message when they join".into(),
      dependencies: vec![],
      permissions: vec![],
    }
  }

  async fn on_load(&self, context: Context) -> Result<()> {
    // blocking: true, since we need our replacement message to actually be used
    context.register_event_handler(WelcomeHandler, EventPriority::Normal, true);
    Ok(())
  }
}

register_plugin!(WelcomePlugin);
```

### Example: guarding a block

Set the world name and coordinates to match your spawn chest. Checking `target_world` keeps the same coordinates available in other worlds. This handler covers block breaks. For other causes of destruction, check `BlockDestroyEvent` and the affected block lists on explosion events too.

```rust
use pumpkin_plugin_api::{
  register_plugin, Context, EventHandler, Plugin, PluginMetadata, Result, Server,
};
use pumpkin_plugin_api::events::{BlockBreakEvent, EventRef, EventPriority};

struct ProtectSpawnChest;

impl EventHandler<BlockBreakEvent> for ProtectSpawnChest {
  async fn handle(&self, _server: Server, handle: EventRef<'_, BlockBreakEvent>) {
    let Ok(mut event) = handle.get() else { return };
    let pos = event.block_pos;
    let is_protected = event.target_world.get_name() == "world"
      && pos.x == 0 && pos.y == 64 && pos.z == 0;

    if is_protected {
      event.cancelled = true;

      if let Some(player) = &event.player {
        tracing::info!("Blocked a break attempt on the spawn chest by {}", player.get_name());
      }
    }

    if let Err(err) = handle.set(event) { tracing::warn!("{err}"); }
  }
}

struct GuardPlugin;

impl Plugin for GuardPlugin {
  fn new() -> Self { GuardPlugin }

  fn metadata(&self) -> PluginMetadata {
    PluginMetadata {
      name: "GuardPlugin".into(),
      version: "0.1.0".into(),
      authors: vec!["vyPal".into()],
      description: "Protects the chest at spawn from being broken".into(),
      dependencies: vec![],
      permissions: vec![],
    }
  }

  async fn on_load(&self, context: Context) -> Result<()> {
    // blocking: true, since our cancellation needs to actually stop the break
    context.register_event_handler(ProtectSpawnChest, EventPriority::Normal, true);
    Ok(())
  }
}

register_plugin!(GuardPlugin);
```

## Available events

See the [event reference](../advanced/event-reference.md) for all record types and where the server constructs them. For commands, use `PlayerCommandPreprocessEvent` to inspect command input. `PlayerCommandSendEvent` concerns the commands advertised to the client.
