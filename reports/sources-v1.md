# 论文、实机资料与专利证据表

[主报告](overlay-v1.md)　｜　[规格与验收](requirements-v1.md)　｜　[仓库索引](../README.md)

资料截至 2026 年 12 月 31 日。本文以物理路径为线索选取能回答具体设计问题的资料。题名链接指向 DOI、原厂页面或会议原件。专利按公开文本列出，用图号、段落或可搜索的部件号定位。同族、继续申请和授权文本可能共享内容，表内数量不能用于统计独立发明、采用率或专利权范围。欧洲、国际公开号的段落以页面印出的方括号为准。

## 1　有测试对象、工况或测量方法的资料

| 作者与年份 | 论文或原始资料 | 可复核的位置与边界 |
|---|---|---|
| J. Mulkens 等，ASML，2008 | [Latest developments on immersion exposure systems](https://doi.org/10.1117/12.774958) | SPIE 69241P，PDF 第 2 页 §2.1 末段和第 3 页图 1。早期 XT:1900i 的 ±2.5 mK、50 mK 和 600 mm/s 分属水、片、台。§2.2 讨论物镜 |
| K. D’havé 等，imec，2009 | [Immersion specific error contribution to overlay control](https://doi.org/10.1117/12.814923) | SPIE 72720D，§1.1 与图 1。已记录图形的逐点动态性与对批间重复性的要求，图 1 是机理示例 |
| S. M. Ha 等，Samsung，2013 | [Thermal behavior of wafers and its effects on overlay performance in immersion lithography](https://doi.org/10.1016/j.mee.2012.12.032) | Microelectronic Engineering 110, 66–69。§2 配置，图 2、3 热史，印刷页 68 图 4–6 数值，图 7 相关性。多项硬件及控制同时变更 |
| R. de Graaf 等，ASML，2016 | [NXT:1980Di immersion scanner for 7nm and 5nm production nodes](https://doi.org/10.1117/12.2220589) | SPIE 978011，图 11。版温、热畸变和掩模下方气体扰动三个量分开比较。与下行的特定剂量试验分开读 |
| L. Subramany 等，GLOBALFOUNDRIES 与 ASML，2016 | [Analysis of wafer heating in 14nm DUV layers](https://doi.org/10.1117/12.2218724) | SPIE 97780U，图 1–6、表 1、第 6 页图 8、9。16 片受控实验。横轴为有效剂量差，图 9 高端有速度变化，图 8 去掉部分场 |
| Y. H. Kim 等，Samsung 与 ASML，2017 | [Reticle heating feed-forward control (RHC2) on NXT:1980Di immersion scanner for enhanced on-product overlay](https://doi.org/10.1117/12.2259792) | SPIE 1014717。第 2 页图 1、2，3 页图 3 与扩散估算，4 页图 4、5，5 页图 6 与正文。主报告图 2 的直接数据来源 |
| M. Tas 等，Sioux、Demcon、ASML 与 VDL，2017 | [ITRS roadmap is pushing wafer handling to milli-Kelvin performance](https://www.euspen.eu/knowledge-base/ICE17329.pdf) | euspen 第 17 届，表 1 需求，图 1 传送流程，§2.1、图 5 预调温。输出平均片温重复性与工位末端稳定性有别 |
| M. Tas 等，Sioux 与 VDL，2017 | [How to qualify wafer thermal conditioning at milli-Kelvin resolution?](https://www.euspen.eu/knowledge-base/ICE17328.pdf) | §1 使用范围，§2.2–2.3 传感器与采样，第 2 页 §4 单点 3σ 噪声。仪器局限于晶圆传送模块 |
| R. van Haren 等，ASML 与 ZEISS，2018 | [Intra-field mask-to-mask overlay, separating the mask writing from the dynamic pellicle contribution](https://doi.org/10.1117/12.2500086) | 图 1、9 与结论。保护膜动态与掩模写版分离。单边带膜的极端实验不能代表各层均带膜的共模抵消 |
| W. de Boeij，ASML，2018 | [Immersion and dry scanner innovations to support next generation device nodes](https://download.s21i.faimallusr.com/16025079/0/0/ABUIABA9GAAgtfHZ3gUo25vhmAc.pdf?f=1-A3_ASML_2018_10_18_China_Xiamen_IWAPS_Conference_ASML_Wim_de_Boeij_final_for_publication.pdf&v=1540782249#page=13) | 第三方托管原厂演示，封面署名、IWAPS 厦门、2018 年 10 月。Slide 13 片热前馈，页底 2.2→0.7 nm，RT 在此页指透过率 |
| B. Smeets 等，ASML，2023 | [Supporting future DRAM overlay and EPE roadmaps with the NXT:2100i](https://doi.org/10.1117/12.2657952) | SPIE 124940R，第 3 页图 3 版库，第 4 页图 4 的纵轴为 Overlay 99.7%，图 10 为物镜热效应。全场与小场分开 |
| W. de Boeij 等，ASML，2024 | [Driving exposure accuracy and cost-of-ownership on DUV immersion and dry-NXT scanner products](https://doi.org/10.1117/12.3009961) | §2.3 与图 6，冷态首片、饱和态和中断时的片间与片内分量。文中另有干式平台测试，不能挪作水浸试验 |
| R. Ganapathy Subramanian 等，2026 | [Partial state-feedback reduced-order switching predictive models for next-generation optical lithography systems](https://doi.org/10.1016/j.conengprac.2025.106627) | [在线全文 §4.2 图 8、9](https://www.sciencedirect.com/science/article/pii/S0967066125003892)，两批各 16 片。重夹边界与初始两片，未据此指定机型 |
| Y. Fujishima 等，Nikon，2013 | [Comprehensive thermal aberration and distortion control of lithographic lenses for accurate overlay](https://doi.org/10.1117/12.2010908) | SPIE 86831I，PDF 第 2、3、5、6 页，图 2-3、3-1/2、5-1/2、6-1。仿真温度场、畸变波动和线性校正后整机 3σ 各有口径 |
| H. Egashira 等，Nikon，2014 | [Immersion scanners enabling 10nm half-pitch production and beyond](https://doi.org/10.1117/12.2046238) | S630D 台与网格稳定性改进表，温控、机械结构和水管理共同变化 |
| K. T. Turner 等，2009 | [Predicting distortions and overlay errors due to wafer deformation during chucking on lithography scanners](https://doi.org/10.1117/1.3247857) | 晶圆吸附形变模型及校正后残差。片形频率和采样影响校正能力，不能直接提供本机摩擦参数 |
| A. Abdo 等，2003 | [Effects of chrome pattern characteristics on image placement due to thermomechanical distortion of optical reticles during exposure](https://doi.org/10.1116/1.1622941) | 193 nm 掩模、石英基底及支承边界的仿真。图 4–5 的载荷与夹具条件需和 NXT 实测分开 |
| H. Chen 等，2011 | [Lens distortion for liquid renovation in immersion lithography](https://doi.org/10.1016/j.mee.2011.02.041) | 图 1、表 1、§3，换液与扫描方向导致的压力及镜片形变模型 |
| J. H. Burnett、S. G. Kaplan，2004 | [Measurement of the refractive index and thermo-optic coefficient of water near 193 nm](https://doi.org/10.1117/1.1632501) | 原文摘要的波长、温度、n 和 dn/dT。另见 [NIST 测量方法说明](https://www.nist.gov/publications/measurement-refractive-index-and-thermo-optic-coefficient-water-near-193-nm-1) |
| D. Cao 等，2025 | [Thermal Control Systems in Projection Lithography Tools: A Comprehensive Review](https://doi.org/10.3390/mi16080880) | 二手综述 §5 和文献 57。用于追溯 Mulkens 的原厂数据，未采用未在原段确认的时窗 |

### 原厂页面和材料参数

- ASML 的 [TWINSCAN 双台工作方式](https://www.asml.com/en/company/stories/2021/twinscan-20-years-innovation)、[NXT:2000i](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt2000i)、[NXT:2100i](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt2100i) 和 [NXT:2150i](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt-2150i)分别用于核对时序、成像参数、版温控制、WT 涂层及实时计量。没有从产品宣传的整机提升百分比倒推内部热控限值。
- [Nikon Precision 的选件页](https://www.nikonprecision.com/products-and-technology/options-upgrades-and-modifications/options-and-upgrades/)中搜索 Custom Reticle Elasticity Enhancement，确认测量掩模升降温行为这一功能。
- [CERN 汇总的硅物性](https://ssd-rd.web.cern.ch/data/si-general.html)与 [Crystran 熔石英物性](https://www.crystran.com/optical-materials/fused-silica-sio2/)用于室温量级。模型中热容和水的物性取工程圆整值。台体实际牌号、涂层、硅晶向、气体组成、热阻和压强需实测。

## 2　ASML 物面与热状态估计

| 专利公开文本 | 取证位置 | 可用于设计的内容 |
|---|---|---|
| [US10642166B2](https://patents.google.com/patent/US10642166B2/en) | 图 2、4、5，出口 20、30 | 约 10–80 m/s 与优选 20–60 m/s，19–23 °C 与优选 21–22 °C。两股射流动量可调，数字都是出口工况 |
| [US10423081B2](https://patents.google.com/patent/US10423081B2/en) | 图 2、10 | 侧缘剪切导致速度不均，可沿宽度整形送风 |
| [US20150241796A1](https://patents.google.com/patent/US20150241796A1/en) | 图 9、11、23 和权利要求 13–14 | 不同方向的气流阵列与固定吹扫板，可比较流向对温度分布的影响 |
| [US20150355557A1](https://patents.google.com/patent/US20150355557A1/en) | 图 2、3A–C、4，腔体 205 | 台底未调温气体卷入曝光光路。气刀和抽气隔离与顶面移热任务不同 |
| [EP4774589A1](https://patents.google.com/patent/EP4774589A1/en) | 第 40–48 段，图 6、7 | 版处理模块中上下分流调温。标况流量与表面温度分布都不能移作 RS 曝光喷口要求 |
| [US20190391501A1](https://patents.google.com/patent/US20190391501A1/en) | 第 67、72 段，图 5、11 | 真空夹持凸点、柔性支承和泄漏密封，夹持接触点与柔性件分工 |
| [US8786832B2](https://patents.google.com/patent/US8786832B2/en) | 图 3、4B–C、7，321/325/230 | 低剪切支承层的材料组合、加速度和热梯度的模拟边界 |
| [US7025498B2](https://patents.google.com/patent/US7025498B2/en) | 表 1 材料物性对照 | 低膨胀与高导热比较使用该表的样值，不把 SiC 当作 SiSiC |
| [US10564555B2](https://patents.google.com/patent/US10564555B2/en) | 图 2–5，式 10、11 | 热模态动态模型与观测器。初温偏差可以通过反馈修正 |
| [WO2024132326A1](https://patents.google.com/patent/WO2024132326A1/en) | 摘要与形状测量模型 | 由形状估算掩模温度，需排除重夹、载荷和材料变化导致的非唯一性 |
| [US20250021017A1](https://patents.google.com/patent/US20250021017A1/en) | 摘要及热效应校准流程 | 先调初温、缓解寄生应力，再用非生产片校准。支持重夹后重新确认模型状态 |

## 3　ASML 晶圆台、支承、边缘与网格

| 专利公开文本 | 取证位置 | 可用于设计的内容 |
|---|---|---|
| [US8947630B2](https://patents.google.com/patent/US8947630B2/en) | 检索 Wafer stage exposure-side grid parameters | 区分 SUSD、SLSR、编码器热指纹，列出掩模及晶圆滑移和台体非弹性 |
| [US11940740B2](https://patents.google.com/patent/US11940740B2/en) | 图 5、11A | 两层机器指纹相同可抵消。方向交替造成的高空间频率不能单凭外观定性为热 |
| [CN111913368A](https://patents.google.com/patent/CN111913368A/zh) | 图 2、3，第 74–79、100–103 段 | 伞形片落片顺序、外环限流、片边换热和典型支点几何 |
| [US20090059199A1](https://patents.google.com/patent/US20090059199A1/en) | 第 46、51、58 段 | 片台初温失配与弛豫动作。温度稳定后仍需检验摩擦锁定 |
| [WO2025051465A1](https://patents.google.com/patent/WO2025051465A1/en) | 检索 burl stiffness 和 backfill gas pressure | 定位修正模型的物理输入。可指导采集，未给出本机摩擦和刚度标定结果 |
| [US9618858B2](https://patents.google.com/patent/US9618858B2/en) | 图 6、8，第 96–105、115–118 段 | 径向分体、热隔离、内部射流。片边抽排液与台内回水可共用通道 62，也可分设 62、120。参见[结构动画 01:36](../mechanics/README.md) |
| [US20170090304A1](https://patents.google.com/patent/US20170090304A1/en) | 图 9、10，第 89–90、170 段 | 离散连接桥、抽排体隔热、台体材料选项 |
| [EP4111261A1](https://patents.google.com/patent/EP4111261A1/en) | 图 5、6，第 61–76 段 | 承片体、热调主体、下支撑和抽排体。第 72 段区分上侧 41 与下侧 91 |
| [WO2022243005A1](https://patents.google.com/patent/WO2022243005A1/en) | 图 4，第 59–67 段 | 支点模块、主体、水路和背填气模块。制造接口独立于径向热隔离 |
| [US20130321788A1](https://patents.google.com/patent/US20130321788A1/en) | 图 4、5，长支点 530 | 镜块和 WT 之间的长支点，不能当作片侧支点 |
| [US12560872B2](https://patents.google.com/patent/US12560872B2/en) | 图 9D–G，式 2，图 10 | 片侧柔性支点与限位。图 10 的 EUV 例只能说明力学趋势 |
| [US9298104B2](https://patents.google.com/patent/US9298104B2/en) | 图 6–12 | 薄层加热与台体隔热，二维热机模型有 2 W 及凸点 1000 W/(m²·K) 的计算边界 |
| [US20220206400A1](https://patents.google.com/patent/US20220206400A1/en) | 第 100–106、151–155 段，图 8–12 | 铂薄膜、中心条带、边缘扇区、响应时间和可选水路。mK 表现来自热仿真 |
| [US20230280663A1](https://patents.google.com/patent/US20230280663A1/en) | 第 96、118、129、152–167 段 | 内外区不同热阻与方向刚度，结合位置和预期轨迹供热 |
| [US20260329195A1](https://patents.google.com/patent/US20260329195A1/en) | 第 59–65、71–74 段，图 3–5、10 | 片边缝排液蒸发与分段环形加热器搭接，平滑边界功率 |
| [US9939738B2](https://patents.google.com/patent/US9939738B2/en) | 图 4、5，预测器 60 和位置控制 62 | 两相流使片上作用点相对台测量点形变，用温度或应变预测位置偏差 |
| [US20170199470A1](https://patents.google.com/patent/US20170199470A1/en) | 第 4、35–36、42–44、56–59 段 | 各支路温度匹配、压降、温度计共同比对。背景目标不等于实测精度 |
| [EP1843206B1](https://patents.google.com/patent/EP1843206B1/en) | 第 45–51 段，图 6 | 内循环供回管路脉动和阻尼。不同于 IH 抽排的气液扰动 |

## 4　ASML 浸没头及跨部件耦合

| 专利公开文本 | 取证位置 | 可用于设计的内容 |
|---|---|---|
| [US9383655B2](https://patents.google.com/patent/US9383655B2/en) | 摘要及共同目标温度控制 | 末片、晶圆与液体之间应限制温度梯度，可用流量与温度联合控制 |
| [US8848164B2](https://patents.google.com/patent/US8848164B2/en) | 图 6 前后，分流点 110 | 单开口流量和变流速度的例值，旁路有助于上游近恒流 |
| [US9904177B2](https://patents.google.com/patent/US9904177B2/en) | 图 13 之前讨论 300、450 mm 的段落 | 浸没空间液温约 3 mK 内的设计例，湿足迹比例与重访时间影响换热和蒸发。该值没有公开统一统计窗 |
| [US11774857B2](https://patents.google.com/patent/US11774857B2/en) | 开口 50、弯月面 320 | 约 15 m/s 以上、优选约 20 m/s 指弯月面气体拖曳，不能拿来标定水流或 RS |
| [US8982316B2](https://patents.google.com/patent/US8982316B2/en) | 发明概述与图 14 | 区分测温目标与实施例的分辨能力 |
| [US9213246B2](https://patents.google.com/patent/US9213246B2/en) | 图 6 及两相流压力传递的论述 | 直接经流体传力、间接经 IH 传力，旁挂气腔或柔性壁缓冲 |
| [WO2018137816A1](https://patents.google.com/patent/WO2018137816A1/en) | 第 64–72 段 | 按路径设定建压和停抽时序，减少片间热史差 |
| [EP4728326A1](https://patents.google.com/patent/EP4728326A1/en) | 第 52–68、133 段，图 4 | 抽排沟干燥、湿态摩擦和方向性磨损，毛细液桥为候选措施 |
| [US20180067398A1](https://patents.google.com/patent/US20180067398A1/en) | 第 66–79 段，表 1，另见[授权文本](https://patents.justia.com/patent/10018926) | 衬层对过缝动态热负载的衰减。计算特征时间的倒数不能直接指定为伺服带宽 |
| [EP3172624B1](https://patents.google.com/patent/EP3172624B1/en) | 第 5、40–45 段，图 4 | 物镜末片边缘蒸发冷斑及轮廓环。识别时要看扰动是否固定在物镜坐标 |

## 5　Nikon 专利的独立佐证

| 专利公开文本 | 取证位置 | 能够交叉检验的判断 |
|---|---|---|
| [US20090097009A1](https://patents.google.com/patent/US20090097009A1/en) | 图 2、3，第 50、56 段 | 双侧柔性托片的约束和材料候选。不能据此确定 ASML 夹具 |
| [US8994918B2](https://patents.google.com/patent/US8994918B2/en) | 摘要，图 2A、2B | 扫描中以光信号时序差推断掩模畸变。1 m/s 台速下 1 ns 对应掩模侧 1 nm，不能与喷口气速混淆 |
| [US20050175497A1](https://patents.google.com/patent/US20050175497A1/en) | 摘要，调温和过滤流程 | 化学过滤器会随湿度发生吸放热。RS 送风的温度测点应覆盖末级过滤器下游 |
| [US20130182232A1](https://patents.google.com/patent/US20130182232A1/en) | 第 104–106、118–124、135–148 段，图 6、7 | 从图形照度估计浸没液温分布，调整像面或各供液口温度，并考虑测焦光路的折射误差 |

## 6　尚无公开定值的参数

本次证据没有把某一款 NXT 的 RT、WT 全层材料与几何、RS 喷嘴有效面积与近壁速度图、IH 各口生产流量、边缘和中心温控带宽、有效接触热导、滑移阈值及各项套刻分配一一对应。报告采用的压力、热负荷、传递率、曝光平均和差分公差均须按[规格篇的工况与方法](requirements-v1.md)替换。公开专利提供结构和数量级依据，使用前仍需确认实际配置。
