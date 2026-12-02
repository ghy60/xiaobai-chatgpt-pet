# xiaobai-chatgpt-pet

线条小狗桌宠 · 马尔济斯小白和小金毛

小白闲下来会翻个跟头，左右走路时身边飘着橙色小花，工作时趴回桌前写字。小金毛会踩着小碎步跑过来送你一颗心，忙起来就穿上蓝围裙拖地。两只桌宠各有九种状态、57 帧。所有动作都从上游 GIF 直接取帧。[查看原始动作素材](https://github.com/ZYC99/line-dog-desktop-pet/tree/317bdd7f7588d36f55f4048b2ea9ae1de303dfa3/assets/gif)

## 构建与使用

在仓库目录中使用 Python 3.12 安装依赖，再选择想构建的桌宠。每次在线构建都会从固定的 GitHub 提交读取这只桌宠的九个 GIF，并逐个校验 SHA-256。

```sh
python -m pip install -r requirements.txt
```

- **小金毛**　运行 `python build.py --pet golden`，打开 `dist/golden/preview.gif` 预览动作。导入用的透明图集是 `dist/golden/spritesheet.png`。
- **小白**　运行 `python build.py`，打开 `dist/preview.gif` 预览动作。导入用的透明图集是 `dist/spritesheet.png`。

在启用了 Pets 插件的 ChatGPT 工作模式中，附上对应的 `spritesheet.png`，发送「请把这张图集导入为小金毛桌宠」。导入小白时，把名字换成「小白」即可。

如果已经下载了该版本的上游仓库，也可以离线构建。

```sh
python build.py --assets-dir ../line-dog-desktop-pet/assets/gif
python build.py --pet golden --assets-dir ../line-dog-desktop-pet/assets/gif
```

## 动作配置

- **小金毛**戴着红色爱心摇晃，向左、向右小跑，抛出爱心打招呼，起跳时脚边冒出小花。遇到挫折会耷拉耳朵，等你时捧着爱心。工作时拖地，检查时掏出小钱包。[小金毛动作配置](actions-golden.json)
- **小白**待机时播放原版「玩耍」动画，翻个跟头再站稳。向左、向右拖动时，它会伴着橙色小花迈步。其余动作是鞠躬、跳跃、举牌拒绝、等你、伏案写字和查看电脑。[小白动作配置](actions.json)

每个动作的帧共用裁剪框、缩放比例和落脚基线，保留原图里的腾空与落地。生成的 v1 透明图集为 1536 × 1872 像素，每格 192 × 208。构建脚本会核对整张图集的 RGBA 像素摘要。动作配置中列出了每个动作的素材路径、帧号、播放时长和缩放范围。

## 来源与许可

本项目的适配代码和动作配置采用 MIT 许可证。马尔济斯和小金毛「线条小狗」角色出自 Moonlab，GIF 来自 ZYC99 的桌宠项目。固定版本的上游仓库没有附美术素材的再分发许可，因此素材由构建脚本在本地读取，第三方画稿及生成的图集沿用原权利人的授权条件。[MIT 许可证](LICENSE) · [上游项目](https://github.com/ZYC99/line-dog-desktop-pet) · [Moonlab 官方角色贴图](https://store.line.me/stickershop/product/24856130/en)
