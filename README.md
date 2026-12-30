# Ansible Agents

This repository deploys the services of the agent machines from the published
infrastructure inventory. It holds playbooks, a thin inventory and our values.
The roles come from collections.

| Service | Play | Hosts |
| --- | --- | --- |
| The agent sandbox, the egress boundary of the agent containers | `playbooks/site.yml`, tag `agent_sandbox` | `agent_sandbox_host` |
| OpenShell, a gateway for agent containers; `openshell_enabled` switches it on | `playbooks/site.yml`, tag `openshell` | `agent_sandbox_host` |
| OpenHands, the agent server and its automations | `playbooks/site.yml`, tag `openhands` | `openhands_host` |
| The pooled agent guests; tag `agent_guest_pool_return` returns one guest to the pool | `playbooks/site.yml`, tag `agent_guest` | `ai_agent_pool_group` |
| Herdr, the terminal multiplexer of the coding agents, on a NixOS guest | `playbooks/site.yml`, tag `herdr_server` | `herdr_group` |
| The agent-exec runtime for CrewAI and LangChain | `playbooks/site.yml`, tags `agent_exec` and `ai-orchestration` | `agent_exec_group` |
| Package upgrade, one guest after another; it stops at the first that fails | `playbooks/upgrade.yml`, not part of `site.yml` | `ai_agent_pool_group` |

## Installation

Install the collections in the Nix development shell:

```sh
nix develop --command ansible-galaxy collection install -r requirements.yml -p .ansible/collections
```

## Usage

Run the site playbook for one service:

```sh
nix develop --command ansible-playbook playbooks/site.yml --limit openhands_host,localhost --check --diff
```

`inventory/load_tofu.yml` adds the hosts at the start of each run. The shared
role `dryvist.homelab.inventory_resolve` picks each container's connection.

## Adding a service

1. Name its group and tags in `inventory/load_tofu.yml`.
2. Add its play to `playbooks/site.yml` and its values to `inventory/group_vars/`.

## Runtime environment variable names

- `AGENT_SANDBOX_CI_RESOLVER_REPOS`
- `AGENT_SANDBOX_CI_RESOLVER_WORKBOOK_REPOSITORY`
- `AGENT_SANDBOX_DISPATCH_PRIVATE_REPO_ALLOWLIST`
- `AGENT_SANDBOX_DISPATCH_REPO_ALLOWLIST`
- `AGENT_SANDBOX_ZCODE_WEB_IMAGE_REPOSITORY`
- `AWS_REGION`
- `BAO_ADDR`
- `BAO_CACERT`
- `BAO_TOKEN`
- `OPENHANDS_CI_FIX_CONFIG`
- `OPENHANDS_VIKUNJA_TASK_REPO_ALLOWLIST`
- `PROXMOX_SSH_KEY_PATH`
- `PROXMOX_SUBDOMAIN`
- `SECRET_STORE_KV_MOUNT`
- `TOFU_INVENTORY_PATH`
- `TOFU_INVENTORY_S3_URI`
- `VIKUNJA_API_TOKEN`

## Validate

```sh
nix develop --command env PROXMOX_SUBDOMAIN=example.test TOFU_INVENTORY_PATH="$PWD/tests/fixtures/inventory.json" \
  ansible-playbook tests/verify_inventory.yml
uv run --no-project --with pytest --with ansible-core --with pyyaml python -m pytest tests -q
nix develop --command ansible-lint
nix develop --command pre-commit run --all-files
```
