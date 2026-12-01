# 10. Your own PC as your Muse's second base (via Tailscale)

## Why

A Muse runs in a cloud VM. That is safe and always on, but it has two structural limits:

1. **Its network position is a datacenter.** Some sites block or heavily challenge datacenter IPs, and home-only or LAN-only services are simply not there.
2. **Its world is the VM.** Your real files, apps, and devices live on your own PC.

Joining both the VM and an always-on PC of yours to your private tailnet (Tailscale, or a self-hosted equivalent) gives your Muse a second base — your PC — without exposing anything to the public internet.

## First, try the second cloud-browser environment

Before building anything, check whether your agent platform offers more than one cloud-browser environment — and measure each one's egress yourself instead of trusting posts about it (values differ by account and region):

- Environments can differ in network position: one may exit through a hosting provider's network, another through an ISP-type network that risk checks treat more kindly. Which one is which is an empirical question for your account — measure it, don't assume it.
- Practical rule: when a site blocks or challenges the cloud browser, **start the task in the environment whose egress you measured as cleaner**. When it works in either, prefer whichever you verified. Always state the environment explicitly when you delegate a browser task; "the cloud browser" is ambiguous.
- Limits: egress addresses rotate, and an ISP-type exit is not a guarantee against fingerprinting or account-level checks. Verify per site, per flow.
- **A clean IP is not a master key.** Some sites challenge every cloud-browser environment at page load — there, the block is not explained by egress IP alone (browser or automation fingerprinting is the likely other factor). Scope the claim honestly: a cleaner exit helps sites that gate on IP reputation; it does not promise access to sites that also fingerprint the browser. Your own PC with a real browser (pattern C) remains the route for those.
- **Sessions are per-environment.** Signed-in state is NOT shared between environments: a dashboard that opens signed-in in one may show a sign-in page in the other. Treat each environment as a separate browser profile — sign in inside the environment you plan to work in, and check signed-in state before assuming a task can continue there.

If the second environment is enough, you may not need your PC for reachability at all. Your own PC remains the stronger, fully-yours option — and the only one that also gives patterns A and C.

## What it unlocks (verified patterns)

### A. Reach private services, privately
Run services on your PC — a file share, a local server, a home MCP server, a NAS UI — and let your Muse reach them over the tailnet only. Nothing is published; there is no public URL to leak or scan.

Practical notes:
- Reachability is per TCP service. "The machine is on the tailnet" does not mean "the service answers" — test the actual port with an actual request.
- Ping/ICMP proving nothing is normal in proxied setups; a successful TCP request is the only real test.
- Keep one canonical address per machine (IP or MagicDNS name) and stick to it.

### C. Borrow the PC itself
With SSH (and, where available, GUI automation on the PC), your Muse can operate apps that only exist on that machine, offload heavy batch compute from the shared VM, and use peripherals (tablets, local GPUs) that the VM will never have. Heavy jobs still need the completion protocol in guide 05.

If you later keep standing instructions on both the VM and your PC, decide a fixed priority order for resolving conflicts between them before the conflicts happen — do not just concatenate the files.

## Guardrails (non-negotiable)

- **Joining is the human's decision.** Adding any device — including the agent VM — to your tailnet is approved by you, and each new destination address may need its own approval. Never treat a pending approval as a failure or retry around it.
- **Least privilege on the tailnet.** Use ACLs/tags so the agent reaches the machines and ports its work needs, not everything you own by default.
- **Lock the tailnet if your setup supports it** (e.g., device signing / Tailnet Lock): new devices should need a signature from a device you control.
- **No public exposure as a shortcut.** If a route "works" only after publishing a service to the internet, stop and redesign it inside the tailnet.
- **Credentials stay in their vaults.** SSH keys and tokens are never pasted into chat, scripts, or this repository.
- **Clean up after work, on the PC as on the VM.** Windows, terminals, apps, and browser tabs the agent opened for a task get closed when the task ends — a desktop full of forgotten terminal windows is a real failure mode, paid for in a sluggish machine. Close only what the agent itself opened; anything whose origin is unclear stays untouched.
- **Write the setup down in TOOLS.md** (generalized form): which PC plays this role, which pattern (A/C) is in use, and how reachability was verified. Future sessions should not have to rediscover it.

## Minimal first version

1. Install Tailscale on your always-on PC and on the agent VM (using the platform's built-in client where one is provided — do not install a second client alongside it).
2. Approve the VM's join yourself; confirm status from both sides.
3. Pick ONE private service on the PC and reach it from the VM (pattern A). Record the verified route.
4. Stop there. Forwarding traffic through your PC for sites that refuse the VM's network position is an advanced option, outside this guide's scope — if a concrete need ever forces it, scope it to that one host, allowlisted, and stop it after use.
