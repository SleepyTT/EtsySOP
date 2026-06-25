#!/usr/bin/env python3
"""Printify 官方 API 工具 — 创建并发布 Etsy 打印作品 listing。

零第三方依赖，只用 Python 标准库。

用法:
  python3 printify_tool.py shops                                  # 列出店铺，拿 shop_id
  python3 printify_tool.py blueprints [关键词]                     # 搜索产品类型 (如 poster)
  python3 printify_tool.py providers <blueprint_id>               # 列出某产品的供应商
  python3 printify_tool.py variants <blueprint_id> <provider_id>  # 列出尺寸变体及 ID
  python3 printify_tool.py create <listing.json> [--publish]              # 创建并发布到 Etsy 草稿 (Hide in Store)
  python3 printify_tool.py create <listing.json> --publish --active       # 创建并直接 Active 上架
  python3 printify_tool.py publish <product_id>                           # 发布到 Etsy 草稿 (Hide in Store)
  python3 printify_tool.py publish <product_id> --active                  # 直接 Active 上架
  python3 printify_tool.py sync-tags <product_id> <listing.json>          # 补写 tags 并同步到 Etsy

API token 读取顺序: 环境变量 PRINTIFY_API_TOKEN > 本目录下 .env 文件。
"""

import base64
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

BASE_URL = "https://api.printify.com/v1"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(SCRIPT_DIR, "config.json")


TOKEN_NAMES = ("PRINTIFY_API_TOKEN", "PRINTIFY_API_KEY")


def load_token():
    token = next((os.environ[n] for n in TOKEN_NAMES if os.environ.get(n)), None)
    if not token:
        env_path = os.path.join(SCRIPT_DIR, ".env")
        if os.path.exists(env_path):
            with open(env_path) as f:
                for line in f:
                    key, _, value = line.strip().partition("=")
                    if key in TOKEN_NAMES and value:
                        token = value.strip().strip('"').strip("'")
    if not token:
        sys.exit(
            "错误: 未找到 API token。\n"
            "请在 Printify 网站 My profile → Connections 生成 Personal Access Token，\n"
            "然后执行: export PRINTIFY_API_TOKEN=你的token\n"
            f"或者在 {SCRIPT_DIR}/.env 中写入一行: PRINTIFY_API_TOKEN=你的token"
        )
    return token


def api(method, path, body=None):
    req = urllib.request.Request(
        BASE_URL + path,
        data=json.dumps(body).encode() if body is not None else None,
        method=method,
        headers={
            "Authorization": f"Bearer {load_token()}",
            "Content-Type": "application/json",
            "User-Agent": "ListingSOP-printify-tool/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            return json.loads(data) if data else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")
        sys.exit(f"API 请求失败 [{e.code}] {method} {path}\n{detail}")


def load_config():
    if not os.path.exists(CONFIG_PATH):
        sys.exit(
            f"错误: 缺少 {CONFIG_PATH}\n"
            "请复制 config.example.json 为 config.json，并按 README 填好\n"
            "shop_id / blueprint_id / print_provider_id / size_variant_map。"
        )
    with open(CONFIG_PATH) as f:
        return json.load(f)


# ---------- 查询命令 ----------

def cmd_shops():
    for s in api("GET", "/shops.json"):
        print(f"shop_id: {s['id']}  名称: {s['title']}  渠道: {s.get('sales_channel', '?')}")


def cmd_blueprints(keyword=None):
    blueprints = api("GET", "/catalog/blueprints.json")
    kw = (keyword or "").lower()
    hits = [b for b in blueprints if kw in b["title"].lower() or kw in b.get("brand", "").lower()]
    if not hits:
        print(f"没有匹配 '{keyword}' 的产品类型，共 {len(blueprints)} 种可选。")
        return
    for b in hits[:40]:
        print(f"blueprint_id: {b['id']:>5}  {b['brand']} — {b['title']}")
    if len(hits) > 40:
        print(f"... 还有 {len(hits) - 40} 个结果，请用更具体的关键词")


def cmd_providers(blueprint_id):
    for p in api("GET", f"/catalog/blueprints/{blueprint_id}/print_providers.json"):
        print(f"print_provider_id: {p['id']:>4}  {p['title']}")


def cmd_variants(blueprint_id, provider_id, keyword=None):
    data = api("GET", f"/catalog/blueprints/{blueprint_id}/print_providers/{provider_id}/variants.json")
    kw = (keyword or "").lower()
    for v in data.get("variants", []):
        if kw and kw not in v["title"].lower():
            continue
        print(f"variant_id: {v['id']:>6}  {v['title']}")


# ---------- 创建 / 发布 ----------

def shipping_product_fields(cfg, listing):
    """Etsy 侧 Free Economy Shipping（价格已含运费）。"""
    free_shipping = listing.get("free_shipping", cfg.get("free_shipping", True))
    if not free_shipping:
        return {}
    return {
        "sales_channel_properties": {"free_shipping": True},
        "is_economy_shipping_enabled": True,
    }


def prepare_local_image(image):
    """Printify base64 上传有大小限制；超大文件自动用 sips 压缩。"""
    max_bytes = 12 * 1024 * 1024
    if os.path.getsize(image) <= max_bytes:
        return image, None
    fd, tmp = tempfile.mkstemp(suffix=".jpg")
    os.close(fd)
    subprocess.run(
        ["sips", "-Z", "6000", "-s", "format", "jpeg", "-s", "formatOptions", "90", image, "--out", tmp],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    size_mb = os.path.getsize(tmp) / (1024 * 1024)
    print(f"图片较大，已自动压缩后上传 ({size_mb:.1f} MB): {os.path.basename(image)}")
    return tmp, tmp


def upload_image(image):
    """image 可以是本地文件路径或 https URL，返回 Printify 上传后的 image id。"""
    tmp_path = None
    if image.startswith("http://") or image.startswith("https://"):
        body = {"file_name": image.rsplit("/", 1)[-1], "url": image}
    else:
        if not os.path.exists(image):
            sys.exit(f"错误: 图片文件不存在: {image}")
        upload_path, tmp_path = prepare_local_image(image)
        try:
            with open(upload_path, "rb") as f:
                body = {
                    "file_name": os.path.basename(image),
                    "contents": base64.b64encode(f.read()).decode(),
                }
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
    result = api("POST", "/uploads/images.json", body)
    print(f"图片已上传, id: {result['id']}  ({result.get('width')}x{result.get('height')})")
    return result["id"]


def validate_tags(tags):
    if len(tags) > 13:
        sys.exit(f"错误: 标签超过 13 个 ({len(tags)})")
    too_long = [t for t in tags if len(t) > 20]
    if too_long:
        sys.exit(f"错误: 以下标签超过 20 字符: {too_long}")


def ensure_product_tags(shop_id, product_id, tags):
    """Printify POST create 有时不会保存 tags；发布前必须 PUT 确认。"""
    validate_tags(tags)
    product = api("GET", f"/shops/{shop_id}/products/{product_id}.json")
    current = product.get("tags") or []
    if current != tags:
        product = api("PUT", f"/shops/{shop_id}/products/{product_id}.json", {"tags": tags})
        saved = product.get("tags") or []
        if saved != tags:
            sys.exit(f"错误: Printify 未能保存 tags，当前: {saved}")
        print(f"  Tags 已写入 Printify ({len(tags)} 个)")
    else:
        print(f"  Tags 已在 Printify 中 ({len(tags)} 个)")


def cmd_create(listing_path, publish=False, publish_active=False):
    cfg = load_config()
    with open(listing_path) as f:
        listing = json.load(f)

    for key in ("title", "description", "tags", "image", "prices"):
        if key not in listing:
            sys.exit(f"错误: listing 文件缺少字段 '{key}'")
    fmt = listing.get("format", "portrait")
    if fmt not in cfg["formats"]:
        sys.exit(f"错误: 未知 format '{fmt}'，可选: {list(cfg['formats'])}")
    fmt_cfg = cfg["formats"][fmt]
    if len(listing["title"]) > 140:
        sys.exit(f"错误: 标题超过 140 字符 ({len(listing['title'])})")
    validate_tags(listing["tags"])

    size_map = fmt_cfg["size_variant_map"]
    unknown = [s for s in listing["prices"] if s not in size_map]
    if unknown:
        sys.exit(
            f"错误: prices 里的尺寸在 config.json 的 {fmt}.size_variant_map 中找不到: {unknown}\n"
            f"已配置的尺寸: {list(size_map)}"
        )

    image_id = upload_image(listing["image"])

    variants = [
        {"id": size_map[size], "price": round(price * 100), "is_enabled": True}
        for size, price in listing["prices"].items()
    ]
    product_body = {
        "title": listing["title"],
        "description": listing["description"],
        "tags": listing["tags"],
        "blueprint_id": fmt_cfg["blueprint_id"],
        "print_provider_id": fmt_cfg["print_provider_id"],
        "variants": variants,
        "print_areas": [
            {
                "variant_ids": [v["id"] for v in variants],
                "placeholders": [
                    {
                        "position": "front",
                        "images": [
                            {"id": image_id, "x": 0.5, "y": 0.5, "scale": 1.0, "angle": 0}
                        ],
                    }
                ],
            }
        ],
        **shipping_product_fields(cfg, listing),
    }

    product = api("POST", f"/shops/{cfg['shop_id']}/products.json", product_body)
    if product.get("sales_channel_properties", {}).get("free_shipping"):
        print("  Free Economy Shipping: 已开启")
    print(f"产品已创建, product_id: {product['id']}")
    print(f"  标题: {product['title']}")
    print(f"  启用尺寸: {len(variants)} 个")

    if publish:
        ensure_product_tags(cfg["shop_id"], product["id"], listing["tags"])
        do_publish(cfg["shop_id"], product["id"], hide_in_store=not publish_active)
    else:
        print("提示: 当前只是 Printify 草稿，未推送到 Etsy。")
        print(f"发布到 Etsy 草稿: python3 printify_tool.py publish {product['id']}")
        print(f"写入 tags: python3 printify_tool.py sync-tags {product['id']} {listing_path}")


def do_publish(shop_id, product_id, hide_in_store=True):
    if hide_in_store:
        # publish.json 里的 visible:false 单独使用不可靠；须先 PUT 设置产品 visible。
        api("PUT", f"/shops/{shop_id}/products/{product_id}.json", {"visible": False})

    body = {
        "title": True,
        "description": True,
        "images": True,
        "variants": True,
        "tags": True,
        "keyFeatures": True,
        "shipping_template": True,
    }
    if hide_in_store:
        body["visible"] = False
    api("POST", f"/shops/{shop_id}/products/{product_id}/publish.json", body)

    product = api("GET", f"/shops/{shop_id}/products/{product_id}.json")
    visible = product.get("visible")
    if hide_in_store and visible is not False:
        sys.exit(
            f"警告: 已请求 Hide in Store，但 product {product_id} 的 visible={visible}。\n"
            "请暂时不要在 Etsy 上正式发布，并检查 Printify 后台。"
        )

    mode = "Etsy 草稿 (Hide in Store)" if hide_in_store else "Etsy Active 上架"
    print(f"已发布 product {product_id} 到已连接的销售渠道 — {mode} (visible={visible})。")
    print("注意: Style 和 Room 属性需要去 Etsy 后台手动补充。")
    if hide_in_store:
        print("提示: 请到 Etsy → Drafts 确认 listing 在草稿区，而非 Active。")


def cmd_publish(product_id, publish_active=False):
    cfg = load_config()
    do_publish(cfg["shop_id"], product_id, hide_in_store=not publish_active)


def cmd_sync_tags(product_id, listing_path, hide_in_store=True):
    cfg = load_config()
    with open(listing_path) as f:
        listing = json.load(f)
    if "tags" not in listing:
        sys.exit("错误: listing 文件缺少字段 'tags'")
    ensure_product_tags(cfg["shop_id"], product_id, listing["tags"])

    body = {
        "title": False,
        "description": False,
        "images": False,
        "variants": False,
        "tags": True,
        "keyFeatures": False,
        "shipping_template": False,
    }
    if hide_in_store:
        body["visible"] = False
    api("POST", f"/shops/{cfg['shop_id']}/products/{product_id}/publish.json", body)
    print(f"Tags 已同步到 Etsy ({len(listing['tags'])} 个)。")


# ---------- 入口 ----------

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    cmd, rest = args[0], args[1:]
    if cmd == "shops":
        cmd_shops()
    elif cmd == "blueprints":
        cmd_blueprints(rest[0] if rest else None)
    elif cmd == "providers" and rest:
        cmd_providers(rest[0])
    elif cmd == "variants" and len(rest) >= 2:
        cmd_variants(rest[0], rest[1], rest[2] if len(rest) > 2 else None)
    elif cmd == "create" and rest:
        cmd_create(
            rest[0],
            publish="--publish" in rest,
            publish_active="--active" in rest,
        )
    elif cmd == "publish" and rest:
        cmd_publish(rest[0], publish_active="--active" in rest)
    elif cmd == "sync-tags" and len(rest) >= 2:
        cmd_sync_tags(
            rest[0],
            rest[1],
            hide_in_store="--active" not in rest,
        )
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
