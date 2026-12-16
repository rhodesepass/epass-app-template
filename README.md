# ePass 原生应用模板

用于开发 **ePass Next（srgncity / D1s）** 独立原生应用的最小模板仓库。点击 GitHub 上的 **Use this template** 或克隆本仓库即可开始。

## 快速开始

在 x86_64 Linux 上解压对应的 srgncity SDK，首次运行 `"$SDK/relocate-sdk.sh"`。需要 GNU Make、Python 3 和已重定位的 SDK 环境，以下命令在仓库根目录执行：

```bash
. "$SDK/environment-setup"
make init ID=myapp NAME="我的应用"
make package
make plan
make deploy
```

- 可跳过 `make init` 直接试用自带的 `hello` 示例（轻触计数，长按保存并退出）。
- 创建新应用时只执行一次 `make init`，提交生成的 `app.mk` 和 `appconfig.json`，后续所有版本**必须保留同一 UUID**。
- `make` 仅编译；`make package` 在 `dist/` 生成 `.eppk` 与 `packages.json`；`make plan` 通过 USB 上传并预检；`make deploy` 安装到 NAND。更新前请先退出旧程序。
- 修改应用内容后请提升 `appconfig.json` 中的 `app_ver`；同版本重新制包使用 `make package REVISION=1`。

## 项目结构与开发约定

- **源码与资源**：源码放 `src/*.c`，静态资源放 `assets/`。在 `app.mk` 中可通过 `EXTRA_PKGS` 和 `EXTRA_LIBS` 增加依赖。
- **图标**：将图标放到 `assets/icon.png`（建议 96×96 ~ 256×256 PNG，≤ 64 KiB），并在 `appconfig.json` 中设置 `"icon": "assets/icon.png"`。
- **路径与存储**：自有资源使用 `epass_resource()` 定位；持久化数据使用 `epass_data_path()` 或 `epass_set_int` / `epass_set_string` 等设置接口，不要直接写入系统目录。
- **线程模型**：`epass_run()` 在主线程分发输入和刷新 LVGL，网络请求或耗时 I/O 请放到工作线程。

## 进阶示例与分发

- 联网、TLS、本地收藏和视频播放器流式交接示例见 [epass-bilibili](https://github.com/inapp123/epass-bilibili)。
- 自行分享可直接分发 `dist/` 下生成的 `.eppk`（支持通过 Android 管理器直接导入，或用 `epntool package install <file>.eppk --scope app` 安装），也可使用 `epntool package repository` 托管自建静态软件源。
- 准备向官方软件源投稿时，请确保仓库可由官方 SDK 直接执行 `make package` 复现，具备独立 UUID、图标与开源许可证。

## 许可证

本项目采用 [MIT License](LICENSE)。基于本模板新建的应用可自由选择自己的许可证。
