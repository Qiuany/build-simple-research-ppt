# Simple Research PPT

供 Codex 和兼容 `SKILL.md` 的 agent 使用的科研汇报 PPT skill。根据逐页大纲生成本地、可编辑的 `.pptx`，默认采用 16:9 白底、Arial 字体和简洁英文内容，支持图片、表格、LaTeX 源码公式及内嵌 MP4。用户指定的语言和样式优先。

不依赖作者的本机文件、历史 PPT 或付费服务。公式默认是可编辑的 LaTeX **文本**，不是已渲染的数学公式；PDF 预览也会显示源码。

## 安装到 Codex

将完整仓库放到 Codex 的 skills 目录，目录名保持为 `build-simple-research-ppt`。默认安装命令如下；目标目录已存在时请先检查，不要覆盖已有 skill：

```bash
env -u http_proxy -u https_proxy -u HTTP_PROXY -u HTTPS_PROXY -u all_proxy -u ALL_PROXY \
  git clone https://github.com/Qiuany/build-simple-research-ppt.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/build-simple-research-ppt"
```

重新打开 Codex 会话后，可通过 `$build-simple-research-ppt` 调用。若使用自定义 `CODEX_HOME`，以上命令会安装到对应目录。其他 agent 可以直接读取仓库根目录的 `SKILL.md`，并保持 `scripts/` 的相对位置。

## 运行依赖

- Python 3.10+，以及 `requirements.txt` 中的 `python-pptx`、Pillow。
- 内嵌视频时：系统 PATH 中需要 `ffmpeg`，输入采用 MP4；实际播放兼容性取决于 PowerPoint 和视频编码。
- 可选预览：LibreOffice，以及 Poppler 的 `pdftoppm`。
- 默认字体为 Arial；缺失字体时，预览工具可能替换字体并改变排版。

在你选择的 Python 环境中安装 Python 依赖，在仓库根目录执行：

```bash
env -u http_proxy -u https_proxy -u HTTP_PROXY -u HTTPS_PROXY -u all_proxy -u ALL_PROXY \
  python -m pip install -r requirements.txt
```

无需安装为 Python 包，agent 可直接导入 `scripts/simple_ppt.py`。skill 不会自动安装依赖或修改环境。

## 使用示例

向 agent 提供逐页大纲、素材、输出位置和必要的实验数据，例如：

```text
使用 $build-simple-research-ppt 制作 3 页周报。
第 1 页：方法和公式；第 2 页：我提供的实验结果表；第 3 页：嵌入我提供的 MP4。
按给定顺序制作，不额外添加封面。素材和输出使用我随后指定的绝对路径。
```

也可以先在仓库根目录运行独立示例，不需要外部素材：

```bash
python scripts/example_deck.py --output output/example.pptx
```

示例生成两页，展示文本、LaTeX 源码、图片、表格和备注。添加 `--video` 并传入实际 MP4 路径可生成第三页，视频会内嵌在文件中。脚本会自动清理临时图片和海报帧。

## 文件说明与验证边界

- `SKILL.md`：agent 的制作规范、证据要求和交付检查。
- `agents/openai.yaml`：Codex 的展示名称和默认调用提示。
- `scripts/simple_ppt.py`：布局、图片等比缩放、表格和视频嵌入辅助 API。
- `scripts/example_deck.py`：可运行的起点，可复制为具体项目的构建脚本。
- `requirements.txt`：Python 运行依赖。

`SimpleDeck.save()` 检查形状是否超出画布、可选的视频形状数量和 PPTX ZIP 完整性。它不能自动判断文字溢出、元素重叠或实际视频播放效果；agent 仍需按 `SKILL.md` 进行视觉检查。静态预览不能替代 PowerPoint 中的交互播放测试。
