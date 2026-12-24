# Contributing

## Build and test

Work on a branch based on `latest`, which carries the Hermes release in
`VERSION`. Use the platform matching your machine.

```bash
bash tests/test-channels.sh
sdkcraft pack --platform ubuntu@24.04:arm64
sdkcraft test
```

For manual testing, register the resulting file with `sdkcraft try <file.sdk>`
and use `name: try-hermes-agent` in a scratch workshop. Refer to its plugs as
`hermes-agent:<plug>`. After changing the SDK, repack it, register the new
file and run `workshop refresh`.

## Release a new version

Set `VERSION` to the stable upstream tag without the leading `v`. The build
uses this value for both the SDK version and the Hermes install stamp. The
upstream Python package version can lag the release tag.

Run `bash scripts/release-channels` to preview the channels. Stable releases
start at 1.0.0 and follow the [upstream tag format](https://github.com/NousResearch/hermes-agent/blob/v1.1.0/hermes_cli/update_channel.py).
This excludes date tags, canaries and prereleases. The upload workflow checks the
public channel map and requests new version tracks before building. If the Store reports
missing guardrails, the workflow warns and publishes only to `latest/stable`.
Request major and major.minor guardrails for `hermes-agent` from the Store
maintainers, then rerun the workflow on `latest`. To create the tracks
manually, run

```bash
sdkcraft create-track hermes-agent --track 1 --track 1.1
```

A push to `latest` or a manual upload workflow run on that branch publishes
each artifact once to the selected channels. Keep `main` in sync except for
`VERSION`. The scheduled Renovate workflow reads its configuration on
`main` and proposes version changes against `latest`.
