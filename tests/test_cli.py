from coreblock_trio.cli import main


def test_bootstrap_flag(capsys):
    assert main(["--bootstrap"]) == 0
    assert "bootstrap complete" in capsys.readouterr().out
