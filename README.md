# xiaobai-chatgpt-pet

codex线条小狗小白桌宠

小白伸个懒腰，叼起绿色包袱出门，工作时又趴回桌前写字。这个项目把已有的马尔济斯 GIF 适配成 ChatGPT Pets 的九种状态，共 57 帧。所有动作都从上游 GIF 直接取帧。[查看原始动作素材](https://github.com/ZYC99/line-dog-desktop-pet/tree/317bdd7f7588d36f55f4048b2ea9ae1de303dfa3/assets/gif)

## 构建与使用

在仓库目录中使用 Python 3.12 运行以下命令。首次构建会从固定的 GitHub 提交读取九个 GIF，并逐个校验 SHA-256。

```sh
python -m pip install -r requirements.txt
python build.py
```

打开 `dist/preview.gif` 可以预览全部动作。在启用了 Pets 插件的 ChatGPT 工作模式中，附上 `dist/spritesheet.png`，发送「请把这张图集导入为桌宠小白，并设为当前宠物」。

如果已经下载了该版本的上游仓库，也可以离线构建。

```sh
python build.py --assets-dir ../line-dog-desktop-pet/assets/gif
```

## 动作配置

待机时伸懒腰，向左、向右移动时叼着包袱走，打招呼时鞠躬。其余动作是跳跃、举牌拒绝、等你、伏案写字和查看电脑。每个动作共用裁剪框、缩放比例和落脚基线，保留了原图里的腾空与落地。

生成的 v1 透明图集为 1536 × 1872 像素，每格 192 × 208。脚本会将整张图的 RGBA 像素与已启用的小白版本核对。每个动作的素材路径、帧号、播放时长与缩放范围都写在 [actions.json](actions.json)。

## 来源与许可

本项目的适配代码和动作配置采用 [MIT 许可证](LICENSE)。马尔济斯「线条小狗」角色出自 Moonlab，GIF 来自 ZYC99 的桌宠项目。固定版本的上游仓库没有附美术素材的再分发许可，因此素材由构建脚本在本地读取，第三方画稿及生成的图集沿用原权利人的授权条件。[上游项目](https://github.com/ZYC99/line-dog-desktop-pet) · [Moonlab 官方角色贴图](https://store.line.me/stickershop/product/24856130/en)
