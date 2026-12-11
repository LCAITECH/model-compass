# Deploying Model Compass

How the public instance runs: one Docker container on a Linux host,
reached through the host's existing Cloudflare Tunnel at a hostname such
as `modelcompass.lcaitech.com`. The port is bound to localhost only, Cloudflare
terminates HTTPS, and the container is capped at 256 MB of RAM and half
a CPU so it doesn't crowd other projects on the same machine.

The app has no database and no background jobs: it loads `dataset/` at
startup and answers each request in memory. One worker is enough.

## Prerequisites on the host

- Docker Engine with the Compose plugin (`docker compose version`).
- A clone of this repository (for example `~/model-compass`).
- A running `cloudflared` container with host networking, managed from
  the Cloudflare Zero Trust dashboard.

## First deploy

1. **Check the port is free.** The container listens on `127.0.0.1:8070`.
   If something else holds it, copy `deploy/.env.example` to
   `deploy/.env` and set `COMPASS_PORT`.

2. **Build and start.**

   ```bash
   docker compose -f deploy/compose.yaml up -d --build
   docker compose -f deploy/compose.yaml ps      # wait for "healthy"
   docker stats --no-stream model-compass        # memory and CPU use
   ```

3. **Publish the hostname.** In Cloudflare Zero Trust → Networks →
   Tunnels → your tunnel → Public Hostname → Add:
   subdomain `modelcompass`, domain `lcaitech.com`, service type `HTTP`,
   URL `localhost:8070`. Cloudflare creates the DNS record itself.

   If the tunnel is configured locally (a `config.yml` with `ingress:`
   rules) instead of from the dashboard, add the equivalent rule above the
   final catch-all and restart `cloudflared`:

   ```yaml
   - hostname: modelcompass.lcaitech.com
     service: http://localhost:8070
   ```

## Updating

```bash
bash deploy/update.sh
```

It fetches `origin/main`, does nothing if the clone is already there, and
otherwise fast-forwards, rebuilds and restarts the container (a few
seconds without service). It then checks that the home page answers 200 and
that a recommendation renders; if not within 60 seconds it puts the previous
image and commit back and exits with an error. `--force` rebuilds even when
nothing moved. It refuses to run on a clone with local changes, because a
rollback resets the working tree. To rehearse the rollback without a bad
commit: `MC_SMOKE_PATH=/does-not-exist bash deploy/update.sh --force`.

By hand, the same thing without the safety net:

```bash
git pull
docker compose -f deploy/compose.yaml up -d --build
```

Dataset edits (prices, new models, retirements) ship the same way: the
dataset is read at startup, so a rebuild picks them up. When
`tests/test_catalog_dates.py` starts failing because a dated fact has
passed, fix the dataset, merge, and redeploy; until then the public site
keeps showing the old value.

To roll back, check out the previous commit and run the same `up -d
--build`. To stop it: `docker compose -f deploy/compose.yaml down`.
