# Thermal2 ｜ 浸没式光刻机热效应与套刻

本仓库研究 193 nm 浸没式光刻机的热误差如何进入两层图形的相对位置。以 ASML TWINSCAN 为主，使用 Nikon 论文和专利交叉核验。

**[阅读主报告](reports/overlay-v1.md)**　·　**[查看子系统规格与验收](reports/requirements-v1.md)**　·　**[核查论文和专利](reports/sources-v1.md)**

[![图 1 三维动画节选，点击打开完整视频](mechanics/preview.gif)](https://raw.githubusercontent.com/OpticsPan/Thermal2/main/mechanics/interfaces-v2.mp4)

**[完整动画 · 0.75× · 02:41](https://raw.githubusercontent.com/OpticsPan/Thermal2/main/mechanics/interfaces-v2.mp4)**　·　[31 页专利对照 PPT](https://raw.githubusercontent.com/OpticsPan/Thermal2/main/mechanics/patent-comparison-v2.pptx)　·　[分镜、专利原图索引和尺寸说明](mechanics/README.md)　·　[FreeCAD 模型](https://raw.githubusercontent.com/OpticsPan/Thermal2/main/mechanics/Immersion_interfaces_v2.FCStd)

*图 1 导读。按多项 ASML 专利实施例重建，未公开尺寸为示意。00:53 看掩模上方气流，01:09 看镜下水流，01:29 看气刀，01:51 看台内射流，02:08 看两路抽排。*

## 从问题进入

| 需要回答的问题 | 阅读位置 |
|---|---|
| 为什么对准时相同，两层仍会偏移 | [主报告](reports/overlay-v1.md)第 1、2 节，曝光时间加权与层间差分 |
| 掩模上表面风冷和下方气体光路如何区分 | 主报告第 3 节，[规格篇](reports/requirements-v1.md)第 2 节 |
| 吸附、长支点和分体 WT 如何改变位置 | 主报告第 4 节，区分片侧、夹盘下侧与台体接口 |
| 晶圆边缘是否总比中心要求更严 | 主报告第 5 节，等面积温差与倍率校正反例 |
| IH 水温、水流和蒸发如何定指标 | 主报告第 6 节，规格篇第 3、4 节 |
| 如何识别 SUSD 中的晶圆、掩模与机械项 | 主报告第 7 节和规格篇第 6 节，四组正反向试验 |

## 计算边界

以每轴 0.60 nm 的假设热相关预算说明分配方法，未声称掌握 NXT 内部限值。算例中若整片和外圈的倍率各消除 95%，同样分配 0.10 nm 时，整片均温与 10 mm 外圈温差的限值分别约 5.13 和 3.43 mK。若中心热斑与外圈等面积，结论会改变。使用前应换入实测增益、作用宽度和允许的校正自由度。

[复算程序](model/budget.py)使用 Python 3.9 或更新版本的标准库。以下命令从仓库根目录运行。

```sh
python model/budget.py --check-only
python model/budget.py
python model/budget.py --total 0.60 --bulk-gain 0.10 --gap-mm 1.5 --span-mm 1
```

## 版本与维护

[查看版本记录](CHANGELOG.md)。主文、规格和证据表按同版维护。重要数值变更同步更新计算、图注与验证记录。引用文献保留公开入口和原图位置，仓库收录原创文字、重绘图、计算程序、教学模型和动画。
