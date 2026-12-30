# 直接复制到 Codex

[安装方法](../README.md) · [English](../README.en.md)

### 照片已附上，想要完整六张

```text
$milk-tea-chibi
```

只点技能名时，整套包括正面、主图、角色卡和三张日常动作。若在生成中途停了，直接说「继续」，沿用已完成的图补齐其余文件。默认附上一份简短的续画说明。

### 想先看一张

```text
用 $milk-tea-chibi 画一张全身小人。像路上听见有人叫我，刚好回过头。保留眼镜、发尾和笑起来的小酒窝。透明底，画到鞋底。
```

### 想保留原照里的气质

```text
用 $milk-tea-chibi 画这张照片。保留平视和闭嘴浅笑，主图一只手搭在裤袋边。动作贴纸请画整理袖口、端咖啡和低头看手表。
```

```text
用 $milk-tea-chibi 画短发摄影师，眉尾有痣，橄榄绿工装、黑靴、挂着一台相机。只给我主图和角色卡。
```

### 已经喜欢第一张了

把喜欢的那张附上。

```text
用 $milk-tea-chibi 把这张作为主图留好。补一张独立正面站姿和一张三视图角色卡，再画三张单独的动作贴纸。动作是轻轻招手、捧杯、翻一页书。不要跳起来。
```

### 下次只画一个动作

附上同一个人的主图、正面和可选的续画小条。

```text
用 $milk-tea-chibi 续画同一个人。按主图保留神态，按正面图保留身材和穿搭。只画一张她低头捧着热奶茶的透明贴纸。
```

### 合照和头像

```text
用 $milk-tea-chibi 把这张合照画成一枚双人贴纸。左边的人戴圆框眼镜，右边的人扎丸子头。保持左右位置和身高差，肩膀靠近，双脚都在画面里。
```

```text
用 $milk-tea-chibi 把这张定稿画成 1:1 的聊天头像。保留发顶、眼镜和耳饰，让圆形裁切后还能看清脸。米色底，小于 2 MB。
```

### 不喜欢某个细节

```text
这张里，扶杯的手和袖子接不上。只重画捧杯这张，从原来的主图和正面出发，保留杯子的颜色、眼神和发型。
```

## 可选的本地检查

正常绘制无需自己运行命令。想检查导出的文件，可在仓库根目录使用 [uv](https://docs.astral.sh/uv/)。已有 Python 3.9+ 和 Pillow 10.3+ 时也可把 `uv run` 换成 `python3`。首次通过 uv 获取依赖需要网络。

```sh
uv run skills/milk-tea-chibi/scripts/check_art.py --full-set output
uv run skills/milk-tea-chibi/scripts/check_art.py --poses 3 examples/01-hello.png examples/02-break.png examples/03-listen.png
uv run skills/milk-tea-chibi/scripts/check_art.py --square --cutout --max-bytes 2000000 skills/milk-tea-chibi/assets/hero.png
uv run skills/milk-tea-chibi/scripts/check_art.py --landmarks 50 442 773 1217 skills/milk-tea-chibi/assets/standing.png
```

- `--full-set output` 把 `output` 换成你的成品目录。默认查找 `hero.png`、`standing.png`、`01-*.png`、`02-*.png`、`03-*.png` 各一张，再检查不透明竖版角色卡 `sheet.png` 或 `sheet.jpg`。同一编号的备选请另存。使用自定义命名或画幅时，改用下面的单项检查。
- `--poses 3` 要求三份方形透明 PNG，检查解码后的像素是否完全相同。两个相似动作如果画得不同，仍需目检。
- `--max-bytes` 是严格上限。脚本只读文件，不能压缩或修图。
- `--landmarks` 接收你看图读出的四个纵坐标，按发顶、下巴、衣摆、鞋底排序。它只计算三段相对高度。普通上衣长裤的直立图以 33%、28%、39% 为参考，单段相差超过 2 个百分点会提示复查。长裙、坐姿或特殊体态跳过此项。
- 输出 `OK` 只表示所选文件检查通过。手指、表情、相似度、卡面拼写和真正的动作差异需要自行确认。

### 把一整套的身形放在一起检查

将 [v1.1 示例包](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/kuri-example-v1.1.0.zip) 里的 `Kuri` 文件夹解压到仓库根目录，在根目录运行下面的命令。只检查自己的作品时，请另存一份[坐标示例](kuri-points.json)，换成自己的文件名和实测值。

```sh
uv run skills/milk-tea-chibi/scripts/check_art.py --full-set Kuri --compare docs/kuri-points.json
```

每个键是实际文件名。值是从画布顶部往下读的整数像素坐标，不计入模切白边。站姿填发顶、下巴、衣摆、鞋底四点。角色卡只量三视图里的正面小人。盘腿坐下或大幅弯腰时可只填发顶和下巴两点，此时只比较头部相对画幅的大小。

先用 `--landmarks` 比较独立正面与默认身形。再用 `--compare` 以该角色实际正面为准，比较整套图。脚本会提示两类差异。

- **取景变化**　五张方图中，头高占画幅的比例相对正面变化超过 6%。例如从 30% 变成 33%，相对增加了 10%。角色卡整页不参与此项。
- **身形变化**　四点测量中，头、上身和下身所占人高与正面分别相差超过 2、3、3 个百分点。角色卡的正面小人也参与此项。

`CHECK` 表示需要回看成图。还要考虑衣长、转身、遮挡和取点误差。只运行 `--full-set` 时仅核对文件和图像格式，不会定位五官或推测坐标。

## 从源码打包

```sh
python3 tools/package_skill.py dist/milk-tea-chibi.zip
```

打包脚本只收入技能目录中列明的七个文件。目标文件已存在时会停止，请改用新的输出路径。

在仓库根目录运行 `uv run tools/smoke_test.py` 可复查示例、异常输入、身材比例计算和打包一致性。
