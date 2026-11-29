# Publishing org.openplacerules/mcp to the official MCP Registry

The official registry hosts metadata only. A stdio server needs a public
package first. npm signup is bot-walled, so this server is published as a
public OCI image instead of an npm package.

## Package

- Registry name: `org.openplacerules/mcp` (DNS auth on the openplacerules.org apex)
- Image: `ghcr.io/openplacerules/mcp:0.3.0` (also tagged `latest`)
- Ownership check: the image config label
  `io.modelcontextprotocol.server.name=org.openplacerules/mcp`
- `server.json` uses `"registryType": "oci"` and puts the version in
  `identifier` (no `version` or `registryBaseUrl` on the package)
- Dockerfile and `.github/workflows/ghcr-mcp.yml` build and push the image
  and set the GHCR package to public

## Steps

1. Bump `version` in the root `package.json` and in `server.json`, and update
   the OCI identifier tag to match (for example `ghcr.io/openplacerules/mcp:0.3.1`).
2. Push to `main`. The `ghcr-mcp` workflow publishes
   `ghcr.io/openplacerules/mcp:<version>` and `:latest`. GitHub has no API
   to change GHCR visibility, so the first time the package exists, set it
   to Public in the package settings:
   https://github.com/users/openplacerules/packages/container/mcp/settings
   Later pushes stay public. The workflow fails if an anonymous pull does not work.
3. After the image is public, install `mcp-publisher` and log in with the
   Ed25519 key (kept off the repo, at `/home/box/.openplacerules/mcp-registry-ed25519.pem`
   on the project box):

   ```bash
   KEY_FILE="$(mktemp)"
   (umask 077; openssl pkey -in /home/box/.openplacerules/mcp-registry-ed25519.pem -noout -text \
     | sed -n '/priv:/,/pub:/p' | sed '1d;$d' | tr -d ' :\n' > "$KEY_FILE")
   mcp-publisher login dns --domain openplacerules.org --private-key-file "$KEY_FILE"
   rm -f "$KEY_FILE"
   mcp-publisher publish packages/mcp/server.json
   ```

4. Check: `curl "https://registry.modelcontextprotocol.io/v0/servers?search=openplacerules"`

The npm package in this directory can still be built with
`npm run mcp-package` (and still has `mcpName` for a future npm publish). It
is not the official registry artifact.

The registry is in preview; breaking changes or data resets may occur.

## npm (`npx -y @openplacerules/mcp`): publish-ready, NOT published

Why it's worth doing: most MCP client setup snippets (Claude Desktop, Claude Code, Cursor,
VS Code, Windsurf) use `npx`, and most users have Node but not Docker. Today the
registry entry only offers the OCI image, so a client needs Docker running to install
it. A registry entry can list both packages, so adding npm keeps the image and adds a
zero-install path. npm search and MCP directories that crawl npm also start finding it.

State (checked 2026-11-29): `@openplacerules/mcp`, `openplacerules-mcp` and
`openplacerules` all return 404 on registry.npmjs.org, so the names are free. `npm run
mcp-package` builds this directory: package.json with `bin: openplacerules-mcp`,
`mcpName`, `repository.directory`, `files` and `publishConfig.access=public`, plus a
README with client snippets. The packed tarball (15 files, ~256 kB) runs with
`npx -y --package <tgz> openplacerules-mcp` and answers initialize, tools/list and
check_place_rules over stdio. `npm publish --dry-run` passes.

### The one account step (a person has to do this; it needs a sign-up)

1. Create an npm account at https://www.npmjs.com/signup, then turn on 2FA.
2. Create the free organisation **openplacerules** at https://www.npmjs.com/org/create.
   It owns the `@openplacerules` scope. (Without an org, change the name to unscoped
   `openplacerules-mcp` in scripts/build_mcp_package.js and this file.)

### First publish (from a logged-in machine)

```bash
npm run mcp-package
cd packages/mcp
npm login                      # browser + 2FA
npm publish --access public    # or: npm stage publish, then approve it on npmjs.com
npm view @openplacerules/mcp version
```

### Then add npm to the registry entry (bump the version, e.g. 0.3.1)

Add this second object to `packages` in server.json. The registry checks that the npm
package's `mcpName` equals `org.openplacerules/mcp` (it already does), then run
`mcp-publisher publish` as in step 3 above:

```json
{ "registryType": "npm", "identifier": "@openplacerules/mcp", "version": "0.3.1", "transport": { "type": "stdio" } }
```

### Later releases with no token (optional)

After the first publish, on npmjs.com go to the package, then Settings → Trusted Publisher → GitHub Actions
(`openplacerules/openplacerules.github.io`, workflow `npm-mcp.yml`). Then add a
workflow_dispatch workflow with `permissions: { id-token: write, contents: read }` that
runs `npm run mcp-package && cd packages/mcp && npm publish` on Node 24. Either kind of
publish has to be finished within 2 days of creating the trusted publisher, or the
configuration expires.
