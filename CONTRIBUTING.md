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

1. Push the version change to `latest`. The **Publish SDK to edge** workflow
   builds Ubuntu 24.04 and 26.04 for amd64 and arm64 and uploads each SDK to
   `latest/edge`. Keep `main` in sync except for `VERSION`.
2. Record the four edge revision numbers from the [Store channel map](https://api.charmhub.io/v2/sdks/info/hermes-agent?fields=channel-map,version).
   Test those packages in a scratch Workshop using `channel: latest/edge`.
   Run Medic's integration tests separately before promoting.
3. In GitHub Actions, select **Promote SDK**, then **Run workflow**.
   Choose the `latest` branch and enter the four tested revision numbers
   separated by spaces. The equivalent CLI command is
   `gh workflow run promote.yml --ref latest -f revisions="REV1 REV2 REV3 REV4"`.
4. The workflow verifies the edge revisions, platforms and version, checks
   each download's SHA3-384 digest and SDK metadata, and runs Hermes on
   native runners. It checks edge again before releasing the same revisions
   to `latest/stable`. Verify all four revisions in the Store. Releases happen
   one at a time, so a Store error can leave a partial rollout.

`bash scripts/release-channels` previews the intended stable channels for
the [upstream tag format](https://github.com/NousResearch/hermes-agent/blob/v1.1.1/hermes_cli/update_channel.py).
Only `latest/stable` is enabled for promotion while major tracks await Store
approval. Renovate reads its configuration on `main` and proposes version
changes against `latest`.
