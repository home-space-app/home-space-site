# Writes tools/docs/configuration.html (not committed): one card per environment variable.
# Each entry: (name, required, description HTML, [(label, value HTML), ...])
B = "<code>true</code> or <code>false</code>"
GROUPS = [
 ("database", "Database", "The compose file builds the database address for you.", [
  ("DATABASE_URL", True, "PostgreSQL connection URL. The compose file sets it without a password, which comes from <code>HOMESPACE_DB_PASSWORD</code>; set it yourself only for a database outside the compose file. A password in the URL must be percent-encoded where it has URL-special characters (<code>@ / : ?</code>), so prefer <code>HOMESPACE_DB_PASSWORD</code>.",
   [("Format", "<code>postgres://USER@HOST:PORT/DATABASE</code> or <code>postgres://USER:PASSWORD@HOST:PORT/DATABASE</code>"), ("Example", "<code>postgres://homespace@db:5432/homespace</code>"), ("Default", "none")]),
  ("HOMESPACE_DB_PASSWORD", True, "The password of the database user, used when <code>DATABASE_URL</code> has none, so it needs no URL encoding. <a href=\"/docs/compose.yaml\"><code>compose.yaml</code></a> also gives it to Postgres, which applies it only when the database is first created. <code>homespace-ctl</code> reads it too. Set this or <code>HOMESPACE_DB_PASSWORD_FILE</code>, not both.",
   [("Values", "text, e.g. from <code>openssl rand -hex 24</code>"), ("Default", "none, compose refuses to start without it")]),
  ("HOMESPACE_DB_PASSWORD_FILE", False, "Path of a file holding the database password, for Docker or Podman secrets. A trailing newline is ignored.",
   [("Values", "a file path inside the container"), ("Example", "<code>/run/secrets/db_password</code>"), ("Default", "unset")]),
 ]),
 ("tokens", "Sign-in tokens and secrets", "See also the <a href=\"/docs/#jwt-secret\">note on the signing secret</a> and <a href=\"/docs/#rotate\">rotating the secrets</a>.", [
  ("HOMESPACE_JWT_SECRET", True, "Secret that signs access tokens and one-time tickets. Anyone who knows it can sign tokens, so generate it and keep it private. Set this or <code>HOMESPACE_JWT_SECRET_FILE</code>, not both.",
   [("Values", "at least 32 characters, at least 10 different ones, not a <code>change-me…</code> placeholder"), ("Generate", "<code>openssl rand -base64 48</code>"), ("Default", "none, the server refuses to start without it")]),
  ("HOMESPACE_JWT_SECRET_FILE", False, "Path of a file holding the signing secret, for Docker or Podman secrets. A trailing newline is ignored.",
   [("Values", "a file path inside the container"), ("Example", "<code>/run/secrets/homespace_jwt_secret</code>"), ("Default", "unset")]),
  ("HOMESPACE_SECRETS_KEY", False, "Key that seals the secrets of authenticator apps (two-factor sign-in) in the database, so a backup does not give them away. Without it nobody can add an authenticator app; everything else works. Never lose it and never change it by hand: what it sealed opens with no other key, and the server refuses to start with a key other than the one it sealed with. Change it only with <a href=\"/docs/#rotate\"><code>homespace-ctl secrets rotate</code></a>. Set this or <code>HOMESPACE_SECRETS_KEY_FILE</code>, not both.",
   [("Values", "same rules as <code>HOMESPACE_JWT_SECRET</code>, and different from it"), ("Generate", "<code>openssl rand -base64 48</code>"), ("Default", "unset: no authenticator apps")]),
  ("HOMESPACE_SECRETS_KEY_FILE", False, "Path of a file holding the secrets key, for Docker or Podman secrets. A trailing newline is ignored.",
   [("Values", "a file path inside the container"), ("Example", "<code>/run/secrets/secrets_key</code>"), ("Default", "unset")]),
  ("HOMESPACE_JWT_SECRET_PREVIOUS", False, "No longer read: earlier versions kept a rotated-out signing secret here, which went on working. The server refuses to start while it is set (as with <code>HOMESPACE_SECRETS_KEY_PREVIOUS</code>). Remove it and rotate with <a href=\"/docs/#rotate\"><code>homespace-ctl secrets rotate</code></a>.",
   [("Default", "unset, and must stay unset")]),
  ("HOMESPACE_ACCESS_TTL_SECS", False, "Lifetime of an access token in seconds. Clients renew them in the background with their refresh token.",
   [("Values", "whole seconds"), ("Default", "<code>900</code> (15 minutes)")]),
  ("HOMESPACE_REFRESH_TTL_SECS", False, "Lifetime of a refresh token in seconds: how long a device stays signed in without being used.",
   [("Values", "whole seconds"), ("Default", "<code>2592000</code> (30 days)")]),
 ]),
 ("network", "Network and proxy", "", [
  ("HOMESPACE_PUBLIC_URL", False, "The address users open, without a trailing path. Required for single sign-on; otherwise it names the origin of the web client when a proxy does not pass <code>Host</code> on.",
   [("Values", "an <code>https://</code> URL (<code>http://</code> only for <code>localhost</code>)"), ("Example", "<code>https://files.example.com</code>"), ("Default", "unset")]),
  ("HOMESPACE_TRUST_FORWARDED_FOR", False, "Take the client's address from <code>X-Forwarded-For</code>. Failed sign-ins are counted per client address; behind a proxy, without this, every client counts as one. Leave it off when clients reach the server directly, as they could forge the header.",
   [("Values", B), ("Default", "<code>false</code>")]),
  ("HOMESPACE_BIND", False, "Address and port the server listens on. The image already listens on all interfaces in the container; change the published port with <code>HOMESPACE_PORT</code> instead.",
   [("Values", "<code>IP:PORT</code>"), ("Default", "<code>0.0.0.0:8080</code> in the image, <code>127.0.0.1:8080</code> outside it")]),
  ("HOMESPACE_PORT", False, "Host port the compose file publishes the server on (on <code>127.0.0.1</code>). The server only shows it on the administration page.",
   [("Values", "a port number"), ("Default", "<code>8080</code>")]),
 ]),
 ("storage", "Storage", "", [
  ("HOMESPACE_STORAGE", False, "Where file content is kept. Object storage (S3, Azure Blob) is planned.",
   [("Values", "<code>local</code>"), ("Default", "<code>local</code>")]),
  ("HOMESPACE_STORAGE_ROOT", False, "Directory of the file content for <code>local</code> storage. In the image it is the <code>/data</code> volume.",
   [("Values", "a directory path"), ("Default", "<code>/data</code> in the image, <code>./data</code> outside it")]),
  ("HOMESPACE_WEB_ROOT", False, "Directory with the web client the server serves. The image has it built in; unset means the server serves only the API.",
   [("Values", "a directory path"), ("Default", "<code>/srv/web</code> in the image")]),
 ]),
 ("uploads", "Uploads and transfers", "", [
  ("HOMESPACE_MAX_UPLOAD_BYTES", False, "Largest file accepted, however it is uploaded.",
   [("Values", "bytes"), ("Example", "<code>53687091200</code> (50 GiB)"), ("Default", "<code>10737418240</code> (10 GiB)")]),
  ("HOMESPACE_UPLOAD_CHUNK_BYTES", False, "Largest single upload request. Smaller files go up in one request, larger ones in chunks of this size. Keep it below the request limit of any proxy in front (nginx <code>client_max_body_size</code>; Cloudflare 100 MB). It does not limit the file size.",
   [("Values", "bytes"), ("Default", "<code>33554432</code> (32 MiB)")]),
  ("HOMESPACE_UPLOAD_EXPIRY_HOURS", False, "Unfinished chunked uploads that receive nothing for this long are deleted.",
   [("Values", "hours"), ("Default", "<code>24</code>")]),
  ("HOMESPACE_TRANSFER_TTL_HOURS", False, "Files sent to a device are deleted this long after they were sent, received or not.",
   [("Values", "hours, at least <code>1</code>"), ("Default", "<code>24</code>")]),
  ("HOMESPACE_MAX_TRANSFER_BYTES", False, "Most bytes one transfer to a device may hold.",
   [("Values", "bytes"), ("Default", "unset: no limit beyond <code>HOMESPACE_MAX_UPLOAD_BYTES</code> per file")]),
 ]),
 ("housekeeping", "Housekeeping", "", [
  ("HOMESPACE_USER_DELETION_DELAY_MINUTES", False, "A user an administrator deleted is removed with all their files this long afterwards. Until then the deletion can be cancelled.",
   [("Values", "minutes"), ("Default", "<code>10</code>")]),
  ("HOMESPACE_CHANGES_RETENTION_DAYS", False, "How long the change journal keeps entries. Clients offline for longer do a full resync.",
   [("Values", "days"), ("Default", "unset: the journal is compacted to the latest entry per file and kept")]),
 ]),
 ("oidc", "Single sign-on (OpenID Connect)", "Setting <code>HOMESPACE_OIDC_ISSUER</code> turns single sign-on on. Guides: <a href=\"/docs/keycloak/\">Keycloak</a>, <a href=\"/docs/oidc/\">other providers</a>.", [
  ("HOMESPACE_OIDC_ISSUER", False, "Issuer URL of the provider; turns single sign-on on. Must match the <code>issuer</code> of the provider's discovery document exactly. Needs <code>HOMESPACE_OIDC_CLIENT_ID</code> and <code>HOMESPACE_PUBLIC_URL</code>.",
   [("Values", "an <code>https://</code> URL"), ("Example", "<code>https://auth.example.com/realms/homespace</code>"), ("Default", "unset: single sign-on off")]),
  ("HOMESPACE_OIDC_CLIENT_ID", False, "Client ID registered at the provider. Required with an issuer.",
   [("Values", "text"), ("Default", "unset")]),
  ("HOMESPACE_OIDC_CLIENT_SECRET", False, "Client secret registered at the provider. Set this or <code>HOMESPACE_OIDC_CLIENT_SECRET_FILE</code>, not both.",
   [("Values", "text"), ("Default", "unset")]),
  ("HOMESPACE_OIDC_CLIENT_SECRET_FILE", False, "Path of a file holding the client secret, for Docker or Podman secrets. A trailing newline is ignored.",
   [("Values", "a file path inside the container"), ("Example", "<code>/run/secrets/oidc_client_secret</code>"), ("Default", "unset")]),
  ("HOMESPACE_OIDC_SCOPES", False, "Scopes requested from the provider, separated by spaces.",
   [("Values", "space-separated scopes, including <code>openid</code>"), ("Example", "<code>openid profile email groups</code>"), ("Default", "<code>openid profile email</code>")]),
  ("HOMESPACE_OIDC_NAME", False, "Label of the sign-in button.",
   [("Values", "text"), ("Default", "<code>Single sign-on</code>")]),
  ("HOMESPACE_OIDC_REQUIRED_GROUP", False, "Only users with this group in their ID token may sign in through the provider.",
   [("Values", "a group name as the provider sends it"), ("Example", "<code>family</code>"), ("Default", "unset: every user of the provider")]),
  ("HOMESPACE_OIDC_GROUPS_CLAIM", False, "ID token claim that lists the user's groups, as one string or a list of strings.",
   [("Values", "a claim name"), ("Example", "<code>https://files.example.com/groups</code> (Auth0)"), ("Default", "<code>groups</code>")]),
  ("HOMESPACE_PASSWORD_LOGIN", False, "Allow signing in with a username and password. Set <code>false</code> to turn passwords off: users sign in through the provider, and local accounts with a passkey. Turn it off only after an administrator has signed in through the provider.",
   [("Values", B), ("Default", "<code>true</code>")]),
 ]),
]

RUST_LOG = """
    <h2 id="logging">Logging</h2>
    <div class="env-list">
      <section class="env" id="RUST_LOG">
        <h3><a href="#RUST_LOG">RUST_LOG</a></h3>
        <p>Which log messages the server writes to its output (<code>docker compose logs server</code>). A list of directives separated by commas: a bare level applies to everything, <code>target=level</code> to one part of the server.</p>
        <dl>
          <dt>Levels</dt><dd><code>off</code>, <code>error</code>, <code>warn</code>, <code>info</code>, <code>debug</code>, <code>trace</code> (each includes the ones before it)</dd>
          <dt>Targets</dt><dd><code>homespace</code> (startup, background jobs, commands), <code>api</code> (requests), <code>auth</code> (sign-in and single sign-on), <code>files</code> (uploads, storage, transfers), <code>search</code> (the search index), and libraries such as <code>sqlx</code> (database) and <code>hyper</code> (HTTP)</dd>
          <dt>Default</dt><dd><code>info</code></dd>
        </dl>
        <div class="table-wrap"><table>
          <thead><tr><th>Value</th><th>Logs</th></tr></thead>
          <tbody>
            <tr><td><code>info</code></td><td>Startup, migrations, warnings and errors. Right for most servers.</td></tr>
            <tr><td><code>warn</code></td><td>Only warnings and errors.</td></tr>
            <tr><td><code>info,files=debug</code></td><td>Also why a transfer to a device was refused.</td></tr>
            <tr><td><code>info,sqlx=debug</code></td><td>Also every database query, for database problems.</td></tr>
            <tr><td><code>debug,sqlx=warn</code></td><td>Debug output of the server and its libraries, without each database query.</td></tr>
          </tbody>
        </table></div>
        <p><code>debug</code> and <code>trace</code> are verbose and can include file paths and database queries: use them for troubleshooting, then go back to <code>info</code>.</p>
      </section>
    </div>
"""

out = ["Environment variables|Every environment variable the Home Space server reads, such as HOMESPACE_JWT_SECRET, HOMESPACE_PUBLIC_URL, the OIDC settings and RUST_LOG, with accepted values and defaults.",
"""    <div class="kicker">Reference</div>
    <h1>Environment variables</h1>
    <p class="lede">Everything the server reads from its environment. With the <a href="/docs/">compose setup</a>, put them in <code>/opt/homespace/.env</code> and recreate the server: <code>sudo docker compose up -d --force-recreate server</code>.</p>
    <p>Empty values count as unset. Booleans accept <code>true</code> or <code>false</code>; sizes are in bytes. The server checks the settings on start and stops with a message naming the variable if one is wrong.</p>"""]
idx = ['    <div class="table-wrap"><table><thead><tr><th>Group</th><th>Variables</th></tr></thead><tbody>']
for gid, gtitle, _, items in GROUPS:
    links = ", ".join(f'<a href="#{n}"><code>{n}</code></a>' for n, *_ in items)
    idx.append(f'      <tr><td><a href="#{gid}">{gtitle}</a></td><td>{links}</td></tr>')
idx.append('      <tr><td><a href="#logging">Logging</a></td><td><a href="#RUST_LOG"><code>RUST_LOG</code></a></td></tr>')
idx.append('    </tbody></table></div>')
out.append("\n".join(idx))
for gid, gtitle, intro, items in GROUPS:
    out.append(f'    <h2 id="{gid}">{gtitle}</h2>')
    if intro: out.append(f'    <p>{intro}</p>')
    out.append('    <div class="env-list">')
    for name, req, desc, rows in items:
        tag = '<span class="tag tag--req">Required</span>' if req else ''
        dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
        out.append(f'      <section class="env" id="{name}">\n        <h3><a href="#{name}">{name}</a>{tag}</h3>\n        <p>{desc}</p>\n        <dl>{dl}</dl>\n      </section>')
    out.append('    </div>')
out.append(RUST_LOG)
out.append('    <nav class="doc-pager" aria-label="Pages"><a href="/docs/oidc/">← Other OIDC providers</a><a href="/docs/">Install the server →</a></nav>')
open(__import__("pathlib").Path(__file__).with_name("configuration.html"), "w").write("\n".join(out) + "\n")
