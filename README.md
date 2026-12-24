# Hermes Agent SDK for Workshop

This SDK packages the [Hermes Agent](https://github.com/NousResearch/hermes-agent)
for [Workshop](https://ubuntu.com/workshop).

Hermes is a self-improving AI agent from Nous Research that creates skills from
experience, maintains persistent memory, and bridges to messaging platforms
(Telegram, Discord, Slack, Signal, Email) via its gateway daemon.

## What This SDK Provides

- Pre-built Hermes runtime in the SDK payload (no Python env bootstrap at launch)
- Persistent agent state in `~/.hermes` via mount plugs
- Persistent secrets directory at `~/.hermes/secrets`
- Gateway service management via `hermes gateway start` and `hermes gateway restart`
- Tunnel plugs for LLM (`11434`) and optional external memory backend (`8000`)

## Release channels

Set `channel` under `hermes-agent` in `workshop.yaml`. For Hermes 1.1.0,
the same SDK revision goes to three stable channels per architecture and base.

| Channel | Updates received |
| --- | --- |
| `latest/stable` | All stable releases, including new major versions |
| `1/stable` | Minor and patch releases in 1.x |
| `1.1/stable` | Patch releases in 1.1.x |

For example, 1.2.0 updates `latest/stable`, `1/stable` and `1.2/stable`.
Users on `1.1/stable` stay on the last published 1.1 release. Versioned
tracks limit which releases you receive. They do not guarantee backports.
Each package pins one upstream tag. Run `workshop refresh` to update.

## Quick Start

Minimal `workshop.yaml` pairing Hermes with a host-local Ollama-compatible
endpoint:

```yaml
name: hermes
base: ubuntu@24.04

sdks:
  - name: hermes-agent
    channel: latest/stable
  - name: system
    slots:
      llm-backend:
        interface: tunnel
        endpoint: localhost:11434

connections:
  - plug: hermes-agent:llm-backend
    slot: system:llm-backend

actions:
  chat: hermes chat "$@"
```

Then:

```bash
workshop launch
workshop connect hermes/hermes-agent:llm-backend hermes/system:llm-backend
workshop run hermes chat
```

## Running Hermes

```bash
workshop exec hermes -- hermes --version
workshop exec hermes -- hermes chat
workshop shell hermes
hermes gateway start
```

## Configuration

### LLM Backend

The default `~/.hermes/config.yaml` points to:

- `http://localhost:11434/v1`

For hosted providers (OpenAI, OpenRouter, Anthropic-compatible APIs), update
`~/.hermes/config.yaml` and place credentials in `~/.hermes/secrets/.env`.

### Messaging Credentials

Credentials live in:

- `~/.hermes/secrets/.env`

`setup-project` symlinks `~/.hermes/.env` to `secrets/.env` so both the CLI and
the gateway service use the same file.

The SDK runs `hermes gateway install` with the packaged Python runtime.
A refresh restarts a previously active gateway.

### Plugin dependencies

Hermes caches plugin dependencies under `~/.hermes`. After a plugin install
you may see an `install out of sync` warning for Node, npm, ripgrep and
FFmpeg. Workshop provides system versions of ripgrep and FFmpeg. To install
the exact tools from Hermes' lockfile in your persistent cache, run

```bash
workshop exec hermes -- hermes pm install npm ripgrep ffmpeg
```

This also installs the pinned Node runtime required by npm.

## Interfaces

### Plugs (consumed)

- `hermes-home` (`mount` -> `/home/workshop/.hermes`): agent config and state
- `llm-backend` (`tunnel` -> `11434`): Ollama-compatible OpenAI endpoint
- `memory-backend` (`tunnel` -> `8000`): optional external memory service

### Slots (provided)

- `gateway` (`tunnel` -> `8765`): gateway loopback presence for host tooling

## Development

See `CONTRIBUTING.md` for local build/test workflow.

## License

This SDK repository is licensed under the [MIT License](LICENSE).
