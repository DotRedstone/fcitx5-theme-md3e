# fcitx5-theme-md3e

Fcitx5 ClassicUI 的 Material 3 Expressive 主题。候选框和菜单使用无边框色面，胶囊形色块标出选中的候选词。横竖排共用一套模板，翻页按钮成组显示。使用 Matugen 生成明暗配色，无需安装额外的输入法插件。

| 浅色 | 深色 |
| --- | --- |
| ![浅色中文候选框](docs/light.png) | ![深色中文候选框](docs/dark.png) |

截图使用合成中文候选和注释。候选文字上下各留 5 像素，面板内容上下各留 7 像素。实际高度随字体、候选方向和显示比例变化。

## 生成

在项目根目录运行以下命令。示例使用 Matugen 4.2.0 生成浅色主题。将 `light` 换成 `dark` 可生成深色主题。两次生成使用同一输出目录，同时保留两套时请先将第一套复制到另一个目录。

```sh
mkdir -p build/md3e
matugen color hex '#6750a4' --config "$PWD/matugen.toml" --type scheme-tonal-spot --mode light
```

使用自己的配色时，将 [matugen.toml](matugen.toml) 的七个条目接入已有流程，按实际目录调整路径。其他生成器可替换 [templates/](templates/) 中的 `{{colors.角色名.default.hex}}` 为 `#RRGGBB`，输出时去掉 `.tmpl` 后缀。

| Material 角色 | 用途 |
| --- | --- |
| `secondary_container` | 候选框和菜单底色 |
| `on_surface` | 正文、翻页、序号及注释 |
| `primary`、`on_primary` | 选中项底色和文字 |
| `outline_variant` | 菜单分隔线 |

## 安装与恢复

1. 确认 ClassicUI 支持 SVG，记下当前主题、深色模式和强调色设置，备份同名目录。
2. 将 `build/md3e/` 整个目录复制到 `${XDG_DATA_HOME:-$HOME/.local/share}/fcitx5/themes/`。目录内应有 `theme.conf` 和六个 SVG 文件。
3. 在经典用户界面选择 **MD3 Expressive**。如需保留注入的颜色，关闭系统强调色覆盖。更新文件后重新加载主题。候选方向和字体由宿主控制，长词较多时建议竖排。
4. 恢复原设置后再移除新目录，按需还原备份。

## 验证

安装 Python 3 和 Matugen 后，在项目根运行 `python3 -IB tests/check.py`。脚本在临时目录中分别生成明暗主题，检查七个文件、SVG 引用、无边框样式和九宫格边距。它不会修改现有输入法设置。

## 许可

[LGPL-2.1-or-later](LICENSE)
