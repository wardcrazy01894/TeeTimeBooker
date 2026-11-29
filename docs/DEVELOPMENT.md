# Development

Back to the [README](../README.md).

```bash
uv run pytest                        # tests
uv run pytest -m "not integration"   # skip live-network tests (CI default)
uv run mypy                          # strict type-check (must pass to merge)
uv run ruff check . && uv run ruff format .
git config core.hooksPath .githooks  # once per clone: pre-push runs CI's checks
```

Work is strict red-green TDD; see [CLAUDE.md](../CLAUDE.md). CI gates every merge on five checks:
`test / lint / typecheck`, `docker build`, `docker smoke`, `bicep lint` and `secret scan`.

<details>
<summary><b>Live ForeUP drift canary</b> (manual, before a weekend)</summary>

<br>

`tests/test_foreup_canary.py` is the only guard that catches ForeUP changing its login,
reservation or slot shape (or `BLIND_POST_TEMPLATE` drift) before a 06:00 drop; respx tests only
check what the bot sends. It is `integration`-marked, skips without credentials, and does NOT
book. Also in AZURE_PLAN §10.4.

```bash
MB_USERNAME=… MB_PASSWORD=… uv run pytest -m integration tests/test_foreup_canary.py -v
```

</details>

<details>
<summary><b>Cosmos tenant-store conformance</b> (manual)</summary>

<br>

CI runs the full `TenantStoreConformance` suite over an in-process fake of the Cosmos container
API. The same suite runs against the real free-tier `dev` database, `integration`-marked and
skipped unless the variables below are set. It uses only the `tenant-ci` / `global-ci` containers
(the `-ci` suffix is required), authenticates with your `az login` (key auth is disabled), and
needs your principal to hold Data Contributor on those containers (MULTIUSER_PLAN §10.5). Every
test EMPTIES both CI containers, so run it from one machine at a time.

```bash
az login
TENANT_COSMOS_ENDPOINT=https://cosmos-teetime-shared.documents.azure.com:443/ \
TENANT_COSMOS_CONTAINER_SUFFIX=-ci TENANT_COSMOS_DATABASE=dev \
  uv run pytest -m integration tests/tenant/cosmos/test_cosmos_store.py -v
```

</details>
