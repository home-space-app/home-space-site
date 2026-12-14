# Site updates

Which Home Space release the site describes, and what each update of the site added. Update this
file whenever the site is brought in line with a newer release of
[home-space](https://github.com/home-space-app/home-space).

## Current

| | |
|---|---|
| Home Space version | **v0.15.1** (`f3ee843`, 2026-11-28) |
| Previous version | v0.10.0 (site updated 2026-11-16) |
| Site updated | 2026-11-28 |

To bring the site up to date, compare the home-space history since the commit above
(`git log f3ee843..` in `../home-space`), then update `src/pages/index.astro` (features, apps,
roadmap), the docs in `src/pages/docs/` and `src/data/configuration.ts`, `public/docs/compose.yaml`,
the dates in `src/pages/sitemap.xml.ts`, add a News entry in `src/content/news/`, and add a section below.

## v0.10.0 → v0.15.1 (site updated 2026-11-28)

### Security and sign-in

- **Protected folders**, end to end encrypted. A folder is locked with a password or with a
  security key (YubiKey or any FIDO2 key with `hmac-secret`). The client encrypts names and
  content; the server only stores ciphertext. Unlock, Lock, Lock all, inactivity lock, change
  password, recovery key, unprotect, and resuming a protect or unprotect that stopped.
  - Web: password folders. Security-key folders show locked with **Open in the desktop app**
    (a `home-space://` link).
  - Desktop: password and security-key folders (Linux and macOS; security keys not yet on Windows).
  - Android: password and security-key folders over NFC and USB-C, and encryption of newly added
    files. The phone itself as an encryption key is built but not yet tried on devices.
  - A warning before removing the last encryption key.
  - Deleting inside a protected folder deletes for good; protected folders are kept out of search,
    shares and the recycle bin.
- **Two-factor sign-in** for local accounts: authenticator app (TOTP) and one-time recovery codes.
  Administrators reset it in the user's panel or with `homespace-ctl user reset-2fa`.
- **Passkeys and security keys** (WebAuthn): passwordless sign-in, or as the second step.
- **Confirming sensitive changes**: changing the password or second factors asks for a recent
  sign-in.
- **Sign in through the browser**: desktop, Android and iOS sign in on the server's own page
  (PKCE authorization code flow), so passwords, two-factor, passkeys and single sign-on work the
  same everywhere.
- **Single sign-on users**: the provider keeps their second factors and passkeys; setting a
  password for one turns them into a local account. `HOMESPACE_PASSWORD_LOGIN=false` now leaves
  passkeys for local accounts.
- **Secret rotation**: `homespace-ctl secrets rotate` replaces the JWT secret and the new secrets
  key together and signs everyone out. `HOMESPACE_JWT_SECRET_PREVIOUS` and
  `HOMESPACE_SECRETS_KEY_PREVIOUS` are refused at start.
- Security review fixes for protected folders and sign-in; flood protection and anti-phishing
  wording for the browser sign-in.

### Server and administration

- **`homespace-ctl`**, a separate administration tool (in the image and on every release for
  Linux, Windows and macOS). The `homespace` binary only serves now: `homespace user ...` is
  `homespace-ctl user ...`.
- **Guided install**: `homespace-ctl install` asks a few questions (Docker or Podman, secret files
  or `.env`, volumes or host folders with a dedicated user, nginx, public URL, passwords or single
  sign-on), writes `compose.yaml` and `.env`, starts the server and creates the first administrator.
- New settings: `HOMESPACE_SECRETS_KEY` (`_FILE`), `HOMESPACE_DB_PASSWORD` (`_FILE`) read by
  the server itself, `HOMESPACE_OIDC_CLIENT_SECRET_FILE`.
- **Multi-tenancy** groundwork: tenants with their own domains, users, secrets and identity
  provider (`HOMESPACE_TENANT_MODE=host`, per-tenant `_n` variables). Not on the site yet: there is
  no command to add a tenant.
- Server refactoring and RFC 9457 problem responses with readable error messages.
- The server records the sign-in method and when each client was authorized.

### Apps

- **Version check**: clients report their version; each app shows whether it matches the server
  (green, yellow, red) and names the features an older server lacks. A "New version available"
  notice for the latest GitHub release (in the web client for administrators).
- **Duplicate finder** (web): files with the same content, and files that are an old version of
  another, in tabs.
- **PDF and video viewers** in the clients; viewers open in a popup on the web; zoomable images on
  Android.
- **Devices**: remove a device from the list; Android can rename devices and change who can send
  to them.
- **Desktop**: redesigned; lower memory use; PDF viewer optimizations.
- **Android**: creating text files, auto-upload improvements, AAB builds for the Play Store.
- Clients send a user agent.

### Site changes in this update

- Features: added Protected folders, Two-factor sign-in, Passkeys, Duplicate finder, Version
  check and Guided install (browser sign-in is described in the docs only, to keep the grid even); updated Device aware, Secure by default and
  Built-in viewers.
- Apps: desktop platforms and packages (Flatpak, `.deb`, `.rpm`, macOS, Windows zip, which the
  site did not list before), protected folders on desktop and Android.
- Roadmap: protected folders, two-factor and passkeys, guided install and version check done.
- Quick start: `docker compose exec app homespace-ctl user add me --admin` (the old
  `run --rm app user add` no longer works).
- Docs: new **Guided install** page; install guide moved to `homespace-ctl`, added
  `HOMESPACE_SECRETS_KEY`, two-factor and passkeys, protected folders and secret rotation;
  `compose.yaml` keeps the password out of `DATABASE_URL`; configuration reference and the single
  sign-on pages updated.
- Not changed: the app screenshots, which predate the desktop redesign.
