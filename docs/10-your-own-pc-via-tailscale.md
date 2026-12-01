# 10. Your own PC as your Muse's second base (via Tailscale)

> Generalized draft. No personal hostnames, addresses, or ports.

## Why

A Muse runs in a cloud VM. That is safe and always on, but it has two structural limits:

1. **Its network position is a datacenter.** Some sites block or heavily challenge datacenter IPs, and home-only or LAN-only services are simply not there.
2. **Its world is the VM.** Your real files, apps, and devices live on your own PC.

Joining both the VM and an always-on PC of yours to your private tailnet (Tailscale, or a self-hosted equivalent) gives your Muse a second base — your PC — without exposing anything to the public internet.

## First, try the second cloud-browser environment (verified 2026-11-27)

Before building anything, check whether your agent platform offers more than one cloud-browser environment — and measure each one's egress yourself instead of trusting posts about it (values differ by account region):

- In our own measurement (Japan account, 2026-11-27): **Environment 1** exited via Cloudflare (AS13335, AS type: Hosting, "Hosting detected"). **Environment 2** exited via an ISP network (AS55391 INTERNET MULTIFEED, AS type: ISP, hosting/VPN/proxy not detected).
- A widely shared post reported the same pattern for a US account (Env 1 Cloudflare hosting vs. Env 2 a US cable ISP, with a far lower IP-risk score for Env 2). The region and ISP differ; the pattern — Env 2 is the ISP-type, cleaner egress — matched.
- Practical rule: when a site blocks or challenges the cloud browser, **start the task in Environment 2**. When it works in either, prefer whichever you verified. Always state the environment explicitly when you delegate a browser task; "the cloud browser" is ambiguous.
- Limits: egress addresses rotate, and an ISP-type exit is not a guarantee against fingerprinting or account-level checks. Verify per site, per flow.
- **A clean IP is not a master key (verified 2026-11-27).** On x.com, BOTH environments returned HTTP 403 at page load in the cloud browser — the block there is not explained by egress IP alone (browser/automation fingerprinting is the likely other factor, unproven). Scope the claim honestly: an ISP-type exit helps sites that gate on IP reputation; it does not promise access to sites that also fingerprint the browser. Your own PC with a real browser (pattern B/C) remains the route for those.
- **Sessions are per-environment (verified 2026-11-27).** Signed-in state is NOT shared between environments: a dashboard that opens signed-in in Environment 2 may show a sign-in page in Environment 1, and vice versa. Treat each environment as a separate browser profile — sign in inside the environment you plan to work in, and check signed-in state before assuming a task can continue there.

If Environment 2 is enough, you may not need pattern B below at all. Your own PC remains the stronger, fully-yours option — and the only one that also gives patterns A and C.

## What it unlocks (verified patterns)

### A. Reach private services, privately
Run services on your PC — a file share, a local server, a home MCP server, a NAS UI — and let your Muse reach them over the tailnet only. Nothing is published; there is no public URL to leak or scan.

Practical notes:
- Reachability is per TCP service. "The machine is on the tailnet" does not mean "the service answers" — test the actual port with an actual request.
- Ping/ICMP proving nothing is normal in proxied setups; a successful TCP request is the only real test.
- Keep one canonical address per machine (IP or MagicDNS name) and stick to it.

### B. Borrow your PC's network position (the proxy-limit workaround)
When a site refuses the VM's datacenter egress, route *specific tools* out through your own PC instead:

- **SSH dynamic forwarding** from the VM to your PC gives a SOCKS tunnel whose exit is your home connection.
- Or place a **small CONNECT proxy on your PC**, bound to the tailnet only, with an **allowlist of destination hosts**, and point only the tools that need it at that proxy.

Rules that make this safe:
- Allowlist, never open relay. Only the hosts you named can be reached through it.
- Tailnet-only binding. The proxy must not listen on your LAN or the internet.
- Start it for the task, stop it after. A forwarding left running "just in case" is a liability, not a convenience.
- Verify the exit: compare the egress IP seen through the tunnel with the one seen directly from your PC. They should match before you trust the route.
- Expect per-site differences: some services also fingerprint the browser/user agent, so a home exit alone is not a guarantee — test the actual flow.

Note on scope: this is application-level forwarding through *your own PC*. It is different from a VPN "exit node" feature, which your agent platform may or may not support — do not assume it exists; the PC-side forwarding above works regardless.

### C. Borrow the PC itself
With SSH (and, where available, GUI automation on the PC), your Muse can operate apps that only exist on that machine, offload heavy batch compute from the shared VM, and use peripherals (tablets, local GPUs) that the VM will never have. Heavy jobs still need the completion protocol in guide 05.

When both the VM and your PC hold standing instructions, do not concatenate the files. Resolve conflicts in a fixed order: **current request → dated decision → project specification → host-specific procedure → shared defaults.** For cross-machine delegation, pass a compact three-item ticket instead of a file dump: (1) whose approval covers which action, (2) the project and the executing host, (3) the deliverable and who verifies it.

## Guardrails (non-negotiable)

- **Joining is the human's decision.** Adding any device — including the agent VM — to your tailnet is approved by you, and each new destination address may need its own approval. Never treat a pending approval as a failure or retry around it.
- **Least privilege on the tailnet.** Use ACLs/tags so the agent reaches the machines and ports its work needs, not everything you own by default.
- **Lock the tailnet if your setup supports it** (e.g., device signing / Tailnet Lock): new devices should need a signature from a device you control.
- **No public exposure as a shortcut.** If a route "works" only after publishing a service to the internet, stop and redesign it inside the tailnet.
- **Credentials stay in their vaults.** SSH keys and tokens are never pasted into chat, scripts, or this repository.
- **Clean up after work, on the PC as on the VM.** Windows, terminals, apps, and browser tabs the agent opened for a task get closed when the task ends — a hundred forgotten terminal windows is a real failure mode, measured in a sluggish machine. Close only what the agent itself opened; anything whose origin is unclear stays untouched.
- **Write the setup down in TOOLS.md** (generalized form): which PC plays this role, which pattern (A/B/C) is in use, how to start/stop any forwarding, and how you verified the exit. Future sessions should not have to rediscover it.

## Minimal first version

1. Install Tailscale on your always-on PC and on the agent VM (using the platform's built-in client where one is provided — do not install a second client alongside it).
2. Approve the VM's join yourself; confirm status from both sides.
3. Pick ONE private service on the PC and reach it from the VM (pattern A). Record the verified route.
4. Only if a concrete site is blocked from the VM, add pattern B for that site alone, with an allowlist of one host, and verify the egress IP match.
