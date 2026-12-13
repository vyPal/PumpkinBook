# Introduction

This website serves as a knowledge base for any information related to _WASM_ plugins built for the [Pumpkin](https://pumpkinmc.org) Minecraft server software.

Since these plugins are compiled to WASM, they can be written in many languages. The programming language of choice for this website will be Rust, but the general principles and APIs can be used in the same way in other languages as well.

For a list of supported languages and basic instructions on how to get started with them, please check out the [Pumpkin Plugin Development guide](https://docs.pumpkinmc.org/plugin-dev/introduction) on the official website.

## Source commits this book is verified against

This book targets **[plugin API v0.2](./api-versions.md)** and WASI 0.3. The server no longer loads v0.1 plugins. The [changelog](./changelog.md) tracks changes since the previous Pumpkin checkpoint, `6361843f5`.

- [Pumpkin `e7bece1de`](https://github.com/Pumpkin-MC/Pumpkin/commit/e7bece1de96a20ee336093ca5b7da70afd957140) (2026-12-13), including the [Rust SDK](https://github.com/Pumpkin-MC/Pumpkin/tree/e7bece1de96a20ee336093ca5b7da70afd957140/crates/pumpkin-plugin-api) and [Wasm host](https://github.com/Pumpkin-MC/Pumpkin/tree/e7bece1de96a20ee336093ca5b7da70afd957140/crates/pumpkin-wasm-host)
- [WIT mirror `6b557513c`](https://github.com/Pumpkin-MC/pumpkin-plugin-wit/tree/6b557513c0804135620e49335b9a092f40a90c58/v0.2), checked on 2026-12-13. The source contract lives in `crates/pumpkin-plugin-wit/v0.2` in Pumpkin.

## Contributing

Contributions are always welcome. The contents of this website are written in the markdown language and hosted publicly on [GitHub](https://github.com/vyPal/PumpkinBook). Before contributing, please make sure to review the [Contribution guidelines](https://github.com/vyPal/PumpkinBook/blob/master/CONTRIBUTING.md).

## Licence

This project is licensed under the [MIT License](https://github.com/vyPal/PumpkinBook/blob/master/LICENSE).
