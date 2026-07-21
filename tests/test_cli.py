from coreblock_trio.cli import main


def test_bootstrap_flag(capsys):
    assert main(["--bootstrap"]) == 0
    assert "bootstrap complete" in capsys.readouterr().out


def test_config_path_must_exist(tmp_path):
    missing_config = tmp_path / "missing.json"
    try:
        main(["--config", str(missing_config)])
    except SystemExit as exc:
        assert "Configuration file not found" in str(exc)
    else:
        raise AssertionError("missing config should exit")
