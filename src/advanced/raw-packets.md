# Raw packets

An escape hatch for when nothing else in this book covers what you need: direct access to the Minecraft network protocol, both Java and Bedrock. This is genuinely low-level, most plugins never need it, everything from chat to inventories to entity movement already has a higher-level API elsewhere in this book, reach for raw packets only when you're implementing something the plugin API doesn't expose at all (a custom plugin-channel protocol, a niche protocol quirk, or mirroring/proxying traffic).

## Sending packets

### `java_player.send_packet(packet)` / `bedrock_player.send_packet(packet)` { data-since=0.1 }

See [Java & Bedrock specifics](../players/java-and-bedrock-players.md). Each takes a fully-typed clientbound packet record from `java_packets`/`bedrock_packets`, hundreds of record types, one per packet, covering every phase of the protocol (login, configuration, play). Building one means matching the exact field layout the protocol expects, get it wrong and the client can desync or disconnect.

```rust
use pumpkin_plugin_api::java_packets::{CKeepAlive, ClientboundPacket};

java_player.send_packet(ClientboundPacket::CKeepAlive(CKeepAlive { keep_alive_id: 0 })).await;
```

For plugin-to-mod or plugin-to-plugin communication over the wire (rather than the actual protocol), `java_player.send_custom_payload(channel, data)` is usually what you want instead, see [Java & Bedrock specifics](../players/java-and-bedrock-players.md#java-specific), it's a plain byte channel rather than a protocol packet.

## Reading and intercepting packets

### `PacketReceivedEvent` / `PacketSentEvent` { data-since=0.1 }

The player-level [events](../plugin-101/event-handlers.md) carry `player`, a structured `packet` (a `ServerboundPacket`/`ClientboundPacket` variant you can match on to read its fields), `packet_id`, `raw_payload` (the packet's raw bytes), and `cancelled`.

```rust
use pumpkin_plugin_api::events::{EventRef, PacketReceivedEvent};

struct PacketLogger;

impl EventHandler<PacketReceivedEvent> for PacketLogger {
  async fn handle(&self, _server: Server, handle: EventRef<'_, PacketReceivedEvent>) {
    let Ok(event) = handle.get() else { return };
    tracing::debug!("packet id {} from {}, {} bytes", event.packet_id, event.player.get_name(), event.raw_payload.len());
  }
}
```

> [!WARNING]
> For outbound events, `extra_packets` carries additional raw packets to send even if you cancel the original. You can read the structured `packet` field, cancel the event, change `packet_id`, and overwrite `raw_payload` with your own bytes, those parts work, and the server sends or processes whatever ends up in `packet_id` and `raw_payload`. What doesn't work is editing the structured `packet` field: the host never reads it back, so the change is silently discarded and the original packet goes out. If you need to change what gets sent, replace `raw_payload` with your own correctly-encoded bytes instead of mutating `packet`. As with every event, only a [blocking handler](../plugin-101/event-handlers.md#blocking-vs-non-blocking) can make any change stick.

## Protocol translation

### `context.register_java_versions(versions)` / `context.register_bedrock_versions(protocols)` { data-since=0.2 }

Register the Java version enum values or Bedrock protocol numbers your plugin can translate. Registration alone does not translate traffic.

### `JavaConnectionPacketReceivedEvent` / `BedrockConnectionPacketReceivedEvent` { data-since=0.2 }

These records identify a connection by `connection_id` and carry version information, `packet_id`, `raw_payload` and `cancelled`. Java includes the connection state. Bedrock includes the numeric protocol version. Use these hooks when you need to work before a player handle exists.

### `JavaConnectionPacketSentEvent` / `BedrockConnectionPacketSentEvent` { data-since=0.2 }

Outbound records also carry `extra_packets`. Register a blocking handler to make changes and write back the record through `EventRef`.

## Putting it together

Blocking a specific inbound packet type by id, and logging everything else:

```rust
use pumpkin_plugin_api::events::{EventRef, PacketReceivedEvent};

struct PacketFilter;

impl EventHandler<PacketReceivedEvent> for PacketFilter {
  async fn handle(&self, _server: Server, handle: EventRef<'_, PacketReceivedEvent>) {
    let Ok(mut event) = handle.get() else { return };
    const BLOCKED_PACKET_ID: i32 = 0x1A; // whatever id you're filtering

    if event.packet_id == BLOCKED_PACKET_ID {
      event.cancelled = true;
    } else {
      tracing::trace!("packet {} from {}", event.packet_id, event.player.get_name());
    }

    if let Err(err) = handle.set(event) { tracing::warn!("{err}"); }
  }
}
```

## Full packet lists

`java-packets.wit` and `bedrock-packets.wit` are each over a thousand lines, covering every packet in their respective protocols across login, configuration, and play phases. This book won't reproduce them here, check the source directly when you need an exact record shape:

- [`java-packets.wit`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/blob/6b557513c0804135620e49335b9a092f40a90c58/v0.2/java-packets.wit)
- [`bedrock-packets.wit`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/blob/6b557513c0804135620e49335b9a092f40a90c58/v0.2/bedrock-packets.wit)
