# ePass 原生应用模板

在 x86_64 Linux 上解压 D1s SDK，首次执行 `"$SDK/relocate-sdk.sh"`。以下命令在仓库根目录运行。需要 GNU Make、Python 3 和 SDK 环境。

```bash
. "$SDK/environment-setup"
make init ID=myapp NAME="我的应用"
make package
make plan
make deploy
```

可跳过初始化直接试用 hello。新应用只初始化一次并提交生成的 app.mk 和 appconfig.json，后续发布保留 UUID。轻触计数，长按保存并退出。普通 make 只编译，package 生成 dist 下的 .eppk 与清单。plan 会通过 USB 上传校验，deploy 会安装到 NAND。更新前请退出旧程序。同版本重新打包用 make package REVISION=1。

源码放在 src/*.c，资源放 assets/。要使用图标就在清单指定 icon 为 assets/icon.png。app.mk 中可增加 EXTRA_PKGS 和 EXTRA_LIBS。自有资源使用 epass_resource 定位，写入数据请用 epass_data_path 或 epass_set_int 等设置接口。epass_run 在主线程分发输入和刷新 LVGL，网络请求请放到工作线程。
