# OpenWrt 网关广域网分层诊断系统

OpenWrt One 的 WAN 无法访问外网时，物理链路、逻辑接口、地址获取和上游连通性都可能是排查起点。本项目汇总一次只读 IPv4 状态快照，按网络层次报告第一个有证据支持的故障环节。结果带上板卡标识、物理网口、逻辑设备和地址，方便下一位工程师沿同一条链路复查。

## 一份能到网关、到不了上游的快照

样例 [demo.json](project-extensions/gateway-recovery-check/demo.json) 使用 OpenWrt One 的默认布线，`eth0` 为物理 WAN。快照综合板卡信息、netifd 的 WAN 状态、物理网口载波和两次独立的连通性探测。

| 检查顺序 | 样例观测 | 继续判断 |
| --- | --- | --- |
| 1. 物理载波 | `eth0=1` | 网口已有链路 |
| 2. 逻辑接口与地址 | `up=true`，`192.0.2.2/24` | WAN 已启用并获得 IPv4 地址 |
| 3. 网关探测 | `gateway=true` | 到本地网关可达 |
| 4. 上游探测 | `upstream=false` | 报告 `upstream_probe_failed` |

这个结果把复查范围缩小到网关之后的探测路径，仅凭这一份记录还无法区分目的端无响应、路由问题或运营商故障。

## 故障优先级

程序先核对板卡型号，再按该板默认物理 WAN 查载波。断线时 netifd 可能还没有给出逻辑设备名，仍然可以利用 `eth0` 的载波判断。已明确物理断开的情况下，`no_carrier` 优先于 WAN 未启用或未获得地址。若连载波记录都缺失，程序会报告输入不完整，避免把“未采集”当成“网线已断”。

## 运行与复查

在仓库根目录执行，需要 Python 3.10 或更新版本。分析只读取 JSON。此样例会输出诊断结果并返回 1；链路各项均可达时返回 0，快照结构或字段有误时返回 2。回归测试覆盖物理断线、上游失败以及缺失载波证据。

```sh
cd project-extensions/gateway-recovery-check
python3 gateway_triage.py demo.json
python3 -m unittest discover -v
```
