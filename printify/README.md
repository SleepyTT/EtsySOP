# Printify 自动上架工具

用 Printify 官方 API 把 listing（标题/描述/标签/定价/图片）自动创建并发布到 Etsy。
零依赖，只需要 macOS 自带的 Python 3。

## 一次性设置

### 1. 生成 API token

Printify 网站 → 右上角头像 **My profile** → **Connections** → 生成 **Personal Access Token**。

把 token 保存到本目录的 `.env` 文件（不要提交到任何代码仓库或分享给别人）：

```
PRINTIFY_API_TOKEN=你的token
```

### 2. 填写 config.json

复制模板：

```bash
cp config.example.json config.json
```

然后用以下命令查出各个 ID，填进 `config.json`：

```bash
python3 printify_tool.py shops                 # 拿 shop_id (你的 Etsy 店铺)
python3 printify_tool.py blueprints poster     # 搜产品类型，拿 blueprint_id
python3 printify_tool.py providers <blueprint_id>          # 拿 print_provider_id
python3 printify_tool.py variants <blueprint_id> <provider_id>   # 拿每个尺寸的 variant_id
```

把 9 个尺寸对应的 `variant_id` 填进 `size_variant_map`。这一步只需要做一次。

## 日常使用

1. 用 `/etsy-print-listing` skill 生成文案和定价
2. 按 `listing.example.json` 的格式存一个 JSON 文件（或让 Claude 直接生成）
3. 运行：

```bash
python3 printify_tool.py create my_listing.json                  # 只创建 Printify 草稿
python3 printify_tool.py create my_listing.json --publish        # 创建并发布到 Etsy 草稿 (Hide in Store)
python3 printify_tool.py create my_listing.json --publish --active  # 创建并直接 Active 上架
python3 printify_tool.py publish <product_id>                    # 发布到 Etsy 草稿 (Hide in Store)
python3 printify_tool.py publish <product_id> --active           # 直接 Active 上架
```

脚本会自动校验：标题 ≤140 字符、标签 ≤13 个且每个 ≤20 字符、尺寸在 config 中有对应 variant。
价格单位是美元（脚本会自动转成 Printify 要求的美分）。

默认开启 **Free Economy Shipping**（`config.json` 里 `"free_shipping": true`），
创建产品时会在 Printify 勾选 free shipping + economy shipping，与店铺定价策略一致。
单个 listing 可用 JSON 字段 `"free_shipping": false` 覆盖。

listing JSON 里用 `"format"` 字段选方向（不写默认 portrait）：

| format | 产品 | 纸张 | 尺寸 |
|--------|------|------|------|
| `portrait` | Rolled Posters (1220/99) | Semi Glossy | 5x7 → 24x36 共 9 个 |
| `landscape` | Rolled Posters (1220/99) | Semi Glossy | 7x5 → 36x24 共 9 个 |
| `square` | Satin and Archival Matte Posters (1309/234) | Satin | 8x8 → 30x30 共 6 个 |

## 已知限制

- **Style / Room 属性**（Contemporary、Bedroom 等）是 Etsy 侧的 listing 属性，
  Printify API 不支持，发布后需要去 Etsy 后台手动勾选。
- 默认 `--publish` 会先 `PUT visible: false` 再发布（等同 Printify UI 的 Hide in Store），
  推送到 Etsy Drafts。仅传 `publish.json` 里的 `visible: false` 不可靠，必须两步都做。
  只有显式加 `--active` 才会直接 Active 上架。
- API 速率限制：发布 200 次/30 分钟，日常使用不会触及。
