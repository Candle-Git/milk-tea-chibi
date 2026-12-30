![奶茶小人 · 从虚构照片到彩铅贴纸](docs/banner.jpg)

# 奶茶小人 · Milk Tea Chibi

[English](README.en.md) · [下载技能 v1.1.0](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/milk-tea-chibi-v1.1.0.zip) · [下载 Kuri 六张示例](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/kuri-example-v1.1.0.zip) · [看实测](docs/field-notes.md)

**附一张照片，点一下 `$milk-tea-chibi`，默认画一套六张。** 一张正面，一张个性主图，一张三视图角色卡，加三张独立透明动作贴纸。也可以从文字设定或合照开始。

<p align="center">
  <img src="examples/rider.png" width="31%" alt="刚摘下头盔的骑行者，看见朋友笑着招手">
  <img src="skills/milk-tea-chibi/assets/hero.png" width="31%" alt="戴红耳机的 Kuri 正回头听人说话">
  <img src="examples/photographer.png" width="31%" alt="短发摄影师托着相机观察画面外的动静">
</p>

骑车回来碰见朋友，可以一手提着头盔，一手打招呼。摄影师看向画面外，食指还在快门上。安静的正面照也可以保留平视和浅笑。

**v1.1 默认约三头身。** 普通上衣长裤的站姿，从发顶到下巴、下巴到衣摆、衣摆到鞋底，约占人高的 **33%、28%、39%**。每个动作都从同一张正面图出发。坐下时双腿收起，画面自然多留一些空白。

## 在 Codex 里开始

需要支持图片生成和参考图的 Codex 环境。整套会生成多张图片，可能需要重画，耗时和用量会比单张多。内置绘图无需为本技能单独配置 API 密钥。

**1. 安装**　把这句发给 Codex。

```text
请用 $skill-installer 安装 https://github.com/Candle-Git/milk-tea-chibi/tree/v1.1.0/skills/milk-tea-chibi
```

**2. 开画**　重启 Codex 后开个新对话，附一张有权使用的照片，选择下面的技能。可以先用[虚构人物 Kuri 的照片](examples/input.jpg)。

```text
$milk-tea-chibi
```

想少画几张就直接点名。比如「只给我一张主图」「只要角色卡」「把这张合照画成一张双人贴纸」。默认合照按一组出六张，想分开时请说「每人一套」。

<details>
<summary>手动安装或从旧版升级</summary>

从 [Releases](https://github.com/Candle-Git/milk-tea-chibi/releases/tag/v1.1.0) 下载 `milk-tea-chibi-v1.1.0.zip`，解压后把里面的 `milk-tea-chibi` 文件夹放进 `$CODEX_HOME/skills/`。默认入口是 `~/.codex/skills/milk-tea-chibi/SKILL.md`，避免多套一层目录。

升级前把旧文件夹备份到技能目录之外。有自定义画风时，可以单独恢复原来的笔触和排版示例。保留新版 `assets/standing.png` 才能沿用三头身标尺。不要把私人照片加入公开仓库。重启 Codex 加载新版。

</details>

## 一套里有什么

![新对话里用虚构照片画出的 Kuri，五张透明贴纸和一张竖版角色卡](docs/v11-set.jpg)

[下载这一套原图和续画小条](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/kuri-example-v1.1.0.zip) · [查看实测比例](docs/field-notes.md)

| 成图 | 画面和用途 |
| --- | --- |
| 正面 | 对齐发型、脸型、肩宽、衣摆和鞋底，作为换动作时的参考 |
| 主图 | 从原照或你的描述里找一个有辨识度的神态和动作 |
| 角色卡 | 正面、侧面、背面，三种表情、三个细节和五枚色样 |
| 三张动作 | 每个动作单独一张，可以自己点名，也可以让 Codex 选三个日常瞬间 |

正面、主图和三张动作都是方形透明 PNG。角色卡是有纸色的竖图。另附 `character.md`，记下这个人的特征、比例和画过的动作。

<details>
<summary>再看几个角色</summary>

<p align="center">
  <a href="examples/barista.png"><img src="examples/barista.png" width="42%" alt="卷发咖啡师正面站姿"></a>
  <a href="examples/photographer-sheet.png"><img src="examples/photographer-sheet.png" width="42%" alt="摄影师角色卡，含相机、工装口袋和靴子"></a>
</p>

试着描述服装和表情，再加一句「只要正面」或「只要主图和角色卡」。更多提示词见[用法](docs/recipes.md)。

</details>

## 换个对话，接着画

附上自己最满意的主图和正面图。有续画小条也可以带上。老角色沿用你确认过的身形。

```text
用 $milk-tea-chibi 续画同一个人。按主图保留神态，按正面图保留身材和穿搭。只画一张她低头捧着热奶茶的透明贴纸。
```

![原始示例、早期版本重画、带主图和正面续画的捧杯动作](docs/comparison.jpg)

这次续画留住了酒窝，杯口多了两缕热气。发丝、表情和手势仍可能变化。更多结果见[独立试画记录](docs/field-notes.md)。

## 合照和名画

<p align="center">
  <img src="examples/friends-input.jpg" width="26%" alt="AI 虚构的两人在湖边合影">
  <img src="examples/friends.png" width="37%" alt="同一对朋友的双人透明贴纸">
  <img src="examples/vincent.png" width="28%" alt="戴草帽的梵高拿着画笔与速写本">
</p>

[更多用法与文件检查](docs/recipes.md) · [示例来源与使用说明](USAGE.md)

示例照片和原创人物为 AI 虚构。梵高造型参考大都会艺术博物馆公开的 1887 年自画像。请使用你有权提供的素材。图像由当前绘图服务处理，可选的文件检查脚本只在本地运行。
