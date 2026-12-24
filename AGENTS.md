# AI Agents Configuration

## Repository scope

This repository deploys the services of the agent machines: playbooks, a thin
inventory and our values. Roles live in collections, the inventory loader in
`dryvist.homelab.inventory_resolve`. Copy neither into this repository.

## Inventory and environment

- Resolve managed hosts from the published inventory; do not add static hosts.
- Keep a value here only when it differs from the role's default.
- Never commit secret values, hostnames, addresses, domains, or private topology.

## Ansible changes

- In `requirements.yml`, our own collections follow their floating major tag and all others have an exact version.
- Name roles by their full collection name.
- Preserve behavior unless a task explicitly authorizes a change.
- Do not add custom scripts or weaken lint, hooks, or tests.

## Validation

Run the checks in `README.md` from the Nix development shell and report each result separately.
