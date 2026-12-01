# TOOLS.md — Environment Notes

<!-- TEMPLATE. Copy this file to ~/TOOLS.md and replace every <placeholder>.
     This file is the field notebook for your machines, tools, and connections:
     where things are, which versions, and what quirks were measured — with dates.
     A config file existing is NOT proof of a working connection. Record only
     what you verified, and how. No credential values ever appear in this file.
     HYGIENE: this file is present-tense only — live commands, verified paths,
     current constraints. Move resolved incident history to daily or project
     notes. Version-specific workarounds belong in a dated verification note
     linked from here; keep only the durable principle inline. Every entry
     carries its observation date and source: a past "verified" date is a
     snapshot of that day, not proof of the current state. -->

## Machines and access

<!-- One block per machine. Record the access route and the last verified date. -->

### <Machine 1 — e.g. "Personal laptop">

- Access: <e.g. "SSH alias `my-laptop` in ~/.ssh/config; key authentication verified working on <YYYY-MM-DD>">
- Notes: <quirks, e.g. "Screen capture requires the helper app to be registered in the OS privacy settings; the main app alone is not enough. Measured <YYYY-MM-DD>.">

### <Machine 2 — e.g. "Home desktop">

- Access: <route and verification date>
- Notes: <quirks>

## Tools installed home-locally

<!-- System-wide installs do not survive VM replacement (see the persistence guide).
     Keep durable tools under ~ and record them here: name, location, version, purpose. -->

| Tool | Location | Version | Used for |
|---|---|---|---|
| <tool name> | `~/workspace/tools/<tool>/` | <x.y.z> | <one line> |
| <tool name> | `~/.local/bin/<tool>` | <x.y.z> | <one line> |

## Connected services

<!-- One line per service: what it is connected as, and the last successful check.
     Account identifiers that are safe to note (display names) are fine;
     passwords, tokens, and keys are never written here. -->

- <Service A>: connected as <display name>; status check last succeeded <YYYY-MM-DD>.
- <Service B>: <state and date>.

## Measured workarounds

<!-- Problems you solved once and will meet again. Format: symptom → cause → fix → date verified. -->

- <Example (fictional): "Symptom: <tool> hangs on launch. Cause: an OS confirmation dialog waiting unseen. Fix: <the exact step that cleared it>. Verified <YYYY-MM-DD>.">
- <Example (fictional): "Symptom: <service> sign-in fails from the cloud browser. Cause: the service challenges datacenter network addresses. Fix: use <the route that worked>. Verified <YYYY-MM-DD>.">

## Standing cautions

- <e.g.: "Read <file> in full before editing it: it is customized, and lines appended blindly can land inside a conditional block and break <system>. (Scope: edits to <file>)">
- <e.g.: "After a VM replacement, re-verify every entry in this file before relying on it.">
