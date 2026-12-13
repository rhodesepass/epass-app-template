import json
from pathlib import Path
import re
import sys
import uuid

action, app, param = sys.argv[1:]
if not re.fullmatch(r"[a-z][a-z0-9_-]{0,33}", app) or app == "platform":
    sys.exit("请指定有效的 ID，例如 make init ID=myapp NAME=我的应用")
source = Path("appconfig.json")
config = json.loads(source.read_text(encoding="utf-8"))
if action == "init":
    if not param.strip() or config["uuid"] != "d64166f1-0482-4507-afce-ad8ff8a4f596":
        sys.exit("请填写 NAME，已初始化的应用请直接编辑 appconfig.json 并保留 UUID")
    config.update(name=param, uuid=str(uuid.uuid4()), executable={"file": app}, description=param)
    source.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    Path("app.mk").write_text(f"APP = {app}\n")
elif action == "stage":
    if config["executable"]["file"] != app:
        sys.exit("app.mk 与 appconfig.json 的入口不一致")
    Path(param, "appconfig.json").write_bytes(source.read_bytes())
else:
    sys.exit("unknown action")
