# 直接复制到 Codex

[安装方法](../README.md) · [English](../README.en.md)

### 想先看一张

```text
用 $milk-tea-chibi 画一张全身小人。像路上听见有人叫我，刚好回过头。保留眼镜、发尾和笑起来的小酒窝。透明底，画到鞋底。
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
uv run skills/milk-tea-chibi/scripts/check_art.py --poses 3 examples/01-hello.png examples/02-break.png examples/03-listen.png
uv run skills/milk-tea-chibi/scripts/check_art.py --square --cutout --max-bytes 2000000 skills/milk-tea-chibi/assets/hero.png
uv run skills/milk-tea-chibi/scripts/check_art.py --landmarks 46 455 839 1222 skills/milk-tea-chibi/assets/standing.png
```

- `--poses 3` 要求三份方形透明 PNG，检查解码后的像素是否完全相同。两个相似动作如果画得不同，仍需目检。
- `--max-bytes` 是严格上限。脚本只读文件，不能压缩或修图。
- `--landmarks` 接收你看图读出的四个纵坐标，按发顶、下巴、衣摆、鞋底排序。它只计算三段相对高度。普通上衣长裤的直立图以 35%、33%、32% 为参考，单段相差超过 3 个百分点会提示复查。长裙、坐姿或特殊体态跳过此项。
- 输出 `OK` 只表示所选文件检查通过。手指、表情、相似度、卡面拼写和真正的动作差异需要自行确认。

## 从源码打包

```sh
python3 tools/package_skill.py dist/milk-tea-chibi.zip
```

打包脚本只收入技能目录中列明的七个文件。目标文件已存在时会停止，请改用新的输出路径。

在仓库根目录运行 `uv run tools/smoke_test.py` 可复查示例、异常输入、身材比例计算和打包一致性。
