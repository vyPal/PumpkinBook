# Task scheduler

Use the free functions in `pumpkin_plugin_api::scheduler` from any callback. Registration and cancellation are synchronous. Task bodies return futures, so you can await host operations inside them. At the usual tick rate, 20 ticks take about one second.

### `schedule_delayed_task(delay_ticks, handler)` { data-since=0.1 data-changed=0.2 }

A one-shot closure can move captured data into the future. The server supplies a fresh `Server` handle when the task runs.

```rust
use pumpkin_plugin_api::scheduler::schedule_delayed_task;

let name = player.get_name();
let id = schedule_delayed_task(20, move |_server| async move {
  tracing::info!("One second since {name} joined");
});
```

### `schedule_repeating_task(delay_ticks, period_ticks, handler)` { data-since=0.1 data-changed=0.2 }

The first run follows the initial delay. Later runs use the period. The closure must implement `Fn + Send + Sync + 'static`. Clone shared state for each future.

### `cancel_task(task_id)` { data-since=0.1 }

Pass the returned task ID to `scheduler::cancel_task` to prevent future runs. Cancellation cannot undo completed operations.

## A note on blocking

Other callbacks can run while a task is suspended. Release locks before awaiting and split CPU-heavy work into small batches. See [Plugin state, handles and reentrancy](./plugin-logic.md#plugin-state-handles-and-reentrancy).

## Putting it together

```rust
use pumpkin_plugin_api::scheduler::schedule_repeating_task;
use std::sync::{Arc, atomic::{AtomicU32, Ordering}};

let runs = Arc::new(AtomicU32::new(0));
let task_id = schedule_repeating_task(20, 20, move |server| {
  let runs = Arc::clone(&runs);
  async move {
    let n = runs.fetch_add(1, Ordering::Relaxed) + 1;
    let tick = server.get_tick_info().tick_count;
    tracing::info!("Run {n} at tick {tick}");
  }
});
```
