# OpenWrt 网关广域网分层诊断系统

汇集 OpenWrt One 板卡标识、物理网口载波、逻辑 WAN 状态和连通性探测快照，逐层定位掉线原因。结果返回具体网口和首个未通过的检查，供网关联调复查。

## 沿 WAN 接口定位断网环节

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/gateway-recovery-check
python gateway_triage.py demo.json
python -B -m unittest discover -s . -v
```

在离线样例中，eth0 有载波且已取得 IPv4 地址，默认网关可达，故障定位为上游探测失败。另一用例中，WAN 缺少设备名仍能定位物理掉线。

## 实现与文档

- [查看核心源码 · gateway_triage.py](project-extensions/gateway-recovery-check/gateway_triage.py)
- [网关软件包](package) · [设备平台](target) · [交叉编译工具链](toolchain)
- [接口、输入格式与示例](project-extensions/gateway-recovery-check/IMPLEMENTATION.md) · [OpenWrt 工程文档](README.upstream.md)
