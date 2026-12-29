![奶茶小人 · 从红耳机女孩的虚构照片到彩铅贴纸](docs/banner.jpg)

# 奶茶小人 · Milk Tea Chibi

[English](README.en.md) · [下载技能 ZIP](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.0.0/milk-tea-chibi-v1.0.0.zip) · [下载六张示例](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.0.0/kuri-example-v1.0.0.zip) · [看两次新对话实测](docs/field-notes.md)

最喜欢的是她刚听见有人喊自己，脚还没放下，眼睛已经笑了。

**奶茶小人**是一款 Codex 绘图技能。给它照片、合照或一段人物描述，可以画一张彩铅贴纸，也可以画一套六张，留着下次接着画。

<p align="center">
  <img src="examples/01-hello.png" width="31%" alt="Kuri 在脸旁轻轻招手">
  <img src="examples/02-break.png" width="31%" alt="Kuri 低头捧热饮">
  <img src="examples/03-listen.png" width="31%" alt="Kuri 闭眼听歌">
</p>

## 在 Codex 里开始

需要能生成图片、使用参考图的 Codex 环境。用内置绘图工具时无需为本技能单独配置 API 密钥。次数、费用和功能取决于你的账户。

**1. 安装**　把这一行发给 Codex。

```text
请用 $skill-installer 安装 https://github.com/Candle-Git/milk-tea-chibi/tree/v1.0.0/skills/milk-tea-chibi
```

**2. 画一套**　在新对话附上照片。还没选好照片，可以用[虚构人物 Kuri 的示例图](examples/input.jpg)试试。

```text
用 $milk-tea-chibi 根据这张照片画一套奶茶小人。动作自然一点，保留我平时笑起来的样子。
```

<details>
<summary>手动安装或已有同名技能</summary>

从 [Releases](https://github.com/Candle-Git/milk-tea-chibi/releases/tag/v1.0.0) 下载 `milk-tea-chibi-v1.0.0.zip`。解压后，把里面的 `milk-tea-chibi` 文件夹放在 `$CODEX_HOME/skills/` 下。默认位置是 `~/.codex/skills/`。

确认路径为 `~/.codex/skills/milk-tea-chibi/SKILL.md`，避免多套一层目录。已有同名版本时，先把自己的文件夹移到技能目录之外保存。新对话里仍找不到技能时，重启 Codex 再试。

</details>

## 一套能拿到什么

| 文件 | 用法 |
| --- | --- |
| [主图](skills/milk-tea-chibi/assets/hero.png) | 留住回头、微笑、轻轻抬起脚跟的神态 |
| [独立正面图](skills/milk-tea-chibi/assets/standing.png) | 正面站好，看清脸型、衣长、肩宽和鞋子 |
| [三视图角色卡](skills/milk-tea-chibi/assets/sheet.jpg) | 正、侧、背面，三种表情，穿搭细节与配色 |
| [招手](examples/01-hello.png) · [捧杯](examples/02-break.png) · [听歌](examples/03-listen.png) | 三张独立动作图。第三个动作会跟着人物的习惯变 |
| [续画小条](examples/character.md) | 记录容易画丢的细节，方便换对话 |

主图、正面图和三个动作默认各是一张方形透明 PNG。角色卡用不透明纸色。三张动作以日常小动作起步，比如推眼镜、翻书、捧杯。想先看一张，直接说「只画主图」就行。

<p align="center">
  <img src="skills/milk-tea-chibi/assets/sheet.jpg" width="530" alt="Kuri 的角色卡，含三视图、表情、经典红耳机、毛衣纹理和帆布鞋">
</p>

## 最喜欢第一张，下一张怎么画

把最喜欢的**主图**和**正面图**存好。每次换动作都带上这两张。如果还记得她笑起来有酒窝，可以一起附上 `character.md`。

```text
用 $milk-tea-chibi 续画同一个人。按主图保留神态，按正面图保留身材和穿搭。只画一张她低头捧着热奶茶的透明贴纸。
```

![对照图。原始示例、早期版本用同一照片重画、带主图和正面续画的捧杯动作](docs/comparison.jpg)

这次续画留住了酒窝，杯口多了两缕热气。每次出图仍会有变化。[两次独立实测](docs/field-notes.md)里保留了腿画长的例子，也写了怎么改。

## 还能画什么

**双人合照**　「按左右顺序一起画，保留他的卷发眼镜和她的高丸子头。两个人靠在一起笑，画到鞋底。」

<p align="center">
  <img src="examples/friends-input.jpg" width="33%" alt="AI 虚构的两人在湖边合影">
  <img src="examples/friends.png" width="43%" alt="同一对朋友的双人透明贴纸">
</p>

**画里的人**　梵高的草帽和胡子来自 1887 年的自画像。给他添了画笔和一本速写本。

<p align="center">
  <img src="examples/vincent.png" width="350" alt="戴草帽的梵高拿着画笔与速写本，AI 彩铅演绎">
</p>

[更多可复制的说法与检查方法](docs/recipes.md) · [示例来源与使用说明](USAGE.md)

Kuri 和湖边的朋友都是 AI 虚构人物。请使用你有权使用的素材，不要把自己的照片上传到公开仓库或 Issue。图像由你所用的绘图服务处理。可选检查脚本只在本地读取文件。
