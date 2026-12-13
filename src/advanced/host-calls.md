# Host calls in v0.2

Use this index to check which host calls need `.await` and which signatures changed. It includes async functions and new or changed declarations since the previous book checkpoint. Unchanged synchronous calls are omitted. See the [event reference](./event-reference.md) for event records and [API versions](../api-versions.md) for GameTest limitations.

The signatures use WIT types. Use the snake_case names in Rust. For an async string argument pass an owned `String`, for example `sender.has_permission("example:use".into()).await`. A resource name above a table identifies the receiver. A static method takes no receiver.

## Block Entity

| `container-block-entity` methods | Await |
|---|---|
| `set_stack(slot: u32, stack: option<item-stack>)` | yes |

## Boss Bar

| `boss-bar` methods | Await |
|---|---|
| `add_player(player: player)` | yes |
| `get_color() -> boss-bar-color` | yes |
| `get_division() -> boss-bar-division` | yes |
| `get_health() -> f32` | yes |
| `get_metadata() -> boss-bar-metadata` | yes |
| `get_players() -> list<player>` | yes |
| `get_title() -> text-component` | yes |
| `remove_all()` | yes |
| `remove_player(player: player)` | yes |
| `set_color(color: boss-bar-color)` | yes |
| `set_division(division: boss-bar-division)` | yes |
| `set_health(health: f32)` | yes |
| `set_metadata(metadata: boss-bar-metadata)` | yes |
| `set_title(title: text-component)` | yes |

## Command

| `command-sender` methods | Await |
|---|---|
| `has_permission(node: string) -> bool` | yes |

## Context

| `context` methods | Await |
|---|---|
| `register_bedrock_versions(protocols: list<u32>)` | no |
| `register_command(command: command, permission: string)` | yes |
| `register_java_versions(versions: list<java-minecraft-version>)` | no |
| `reload_commands_for_everyone()` | yes |

## Datapack

| `datapack-manager` methods | Await |
|---|---|
| `disable_pack(name: string) -> result<_, string>` | yes |
| `enable_pack(name: string, position: enable-position) -> result<_, string>` | yes |
| `execute_function(name: string) -> result<u32, string>` | yes |
| `reload() -> result<_, string>` | yes |

## Display

| `item-display-entity` methods | Await |
|---|---|
| `set_item(item: option<item-stack>)` | yes |

## Enchantments

| Free functions | Await |
|---|---|
| `get_all_enchantment_ids() -> list<string>` | yes |
| `get_enchantment(id: string) -> option<custom-enchantment>` | yes |
| `has_enchantment(id: string) -> bool` | yes |
| `register_enchantment(enchantment: custom-enchantment) -> result<_, string>` | yes |

## Gui

| `gui` methods | Await |
|---|---|
| `clear_items()` | yes |
| `get_allow_grab_items() -> bool` | yes |
| `get_allow_put_items() -> bool` | yes |
| `get_inventory() -> inventory` | yes |
| `get_item(slot: u32) -> option<item-stack>` | yes |
| `get_size() -> u32` | yes |
| `get_title() -> text-component` | yes |
| `get_type() -> screen` | yes |
| `set_allow_grab_items(allow: bool)` | yes |
| `set_allow_put_items(allow: bool)` | yes |
| `set_item(slot: u32, item: item-stack)` | yes |

## Inventory

| `inventory` methods | Await |
|---|---|
| `add_item(item: item-stack) -> option<item-stack>` | yes |
| `add_items(items: list<item-stack>) -> list<item-stack>` | yes |
| `all_slots_by_id(item-id: string) -> list<u32>` | no |
| `clear()` | yes |
| `contains_at_least(item: item-stack, amount: u32) -> bool` | yes |
| `count_matching(item: item-stack) -> u32` | yes |
| `first_by_id(item-id: string) -> option<u32>` | no |
| `first_empty() -> option<u32>` | no |
| `first_matching(item: item-stack, check-amount: bool) -> option<u32>` | yes |
| `get_max_stack_size() -> u8` | no |
| `get_storage_contents() -> list<option<item-stack>>` | no |
| `has_space_for(item: item-stack) -> bool` | yes |
| `remove_all_by_id(item-id: string) -> u32` | yes |
| `remove_by_id(item-id: string, amount: u32) -> u32` | yes |
| `remove_item(slot: u32) -> option<item-stack>` | yes |
| `remove_item_stack(item: item-stack) -> option<item-stack>` | yes |
| `remove_item_stacks(items: list<item-stack>) -> list<item-stack>` | yes |
| `remove_matching(item: item-stack) -> u32` | yes |
| `set_all_items(items: list<option<item-stack>>)` | yes |
| `set_item(slot: u32, item: option<item-stack>)` | yes |
| `set_storage_contents(items: list<option<item-stack>>)` | yes |

| `player-inventory` methods | Await |
|---|---|
| `clear_all()` | yes |
| `clear_armor()` | yes |
| `clear_main()` | yes |
| `get_armor_contents() -> list<option<item-stack>>` | no |
| `get_cursor_item() -> option<item-stack>` | no |
| `get_main_hand() -> option<item-stack>` | no |
| `get_storage_contents() -> list<option<item-stack>>` | no |
| `give_item(item: item-stack, drop-leftover: bool) -> option<item-stack>` | yes |
| `set_armor_contents(items: list<option<item-stack>>)` | yes |
| `set_boots(item: option<item-stack>)` | yes |
| `set_chestplate(item: option<item-stack>)` | yes |
| `set_cursor_item(item: option<item-stack>)` | yes |
| `set_helmet(item: option<item-stack>)` | yes |
| `set_item_in_hand(hand: hand, item: option<item-stack>)` | yes |
| `set_leggings(item: option<item-stack>)` | yes |
| `set_main_hand(item: option<item-stack>)` | yes |
| `set_off_hand(item: option<item-stack>)` | yes |
| `set_storage_contents(items: list<option<item-stack>>)` | yes |
| `sync()` | no |

## Ipc

| Free functions | Await |
|---|---|
| `send_ipc_message(recipient: plugin-id, message: ipc-message) -> result<result<ipc-message, string>>` | yes |

## Item Stack

| `item-stack` methods | Await |
|---|---|
| `add_attribute_modifier(modifier: item-attribute-modifier)` | yes |
| `add_custom_enchantment(enchantment-id: string, level: u32)` | yes |
| `add_enchantment(enchantment: enchantment, level: u32)` | yes |
| `add_lore(line: text-component)` | yes |
| `clear_attribute_modifiers()` | yes |
| `clone() -> item-stack` | yes |
| `damage_item(amount: s32) -> bool` | yes |
| `get_attribute_modifiers() -> list<item-attribute-modifier>` | yes |
| `get_components() -> list<data-component-value>` | yes |
| `get_count() -> u8` | yes |
| `get_custom_data(namespace: string, key: string) -> option<nbt-tree>` | yes |
| `get_custom_enchantment_level(enchantment-id: string) -> option<u32>` | yes |
| `get_custom_enchantments() -> list<custom-enchantment-value>` | yes |
| `get_custom_name() -> option<text-component>` | yes |
| `get_damage() -> s32` | yes |
| `get_enchantment_glint_override() -> option<bool>` | yes |
| `get_enchantments() -> list<enchantment-value>` | yes |
| `get_item_model() -> option<string>` | yes |
| `get_lore() -> list<text-component>` | yes |
| `get_max_count() -> u8` | yes |
| `get_max_damage() -> s32` | yes |
| `get_mining_speed(block-name: string) -> f32` | yes |
| `get_raw_custom_data() -> option<nbt-tree>` | yes |
| `get_registry_key() -> string` | yes |
| `get_repair_cost() -> s32` | yes |
| `get_tags() -> list<string>` | yes |
| `has_custom_data(namespace: string, key: string) -> bool` | yes |
| `has_custom_enchantment(enchantment-id: string) -> bool` | yes |
| `has_tag(tag: string) -> bool` | yes |
| `is_correct_for_drops(block-name: string) -> bool` | yes |
| `is_damageable() -> bool` | yes |
| `is_similar(other: item-stack) -> bool` | yes |
| `is_unbreakable() -> bool` | yes |
| `remove_attribute_modifiers(attribute: attribute)` | yes |
| `remove_component(component: data-component)` | yes |
| `remove_custom_data(namespace: string, key: string)` | yes |
| `remove_custom_enchantment(enchantment-id: string)` | yes |
| `remove_enchantment(enchantment: enchantment)` | yes |
| `set_component(component: data-component, value: list<u8>)` | yes |
| `set_count(count: u8)` | yes |
| `set_custom_data(namespace: string, key: string, value: nbt-tree)` | yes |
| `set_custom_name(name: option<text-component>)` | yes |
| `set_damage(damage: s32)` | yes |
| `set_enchantment_glint_override(glint: option<bool>)` | yes |
| `set_item_model(model: option<string>)` | yes |
| `set_lore(lore: list<text-component>)` | yes |
| `set_raw_custom_data(nbt-data: nbt-tree) -> result<_, string>` | yes |
| `set_repair_cost(cost: s32)` | yes |
| `set_unbreakable(unbreakable: bool)` | yes |
| `static from_nbt(nbt-data: nbt-tree) -> option<item-stack>` | no |
| `to_nbt() -> result<option<nbt-tree>, string>` | yes |
| `with_count(count: u8) -> item-stack` | yes |

| Free functions | Await |
|---|---|
| `get_item_tags(item-name: string) -> list<string>` | no |
| `get_items_in_tag(tag: string) -> list<string>` | no |
| `is_item_in_tag(item-name: string, tag: string) -> bool` | no |

## Player

| `player` methods | Await |
|---|---|
| `add_custom_chat_completions(completions: list<string>)` | no |
| `add_effect(effect: status-effect-instance)` | yes |
| `add_experience_levels(levels: s32)` | yes |
| `add_experience_points(points: s32)` | yes |
| `add_post_effect(effect: string) -> bool` | yes |
| `award_advancement(advancement-id: string) -> bool` | yes |
| `award_advancement_criterion(advancement-id: string, criterion: string) -> bool` | yes |
| `ban(options: ban-player-options)` | yes |
| `ban_ip(options: ban-ip-options)` | yes |
| `break_block(pos: block-pos) -> bool` | yes |
| `can_harvest_block(pos: block-pos) -> bool` | no |
| `chat(message: string)` | yes |
| `clear_display_name()` | no |
| `clear_ender_chest()` | yes |
| `clear_post_effects() -> u32` | yes |
| `clear_respawn_location()` | no |
| `close_inventory()` | yes |
| `damage(amount: f32, damage-type: damage-type)` | yes |
| `damage_held_item(amount: s32) -> bool` | yes |
| `damage_item_in_slot(slot: equipment-slot, amount: s32) -> bool` | yes |
| `damage_item_stack(item: item-stack, amount: s32) -> bool` | yes |
| `delete_message_by_id(signature-id: s32)` | yes |
| `delete_message_by_signature(signature: list<u8>)` | yes |
| `drop_held_item(drop-all: bool)` | yes |
| `drop_item(item: item-stack)` | yes |
| `get_client_view_distance() -> u8` | no |
| `get_exp_to_level() -> s32` | no |
| `get_last_death_location() -> option<tuple<string, block-pos>>` | no |
| `get_mining_speed(pos: block-pos) -> f32` | no |
| `get_port() -> u16` | no |
| `get_post_effects() -> list<string>` | no |
| `get_respawn_location_full() -> option<tuple<string, block-pos, f32, f32>>` | no |
| `has_open_inventory() -> bool` | no |
| `has_permission(node: string) -> bool` | yes |
| `has_post_effect(effect: string) -> bool` | no |
| `heal(amount: f32)` | yes |
| `is_on_ground() -> bool` | no |
| `is_sleeping() -> bool` | no |
| `is_sleeping_ignored() -> bool` | no |
| `is_sneaking() -> bool` | no |
| `is_sprinting() -> bool` | no |
| `kill()` | yes |
| `look_at(target: position)` | no |
| `open_ender_chest()` | yes |
| `open_gui(gui-ref: gui)` | yes |
| `perform_command(command: string) -> bool` | yes |
| `play_entity_sound(entity-id: s32, sound: sound, category: sound-category, volume: f32, pitch: f32, seed: s64)` | no |
| `play_sound_at_with_seed(pos: position, sound: sound, category: sound-category, volume: f32, pitch: f32, seed: s64)` | no |
| `remove_custom_chat_completions(completions: list<string>)` | no |
| `remove_post_effect(effect: string) -> bool` | yes |
| `reset_title()` | no |
| `respawn()` | yes |
| `send_block_damage(pos: block-pos, progress: f32)` | no |
| `send_bossbar_raw(id: uuid, action: u8, title: option<text-component>, health: f32, color: u8, division: u8, bossbar-flags: u8)` | no |
| `send_equipment_change(entity-id: u32, slot: equipment-slot, item: option<item-stack>)` | yes |
| `send_health()` | no |
| `send_post_effects()` | yes |
| `set_custom_chat_completions(completions: list<string>)` | no |
| `set_ender_chest_item(slot: u8, stack: option<item-stack>)` | yes |
| `set_experience_level(level: s32)` | yes |
| `set_experience_points(points: s32)` | yes |
| `set_experience_progress(progress: f32)` | yes |
| `set_food_level(food-level: u8)` | yes |
| `set_gamemode(mode: game-mode) -> bool` | yes |
| `set_inventory_item(slot: u8, stack: option<item-stack>)` | yes |
| `set_item_in_hand(hand: hand, stack: option<item-stack>)` | yes |
| `set_permission_level(level: permission-level)` | yes |
| `set_respawn_location_full(%world: %world, pos: block-pos, yaw: f32, pitch: f32, force: bool)` | yes |
| `set_sleeping_ignored(ignored: bool)` | no |
| `set_sneaking(sneaking: bool)` | no |
| `set_sprinting(sprinting: bool)` | no |
| `sleep(pos: block-pos)` | no |
| `spawn_particle_raw(particle: particle, force: bool, pos: position, offset: position, max-speed: f32, count: s32, data: list<u8>)` | no |
| `stop_all_sounds()` | no |
| `swing_hand(hand: hand)` | yes |
| `teleport(position: position, yaw: option<f32>, pitch: option<f32>, %world: %world)` | yes |
| `teleport_world(world-ref: %world, position: position, yaw: option<f32>, pitch: option<f32>)` | yes |
| `transfer(host: string, port: u16) -> bool` | yes |
| `wake_up()` | yes |

| `java-player` methods | Await |
|---|---|
| `clear_dialog()` | yes |
| `clear_resource_packs()` | yes |
| `get_connection_id() -> u64` | no |
| `kick(options: java-kick-options)` | yes |
| `remove_resource_pack(id: uuid)` | yes |
| `send_custom_payload(channel: string, data: list<u8>)` | yes |
| `send_packet(packet: java-packet)` | yes |
| `send_raw_packet(packet-id: s32, payload: list<u8>)` | no |
| `send_raw_packet_data_unobserved(data: list<u8>)` | no |
| `send_resource_pack(pack: java-resource-pack)` | yes |
| `show_dialog(dialog: dialog)` | yes |

| `bedrock-player` methods | Await |
|---|---|
| `get_connection_id() -> u64` | no |
| `get_protocol_version() -> u32` | no |
| `kick(options: bedrock-kick-options)` | yes |
| `open_form(form: form) -> u32` | yes |
| `send_packet(packet: bedrock-packet)` | yes |
| `send_raw_packet(packet-id: u16, payload: list<u8>)` | no |
| `send_resource_packs_info(info: bedrock-resource-packs-info)` | yes |
| `set_status_flag(flag: bedrock-status-flag, value: bool)` | yes |

## Recipe

| `recipe-manager` methods | Await |
|---|---|
| `register_cooking(id: string, station-type: cooking-type, recipe: cooking-recipe)` | yes |
| `register_shaped(id: string, recipe: shaped-recipe)` | yes |
| `register_shapeless(id: string, recipe: shapeless-recipe)` | yes |

## Scoreboard

| `scoreboard` methods | Await |
|---|---|
| `get_objective_at_slot(slot: display-slot) -> option<string>` | no |
| `get_objective_scores(objective-name: string) -> list<tuple<string, s32>>` | no |
| `get_objectives() -> list<string>` | no |
| `get_score(entity-name: string, objective-name: string) -> option<s32>` | no |
| `get_scores(entity-name: string) -> list<tuple<string, s32>>` | no |
| `has_objective(name: string) -> bool` | no |

| `bedrock-scoreboard` methods | Await |
|---|---|
| `get_objective_scores(objective-name: string) -> list<tuple<string, s32>>` | no |
| `get_objectives() -> list<string>` | no |
| `get_score(entity-name: string, objective-name: string) -> option<s32>` | no |
| `get_scores(entity-name: string) -> list<tuple<string, s32>>` | no |
| `has_objective(name: string) -> bool` | no |

## Server

| `op-manager` methods | Await |
|---|---|
| `deop_player(id: uuid) -> bool` | yes |
| `op_player(name: string, id: uuid, level: permission-level, bypasses-player-limit: bool)` | yes |

| `ban-manager` methods | Await |
|---|---|
| `ban_ip(ip: string, options: ban-ip-options)` | yes |
| `ban_player(name: string, id: uuid, options: ban-player-options)` | yes |

| `whitelist-manager` methods | Await |
|---|---|
| `set_enabled(enabled: bool)` | yes |

| `server` methods | Await |
|---|---|
| `broadcast_message(message: text-component, sender: text-component)` | yes |
| `create_world(name: string, dimension: dimension) -> %world` | yes |
| `create_world_with_seed(name: string, dimension: dimension, seed: option<s64>) -> %world` | yes |
| `execute_command(command: string, sender: command-sender)` | yes |
| `get_all_enchantment_ids() -> list<string>` | yes |
| `get_all_permissions() -> list<permission>` | no |
| `get_bedrock_ip() -> option<string>` | no |
| `get_enchantment(id: string) -> option<custom-enchantment>` | yes |
| `get_idle_timeout() -> s32` | no |
| `get_java_ip() -> string` | no |
| `get_minecraft_version() -> string` | no |
| `get_op_permission_level() -> permission-level` | no |
| `get_port() -> u16` | no |
| `get_spawn_protection_radius() -> u32` | no |
| `get_tick_info() -> server-tick-info` | no |
| `is_difficulty_locked() -> bool` | no |
| `is_pvp_enabled() -> bool` | no |
| `is_whitelist_enforced() -> bool` | no |
| `list_sounds() -> list<sound-entry>` | no |
| `save_all() -> result<_, string>` | yes |
| `set_default_gamemode(mode: game-mode)` | no |
| `set_difficulty(difficulty: difficulty)` | yes |
| `set_difficulty_locked(locked: bool)` | yes |
| `set_idle_timeout(minutes: s32)` | no |
| `set_tick_frozen(frozen: bool)` | no |
| `set_tick_rate(tick-rate: f32)` | no |
| `shutdown(save: bool) -> result<_, string>` | yes |
| `unload_world(name: string) -> result<_, string>` | yes |

## World

| `entity` methods | Await |
|---|---|
| `add_passenger(passenger: entity)` | yes |
| `add_scoreboard_tag(tag: string) -> bool` | no |
| `clear_custom_name()` | no |
| `eject_passengers()` | yes |
| `get_body_yaw() -> f32` | no |
| `get_freeze_ticks() -> s32` | no |
| `get_item_stack() -> option<item-stack>` | no |
| `get_max_freeze_ticks() -> s32` | no |
| `get_pickup_delay() -> option<u32>` | no |
| `get_scoreboard_tags() -> list<string>` | no |
| `has_scoreboard_tag(tag: string) -> bool` | no |
| `is_dead() -> bool` | no |
| `is_frozen() -> bool` | no |
| `is_in_water_or_rain() -> bool` | no |
| `is_valid() -> bool` | no |
| `remove_passenger(passenger: entity)` | yes |
| `remove_scoreboard_tag(tag: string) -> bool` | no |
| `set_freeze_ticks(ticks: s32)` | no |
| `set_item_stack(item: item-stack) -> bool` | yes |
| `set_pickup_delay(ticks: u8) -> bool` | no |
| `set_pose(pose: entity-pose)` | yes |
| `set_swimming(swimming: bool)` | yes |
| `set_vehicle(vehicle: option<entity>)` | yes |
| `teleport(pos: position, world-ref: %world)` | yes |
| `teleport_with_rotation(pos: position, yaw: f32, pitch: f32, world-ref: %world)` | yes |

| `living-entity` methods | Await |
|---|---|
| `add_effect(effect: status-effect-instance)` | yes |
| `clear_effects()` | yes |
| `damage(amount: f32, damage-type: damage-type)` | yes |
| `get_active_effects() -> list<status-effect-instance>` | no |
| `get_effect(effect: status-effect-type) -> option<status-effect-instance>` | no |
| `get_last_damage() -> f32` | no |
| `get_no_damage_ticks() -> s32` | no |
| `has_effect(effect: status-effect-type) -> bool` | no |
| `heal(amount: f32)` | yes |
| `is_blocking() -> bool` | no |
| `is_climbing() -> bool` | no |
| `is_gliding() -> bool` | no |
| `is_riptiding() -> bool` | no |
| `is_sleeping() -> bool` | no |
| `remove_effect(effect: status-effect-type) -> bool` | no |
| `set_equipment(slot: equipment-slot, stack: option<item-stack>)` | yes |
| `set_last_damage(damage: f32)` | no |
| `set_no_damage_ticks(ticks: s32)` | no |
| `swing_hand(hand: hand)` | yes |

| `mob` methods | Await |
|---|---|
| `clear_ai_goals()` | yes |

| `chunk` methods | Await |
|---|---|
| `get_entities() -> list<entity>` | no |
| `get_inhabited_time() -> s64` | no |
| `get_world() -> %world` | no |
| `is_force_loaded() -> bool` | no |
| `is_loaded() -> bool` | no |
| `set_biome(pos: block-pos, biome: biome)` | no |
| `set_force_loaded(forced: bool)` | no |
| `set_inhabited_time(time: s64)` | no |

| `world-border` methods | Await |
|---|---|
| `get_max_center_coordinate() -> s32` | no |
| `set_max_center_coordinate(max: s32)` | no |

| `world` methods | Await |
|---|---|
| `break_block(pos: block-pos, drop-items: bool, update-flags: block-flags) -> bool` | yes |
| `break_block_as(pos: block-pos, cause: option<entity>, update-flags: block-flags) -> bool` | yes |
| `break_block_naturally(pos: block-pos, tool: option<item-stack>, trigger-effect: bool, update-flags: block-flags) -> bool` | yes |
| `create_explosion(pos: position, power: f32, create-fire: bool, interaction: explosion-interaction)` | yes |
| `delete_chunk(x: s32, z: s32) -> bool` | yes |
| `drop_item(pos: position, item: item-stack) -> entity` | yes |
| `drop_item_naturally(pos: position, item: item-stack) -> entity` | yes |
| `drop_stack(pos: block-pos, item: item-stack)` | yes |
| `get_block_drops(pos: block-pos, tool: option<item-stack>, entity: option<entity>) -> list<item-stack>` | yes |
| `get_chunk_at_async(x: s32, z: s32) -> chunk` | yes |
| `get_clear_weather_duration() -> s32` | no |
| `get_difficulty() -> world-difficulty` | no |
| `get_entities_in_box(min: position, max: position) -> list<entity>` | no |
| `get_entity_by_id(id: s32) -> option<entity>` | no |
| `get_entity_by_uuid(id: uuid) -> option<entity>` | no |
| `get_force_loaded_chunks() -> list<tuple<s32, s32>>` | no |
| `get_height() -> u32` | no |
| `get_heightmap_height(heightmap: heightmap-type, x: s32, z: s32) -> s32` | no |
| `get_loaded_chunk_count() -> u32` | no |
| `get_loaded_chunks() -> list<chunk>` | no |
| `get_logical_height() -> u32` | no |
| `get_max_y() -> s32` | no |
| `get_seed() -> s64` | no |
| `get_thunder_duration() -> s32` | no |
| `get_uuid() -> uuid` | no |
| `get_weather_duration() -> s32` | no |
| `get_world_age() -> s64` | no |
| `is_chunk_force_loaded(x: s32, z: s32) -> bool` | no |
| `is_chunk_generated(x: s32, z: s32) -> bool` | yes |
| `is_chunk_loaded(x: s32, z: s32) -> bool` | no |
| `is_preferred_tool(pos: block-pos, tool: option<item-stack>) -> bool` | yes |
| `load_chunk(x: s32, z: s32, generate: bool) -> option<chunk>` | yes |
| `play_sound_with_seed(sound: sound, category: sound-category, pos: position, volume: f32, pitch: f32, seed: s64)` | no |
| `remove_block_entity(pos: block-pos)` | no |
| `save() -> result<_, string>` | yes |
| `set_biome(pos: block-pos, biome: biome)` | no |
| `set_block(pos: block-pos, block: block, update-flags: block-flags)` | yes |
| `set_block_by_id(pos: block-pos, block-id: u16, update-flags: block-flags)` | yes |
| `set_block_by_name(pos: block-pos, name: string, update-flags: block-flags) -> bool` | yes |
| `set_block_state(pos: block-pos, state: u16, update-flags: block-flags)` | yes |
| `set_chunk_force_loaded(x: s32, z: s32, forced: bool)` | no |
| `set_clear_weather_duration(duration: s32)` | no |
| `set_difficulty(difficulty: world-difficulty)` | no |
| `set_raining(raining: bool)` | yes |
| `set_spawn_location(location: world-spawn-location)` | no |
| `set_thunder_duration(duration: s32)` | no |
| `set_thundering(thundering: bool)` | yes |
| `set_weather_duration(duration: s32)` | no |
| `set_world_age(age: s64)` | no |
| `spawn_entity(entity-type: entity-type, pos: position) -> entity` | yes |
| `spawn_entity_with_uuid(entity-type: entity-type, pos: position, id: uuid, yaw: f32, pitch: f32) -> option<entity>` | yes |
| `spawn_experience_orb(pos: position, amount: u32)` | yes |
| `spawn_experience_orb_with_uuid(pos: position, amount: u32, id: uuid, yaw: f32, pitch: f32) -> option<entity>` | yes |
| `spawn_item_with_uuid(pos: position, item: item-stack, id: uuid, yaw: f32, pitch: f32) -> option<entity>` | yes |
| `spawn_particle_raw(particle: particle, force: bool, pos: position, offset: position, max-speed: f32, count: s32, data: list<u8>)` | no |
| `strike_lightning(pos: position, effect-only: bool)` | yes |

| Free functions | Await |
|---|---|
| `get_block_ids_in_tag(tag: string) -> list<u16>` | no |
| `get_block_tags(block-name: string) -> list<string>` | no |
| `get_blocks_in_tag(tag: string) -> list<string>` | no |
| `get_entity_type_tags(entity-type-name: string) -> list<string>` | no |
| `get_entity_types_in_tag(tag: string) -> list<string>` | no |
| `is_block_id_in_tag(block-id: u16, tag: string) -> bool` | no |
| `is_block_in_tag(block-name: string, tag: string) -> bool` | no |
| `is_entity_type_in_tag(entity-type-name: string, tag: string) -> bool` | no |
