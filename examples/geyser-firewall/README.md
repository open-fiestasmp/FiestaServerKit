# Geyser ports and firewalls

Open the ports that match Geyser’s configured transport on both the host firewall and the cloud firewall. Fiesta’s Oracle proxy currently uses Geyser port `19132`, `transport: both`, and WebRTC port `19133`.

| Service | Protocol | Port |
|---|---|---:|
| Java proxy | TCP | 25565 |
| Geyser signaling | TCP | 19132 |
| Geyser gameplay | UDP | 19132 |
| WebRTC | UDP | 19133 |

For a public OCI server, add an ingress rule for each protocol and port. Use `0.0.0.0/0` only when players need to connect from anywhere; use a narrower source range when access is limited. Add matching IPv6 rules if the server accepts IPv6 traffic.

On Ubuntu with UFW, the matching rules are:

```sh
sudo ufw allow 25565/tcp
sudo ufw allow 19132/tcp
sudo ufw allow 19132/udp
sudo ufw allow 19133/udp
sudo ufw status
```

Do not expose Paper or queue backend ports to the public internet. Keep them on loopback, a private network, or an authenticated tunnel, and let the proxy reach them. For networks that accept offline accounts, use trusted proxy forwarding and keep its shared secret private; see the [Velocity and Paper example](../velocity-paper/README.md).

A port rule alone does not prove Bedrock can join. Test from an external Bedrock client after changing the Geyser configuration or firewall. Geyser’s [port-forwarding guide](https://geysermc.org/wiki/geyser/port-forwarding/) explains the TCP signaling, UDP gameplay, and WebRTC port requirements.

## Check from outside the server network

For built-in signaling with RakNet enabled, run the included read-only check
from another network. It requests `/v1/join` over TCP and sends one RakNet
status ping over UDP to the same port.

```sh
python3 check_geyser.py play.example.com --port 19132
```

A failed TCP check with a successful UDP ping can leave newer Bedrock clients
unable to join. Check the security list associated with the instance's subnet
and any network security groups attached to its VNIC. On OCI, add a stateful
ingress rule for TCP destination port 19132 from the intended player CIDR.
With `transport: both` and the example WebRTC port, also allow UDP 19132 and
UDP 19133. Keep source ports unrestricted for these rules. Public servers can
use `0.0.0.0/0` as the IPv4 source. Add IPv6 rules only if you serve IPv6.

A passing check covers signaling and RakNet status. It does not test WebRTC
on the separate UDP port, account authentication or gameplay. Verify a join
with a supported Bedrock client from another network. Geyser's
[NetherNet guide](https://geysermc.org/blog/preparing-for-nethernet/) explains
the signaling and gameplay transports.

When testing from the server itself, local NAT can return a UDP reply from a
different address. The checker reports that separately because it cannot
confirm public reachability. Repeat the check from another network before
changing firewall rules.

To check Java status, Geyser signaling and RakNet together, run

```sh
python3 -B check_public_routes.py play.example.com
```

The check makes three attempts per endpoint and reports each result separately.
Its elapsed times include the full status exchange. They do not measure gameplay
latency. The GitHub Actions **Public route check** runs from an external runner
for changes in this directory and can be run manually from the default branch.
It reports a failure if any attempt fails. The runner's network may restrict
UDP, so confirm failures from another network before changing production.
WebRTC and authenticated gameplay still need a real Bedrock client.
