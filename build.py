"""把 js/ 下的源码与 vendor/ 里的 Three.js 打成一个经典脚本 game.js。

这样双击 index.html 就能玩，不需要本地服务器（浏览器会拦截 file:// 的 ES 模块）。
修改 js/*.js 之后，运行 `python build.py` 重新生成。
"""

import re
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
VENDOR = BASE / "vendor"


def read(path):
    return path.read_text(encoding="utf-8")


def strip_imports(src):
    return re.sub(r"(?ms)^import\b.*?from\s+['\"][^'\"]+['\"];?", "", src)


def strip_exports(src):
    src = re.sub(r"(?ms)^export\s*\{[^}]*\}\s*;?", "", src)
    src = re.sub(r"^export\s+(?=(?:const|let|var|function|class)\b)", "", src, flags=re.M)
    return src


def module_source(path, wrapper=False):
    src = strip_exports(strip_imports(read(path)))
    return src


def main():
    three = strip_exports(read(VENDOR / "three.module.js"))
    orbit = module_source(VENDOR / "addons/controls/OrbitControls.js")
    rounded = module_source(VENDOR / "addons/geometries/RoundedBoxGeometry.js")
    utils = module_source(VENDOR / "addons/utils/BufferGeometryUtils.js")

    bricks = module_source(BASE / "js/bricks.js")
    recipes = module_source(BASE / "js/recipes.js")
    app = module_source(BASE / "js/main.js")

    chunks = [
        "/* 积木工坊 · Brick Studio — 自动生成的单文件版本（源码见 js/，改完运行 python build.py） */",
        "(function () {",
        "'use strict';",
        "/* ===== three.js r160 ===== */",
        three,
        "/* ===== addons ===== */",
        "const OrbitControls = (function () {\n" + orbit + "\nreturn OrbitControls;\n})();",
        "const RoundedBoxGeometry = (function () {\n" + rounded + "\nreturn RoundedBoxGeometry;\n})();",
        "const __bgu = (function () {\n" + utils + "\nreturn { mergeGeometries };\n})();",
        "const mergeGeometries = __bgu.mergeGeometries;",
        "/* ===== app ===== */",
        "(function () {",
        bricks,
        recipes,
        app,
        "})();",
        "})();",
    ]

    out = BASE / "game.js"
    out.write_text("\n".join(chunks), encoding="utf-8")
    print("built", out, f"{out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
