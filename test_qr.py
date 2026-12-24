"""Exercise the CLI without writing to a real Windows user folder."""
import runpy
from pathlib import Path

from PIL import Image


def test_output_in_working_directory(tmp_path, monkeypatch):
    script = Path(__file__).resolve().with_name("qr.py")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("builtins.input", lambda *args: "https://example.org/")
    expected = tmp_path / "qrcode.png"
    save = Image.Image.save

    def checked_save(image, fp, *args, **kwargs):
        assert Path(fp).resolve() == expected, "Save qrcode.png in the current working directory"
        return save(image, fp, *args, **kwargs)

    monkeypatch.setattr(Image.Image, "save", checked_save)
    runpy.run_path(str(script), run_name="__main__")
    with Image.open(expected) as png:
        assert png.format == "PNG"
        assert png.width == png.height > 0
        png.verify()
