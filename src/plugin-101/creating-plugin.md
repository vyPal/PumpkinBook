# Creating a new plugin

> [!NOTE]
> This quick guide is an extension of the official [tutorial for creating a new plugin **in rust**](https://docs.pumpkinmc.org/plugin-dev/rust/creating-project). To create a new plugin in another language, see [the official plugin development guide](https://docs.pumpkinmc.org/plugin-dev/introduction), or if your language is not listed there but has support for WASM compilation, you can generate bindings for our [wit interface](https://github.com/Pumpkin-MC/pumpkin-plugin-wit). Which version of that interface to generate against is covered in [Plugin API versions](../api-versions.md).

## Installing the toolchain

Pumpkin's Wasm host provides WASI 0.3. Use a Rust toolchain that ships the `wasm32-wasip3` target. You can check with `rustup target list`.

To install the toolchain, simply run this command in your terminal (requires [rustup](https://rustup.rs/) to be installed):

```bash
rustup target add wasm32-wasip3
```

## Creating a new Rust project

Before we can actually start writing our plugin, we must first initialize a new cargo project and prepare it for WASM compilation.

To create a new project with the basic library template, simply run this command:

```bash
cargo new hello-pumpkin --lib
cd hello-pumpkin
mkdir -p .cargo
```

Set the default build target in `.cargo/config.toml`.

```toml
[build]
target = "wasm32-wasip3"
```

After you have completed both these steps, you will be left with a directory layout looking roughly like this:

```
├── .cargo/
│   └── config.toml
├── src/
│   └── lib.rs
├── Cargo.toml
└── Cargo.lock  (after the first build)
```

## Configuring the project

Use a `cdylib` crate to produce a WebAssembly component. Pin the SDK to the server revision you plan to run. This example uses the [book's checkpoint](../introduction.md#source-commits-this-book-is-verified-against).

```toml
[package]
name = "hello-pumpkin"
version = "0.1.0"
edition = "2024"

[lib]
crate-type = ["cdylib"]

[dependencies]
pumpkin-plugin-api = { git = "https://github.com/Pumpkin-MC/Pumpkin", rev = "e7bece1de96a20ee336093ca5b7da70afd957140" }
tracing = "0.1"
```

> [!WARNING]
> The SDK's crate version tracks the server release. Your package version is independent of the plugin API version.

For improved performance and smaller file sizes, we recommend enabling Link-Time Optimization (LTO). Be aware that this will increase compilation time.

```toml [Cargo.toml]
[profile.release]
lto = true
```

## Building and installing

Once you have [implemented and exported your plugin](./plugin-logic.md), build it in release mode and copy the resulting `.wasm` file into the server's `plugins/` folder:

```bash
cargo build --release
cp target/wasm32-wasip3/release/hello_pumpkin.wasm /path/to/server/plugins/
```

The file name comes from your crate name with dashes turned into underscores.

The server checks the `plugins/` folder on startup. What it does with a plugin at that point, including the permission prompt and the `[plugins]` section of `pumpkin.toml`, is covered in [Plugin loading & server configuration](./plugin-configuration.md).
