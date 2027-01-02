"""Our values and plays keep the choices the roles leave to this repository."""

from pathlib import Path
import re

from ansible import constants as C
import yaml

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "inventory"
# The token must outlive runs torn down past their budget and the agent's renewal cadence.
TOKEN_LIFETIME_MARGIN_SECONDS = 900


def _load(path):
    return yaml.safe_load((INVENTORY / path).read_text(encoding="utf-8"))


def _installed(path):
    for entry in C.COLLECTIONS_PATHS:
        candidate = Path(entry).expanduser() / "ansible_collections" / path
        if candidate.is_file():
            return yaml.safe_load(candidate.read_text(encoding="utf-8"))
    raise RuntimeError(f"{path} is not installed; install requirements.yml first")


def test_openhands_leaves_the_sandbox_services_at_their_defaults():
    group = _load("group_vars/openhands_host.yml")
    assert group["agent_sandbox_zcode_web_enabled"] is False
    for name in (
        "agent_sandbox_dispatch_access_enabled",
        "agent_sandbox_dispatch_user",
        "agent_sandbox_ci_resolver_enabled",
        "agent_sandbox_default_bridge_proxy_enabled",
    ):
        assert name not in group


def test_openhands_takes_its_login_from_the_settings_and_its_release_from_the_cache():
    path = "group_vars/openhands_host.yml"
    group = _load(path)
    assert "OPENBAO_APPROLE_OPENHANDS_ROLE_ID" in group["openhands_approle_role_id"]
    assert "OPENBAO_APPROLE_OPENHANDS_SECRET_ID" in group["openhands_approle_secret_id"]
    assert group["openhands_store_deb_url"].startswith("{{ openhands_raw_cache_url")
    assert "openhands_router_key" not in (INVENTORY / path).read_text(encoding="utf-8")


def test_the_sandbox_hosts_publish_the_proxy_and_the_guest_takes_the_allowlist_command():
    assert _load("group_vars/agent_sandbox_host.yml")["agent_sandbox_default_bridge_proxy_enabled"] is True
    guest = _load("host_vars/ai-sandbox-01.yml")
    assert guest["agent_sandbox_zcode_web_enabled"] is False
    assert guest["agent_sandbox_allow_access_enabled"] is True
    authorized = guest["agent_sandbox_allow_authorized_keys"]
    assert authorized and len(authorized) == len(set(authorized))
    assert all(line.startswith("ssh-ed25519 ") for line in authorized)


def test_site_baseline_imports_exact_guest_groups():
    plays = yaml.safe_load((ROOT / "playbooks" / "site.yml").read_text(encoding="utf-8"))
    baseline = next(
        play for play in plays
        if play.get("ansible.builtin.import_playbook") == "jacobpevans.platform.baseline"
    )
    assert sorted(baseline["vars"]["baseline_hosts"].split(":")) == [
        "!herdr_group",
        "agent_exec_group",
        "agent_sandbox_host",
        "ai_agent_pool_group",
        "ai_runner_group",
        "openhands_host",
    ]
    secrets = next(
        play for play in plays if play["name"] == "Read the private values of our services"
    )
    assert secrets["tasks"][0]["when"] == (
        "ansible_run_tags | difference(['baseline']) | length > 0"
    )


def test_a_failed_service_is_recorded_and_the_last_play_reports_it():
    plays = yaml.safe_load((ROOT / "playbooks" / "site.yml").read_text(encoding="utf-8"))
    isolated = {
        block["rescue"][0]["vars"]["_isolated_play_name"]
        for play in plays
        for block in play.get("tasks", [])
        if "rescue" in block
    }
    assert isolated == {
        "agent_sandbox",
        "openhands",
        "openshell",
        "agent_guest",
        "agent_exec",
        "herdr_server",
    }
    agent_exec = next(play for play in plays if play.get("hosts") == "agent_exec_group")
    assert agent_exec["tags"] == ["agent_exec", "ai-orchestration"]
    role = agent_exec["tasks"][0]["block"][1]["ansible.builtin.include_role"]["name"]
    assert role == "jacobpevans.ai_apps.agent_exec"
    loader = yaml.safe_load((INVENTORY / "load_tofu.yml").read_text(encoding="utf-8"))
    container_groups = loader[0]["tasks"][1]["vars"]["inventory_resolve_container_groups"]
    fixture = yaml.safe_load((ROOT / "tests" / "fixtures" / "inventory.json").read_text(encoding="utf-8"))
    assert container_groups["agent_exec_group"] == fixture["containers"]["agent-exec-a"]["tags"]
    assert plays[-1]["name"] == "Fail the run if any isolated play recorded a failure"
    assert plays[-1]["tags"] == ["always"]


def test_the_login_of_a_sandbox_job_outlives_the_job():
    backstop = _installed("jacobpevans/ci/roles/agent_sandbox/defaults/main/00-runtime.yml")[
        "agent_sandbox_job_backstop_seconds"
    ]
    logins = _installed(
        "dryvist/secrets_management/roles/openbao/defaults/main/07h-sandbox-agent-approles.yml"
    )["openbao_sandbox_agent_approles"]
    assert logins
    units = {"s": 1, "m": 60, "h": 3600}
    for login in logins:
        amount, unit = re.fullmatch(r"(\d+)([smh])", login["token_max_ttl"]).groups()
        assert int(amount) * units[unit] >= backstop + TOKEN_LIFETIME_MARGIN_SECONDS, login["name"]
        # A job logs in once, so its SecretID works once and is never managed here.
        assert login["secret_id_num_uses"] == 1
        assert login["manage_secret_id"] is False
