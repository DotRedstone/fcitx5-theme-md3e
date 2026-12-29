"""在临时 HOME 验证明暗模板，不读写现有输入法配置。"""

import os
import shutil
import subprocess
import tempfile
from configparser import ConfigParser
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {
    "InputPanel/Background": "panel.svg",
    "InputPanel/Highlight": "selected.svg",
    "InputPanel/PrevPage": "previous.svg",
    "InputPanel/NextPage": "next.svg",
    "Menu/CheckBox": "check.svg",
    "Menu/SubMenu": "arrow.svg",
}


def check(work, mode):
    # 每次从空输出目录开始，避免上一轮的文件掩盖缺失模板。
    target = work / "build/md3e"
    target.mkdir(parents=True)
    shutil.copytree(ROOT / "templates", work / "templates")
    shutil.copyfile(ROOT / "matugen.toml", work / "matugen.toml")
    subprocess.run(
        [
            "matugen",
            "color",
            "hex",
            "#6750a4",
            "--mode",
            mode,
            "--type",
            "scheme-tonal-spot",
            "--config",
            work / "matugen.toml",
        ],
        cwd=work,
        env={"HOME": str(work), "PATH": os.environ["PATH"]},
        check=True,
    )
    assert {p.name for p in target.iterdir()} == {"theme.conf", *IMAGES.values()}
    for path in target.iterdir():
        assert "{{" not in path.read_text(encoding="utf-8"), path.name
    config = ConfigParser(interpolation=None)
    config.read(target / "theme.conf", encoding="utf-8")
    assert config["Menu/Background"].getint("BorderWidth") == 0
    # 字体和缩放由宿主决定，验证影响行高的上下留白。
    for part, padding in (("TextMargin", 5), ("ContentMargin", 7), ("Highlight/Margin", 5)):
        margin = config[f"InputPanel/{part}"]
        assert margin.getint("Top") == margin.getint("Bottom") == padding, part
    for section, name in IMAGES.items():
        assert config[section]["Image"] == name
        svg = ElementTree.parse(target / name).getroot()
        assert svg.tag == "{http://www.w3.org/2000/svg}svg" and len(svg)
        if name in ("panel.svg", "selected.svg"):
            # 面板和选中项只靠色面区分，翻页箭头和勾选图标仍可描边。
            assert all(node.get("stroke", "none") == "none" for node in svg.iter())
            assert len(svg) == 1 and svg[0].get("fill") not in (None, "none")
            role = "Menu/Background" if name == "panel.svg" else "Menu/Highlight"
            assert svg[0].get("fill") == config[role]["Color"]
        if section + "/Margin" in config:
            margins = config[section + "/Margin"]
            assert margins.getint("Left") + margins.getint("Right") < int(
                svg.attrib["width"]
            )
            assert margins.getint("Top") + margins.getint("Bottom") < int(
                svg.attrib["height"]
            )
    return config["InputPanel"]["NormalColor"]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        light = check(base / "light", "light")
        dark = check(base / "dark", "dark")
        assert light != dark, "明暗两套文字颜色相同"
        print("明暗渲染、文件引用与九宫格边距检查通过")
