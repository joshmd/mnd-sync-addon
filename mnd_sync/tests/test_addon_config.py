from pathlib import Path

import yaml


def test_config_yaml_is_ingress_only():
    cfg = yaml.safe_load((Path(__file__).parent.parent / "config.yaml").read_text())
    assert cfg["name"] == "MyNetDiary Sync"
    assert cfg["ingress"] is True
    assert "ports" not in cfg
    assert cfg["homeassistant_api"] is True
    assert cfg["slug"] == "mnd_sync"
    assert cfg["arch"] == ["aarch64", "amd64"]


def test_app_starts_with_the_container_environment():
    """s6 clears the environment: without with-contenv, SUPERVISOR_TOKEN and TZ never reach the app."""
    dockerfile = (Path(__file__).parent.parent / "Dockerfile").read_text()
    assert 'CMD ["/usr/bin/with-contenv", "python3", "-m", "app"]' in dockerfile
