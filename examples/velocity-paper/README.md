# Paper behind Velocity

This is a small modern-forwarding example for a Paper backend and a Velocity proxy. The code blocks are setting snippets, not complete configuration files. Check the docs for the versions you install.

## Velocity

Add the matching settings to `velocity.toml`:

```toml
bind = "0.0.0.0:25565"
online-mode = true
player-info-forwarding-mode = "modern"
forwarding-secret-file = "forwarding.secret"

[servers]
main = "127.0.0.1:25566"
try = ["main"]
```

Keep `forwarding.secret` private. Generate a new random value for each network and copy it into Paper's Velocity secret setting. Never reuse this example or publish the actual value.

## Paper backend

For a proxy on the same host, bind the backend to loopback and turn off backend authentication:

```properties
server-ip=127.0.0.1
server-port=25566
online-mode=false
```

In `spigot.yml`, leave legacy forwarding disabled:

```yaml
settings:
  bungeecord: false
```

In `config/paper-global.yml`, enable Velocity forwarding and use the same secret as the proxy:

```yaml
proxies:
  velocity:
    enabled: true
    online-mode: true
    secret: "replace-this-with-your-private-forwarding-secret"
```

If the proxy and backend are on different hosts, use a private network or authenticated tunnel and allow the backend port only from the proxy. Modern forwarding adds a signed forwarding check; it does not replace a firewall. Check both the cloud firewall and the host firewall.

## Networks using offline accounts

The example above has Velocity authenticate accounts. AuthMe's documented Velocity offline-mode setup uses legacy forwarding, or BungeeGuard on a shared or otherwise untrusted host. It does not use Velocity modern forwarding. Set `online-mode = false`, install AuthMe on the backend that handles login, and install the matching AuthMeVelocity plugin on Velocity. Check the generated plugin configs for the exact keys supported by your releases.

Keep backend ports private. This example binds the backend servers to loopback because Velocity and Paper share a host. On separate hosts, use a private network or authenticated tunnel and firewall each backend so only trusted proxies can reach it.

In `velocity.toml`:

```toml
online-mode = false
player-info-forwarding-mode = "legacy"

[servers]
auth = "127.0.0.1:25566"
main = "127.0.0.1:25567"
try = ["auth"]
```

For Paper backends, set `online-mode=false` in `server.properties` and enable legacy proxy mode in `spigot.yml`:

```yaml
settings:
  bungeecord: true
```

With BungeeGuard, follow its setup for Velocity and the backend instead of the plain legacy forwarding mode shown above.

On each AuthMe backend, enable the proxy hook and turn off the database cache:

```yaml
Hooks:
  bungeecord: true
  sendPlayerTo: ""
  proxySharedSecret: "replace-with-the-same-private-authme-secret"

DataSource:
  caching: false
```

In the AuthMeVelocity config, list the AuthMe server and set the destination after login:

```yaml
authServers:
  - auth
toServerAfterLogin: main
proxySharedSecret: "replace-with-the-same-private-authme-secret"
```

The AuthMe secret is separate from any forwarding or BungeeGuard secret. Do not reuse one value for multiple purposes. `authServers` should list only servers that run AuthMe. Leave `sendPlayerTo` empty when AuthMeVelocity handles the post-login server switch. Use the generated AuthMeVelocity config to set pre-login command, chat, and server-switch restrictions; their exact keys can vary by release.

Keep all secrets out of public repositories. AuthMe recommends `DataSource.caching: false` when multiple backends share login state. Test registration, login, queue entry, server switches, and reconnects with your exact versions before opening the network to players.

References: [Velocity forwarding](https://docs.papermc.io/velocity/player-information-forwarding/), [Velocity server security](https://docs.papermc.io/velocity/security/), [Paper global configuration](https://docs.papermc.io/paper/reference/global-configuration/), and [AuthMe proxy setup](https://github.com/AuthMe/AuthMeReloaded/wiki/Proxy-Configuration).

## Queue routing with ajQueue

If Velocity tries a queue backend before the game server, ajQueue can bypass that extra connection when it would send the player straight into the game. In `plugins/ajqueue/config.yml`:

```yaml
queue-servers:
  - queue:main
queue-server-delay: 0
skip-queue-server-if-possible: true
force-queue-server-target: true
```

Use the server names from `velocity.toml` in `queue:main`. With the skip enabled, players go straight to `main` when ajQueue can send them there right away; otherwise they enter the waiting queue. Keep the delay at `0` because ajQueue only uses a queue-server delay when skipping is disabled. The queue still holds players when the main server is full or unavailable.

See [ajQueue's main config](https://wiki.ajg0702.us/ajQueue/configs/main) for the rest of its settings.
