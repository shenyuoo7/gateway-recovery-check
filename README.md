# OpenWrt 网关广域网分层诊断系统

汇集 OpenWrt One 板卡标识、物理网口载波、逻辑 WAN 状态和连通性探测快照，逐层定位掉线原因。结果返回具体网口和首个未通过的检查，供网关联调复查。

## 系统源码

系统采用 [openwrt](https://github.com/openwrt/openwrt/tree/20ce29310bc9354c93caab8e72dfffcb6fcdc2e8) 的源码快照，点击下列目录或文件即可查看实现。

- [网关软件包](package)
- [设备平台](target)
- [交叉编译工具链](toolchain)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `gateway_triage.py`](project-extensions/gateway-recovery-check/gateway_triage.py)**

[扩展说明、输入样例及运行步骤](project-extensions/gateway-recovery-check/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/gateway-recovery-check`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

