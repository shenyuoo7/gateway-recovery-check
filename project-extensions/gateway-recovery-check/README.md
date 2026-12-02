# OpenWrt 网关广域网分层诊断系统

汇集 OpenWrt One 板卡标识、物理网口载波、逻辑 WAN 状态和连通性探测快照，逐层定位掉线原因。结果返回具体网口和首个未通过的检查，供网关联调复查。

**[查看核心源码 · `gateway_triage.py`](gateway_triage.py)**

[test_portfolio.py](test_portfolio.py) · [demo.json](demo.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python gateway_triage.py demo.json
python -B -m unittest discover -s . -v
```

样例包含故障记录，诊断命令返回 1 表示检出了样例中的异常。

## 验证范围

在离线样例中，eth0 有载波且已取得 IPv4 地址，默认网关可达，故障定位为上游探测失败。另一用例中，WAN 缺少设备名仍能定位物理掉线。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 openwrt。[来源与对应版本](UPSTREAM.md)
