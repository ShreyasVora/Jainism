"""The server serves the committed build/, so it must match what src/ builds."""
import build


def read_all(folder):
    return {p.name: p.read_text(encoding="utf-8") for p in folder.iterdir()}


def test_committed_build_matches_src(tmp_path, monkeypatch):
    committed = read_all(build.BUILD_DIR)
    monkeypatch.setattr(build, "BUILD_DIR", tmp_path)
    build.build()
    assert read_all(tmp_path) == committed, "build/ is out of date: run ./build.sh and commit it"
