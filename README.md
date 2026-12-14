# Airbnb API

[English](#english) · [中文](#中文)

## English

This repo reads public Airbnb data with Python or curl. You can search Airbnb listings by city and read a listing's details, guest reviews, and availability calendar. You need one EveryInfra API key. You do not need an Airbnb account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Airbnb API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/airbnb-api?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/airbnb-api.git
cd airbnb-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search London --out listings.csv
python main.py listing "<listing url>" --out listing.json
python main.py reviews "<listing url>" --out reviews.csv
python main.py calendar "<listing url>" --out calendar.csv
```

- For `search`, pass a city, area or destination (for example London), not a host name or listing id.
- For `listing`, `reviews` and `calendar`, pass a /rooms/<listing id> link or the listing id. The `url` from a `search` result works.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"airbnb","action":"search","params":{"keyword":"London"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `property_detail`, `reviews`, and `calendar` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `property_detail` | $1.39 |
| `reviews` | $1.39 |
| `calendar` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_pricing>
- Prices for the 1 other Airbnb capability are on the platform page: <https://everyinfra.com/en/airbnb-api?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `property_type` | Listing type (apartment, villa, guesthouse and so on). |
| `person_capacity` | Maximum number of guests. |
| `price` | Price as a number without a currency symbol; see currency. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `lat` | Latitude. |
| `lng` | Longitude. |
| `location` | Location description passed through as is; the format varies by platform. |
| `host_name` | Name of the host. |
| `amenities` | List of amenities (WiFi, kitchen, washer and so on). |
| `image_url` | Image link. |
| `check_in` | Check-in date of the stay this result is for, YYYY-MM-DD. |
| `check_out` | Check-out date of the stay this result is for, YYYY-MM-DD. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/airbnb-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_fields_search>

#### `property_detail` (property details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `property_type` | Listing type (apartment, villa, guesthouse and so on). |
| `room_type` | Room type (entire place, private room, shared room). |
| `person_capacity` | Maximum number of guests. |
| `bathrooms` | Number of bathrooms. |
| `beds` | Number of beds. |
| `location` | Location description passed through as is; the format varies by platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `host_name` | Name of the host. |
| `is_superhost` | Whether the host is a Superhost. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/airbnb-api/property_detail?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_fields_property_detail>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `author_name` | Author's display name. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/airbnb-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_fields_reviews>

#### `calendar` (availability calendar)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `date` | The date this calendar entry refers to. |
| `available` | Whether the date can be booked. |
| `available_for_checkin` | Whether the date can be used as a check-in day. |
| `available_for_checkout` | Whether the date can be used as a check-out day. |
| `bookable` | Whether it can be booked now. |
| `min_nights` | Minimum number of nights per stay. |
| `max_nights` | Maximum number of nights per stay. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/airbnb-api/calendar?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_fields_calendar>

### FAQ

**Do I need an Airbnb account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_faq>

**Can I connect the Airbnb API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_faq>.

**What legal points apply when I use Airbnb data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Airbnb data can I get?**

The EveryInfra Airbnb API has 5 capabilities:

- keyword search
- property details
- reviews
- host profiles
- availability calendar

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/airbnb-api?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search London --out listings.csv` | 2026-11-29 18:55 | 20 | $0.001389 |
| `python main.py listing "<listing url>" --out listing.json` | 2026-11-29 18:55 | 1 | $0.001389 |
| `python main.py reviews "<listing url>" --out reviews.csv` | 2026-11-29 18:56 | 20 | $0.001389 |
| `python main.py calendar "<listing url>" --out calendar.csv` | 2026-11-29 18:56 | 31 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Airbnb 公开数据：按城市搜房源，读房源详情、房客评价和可订日历。只需一把 EveryInfra API Key，不用 Airbnb 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Airbnb 共 5 个能力：<https://everyinfra.com/airbnb-api?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/airbnb-api.git
cd airbnb-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search London --out listings.csv
python main.py listing "<房源链接>" --out listing.json
python main.py reviews "<房源链接>" --out reviews.csv
python main.py calendar "<房源链接>" --out calendar.csv
```

- `search` 传城市、区域或目的地名称（如 London），不是房东名或房源 ID。
- `listing`、`reviews`、`calendar` 传 /rooms/<房源 ID> 链接或房源 ID，可用 `search` 结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"airbnb","action":"search","params":{"keyword":"London"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`property_detail`、`reviews`、`calendar` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 房源详情 | `property_detail` | $1.39 |
| 评价 | `reviews` | $1.39 |
| 房源可订日历 | `calendar` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_pricing>
- Airbnb 其他 1 个能力的单价见平台页 <https://everyinfra.com/airbnb-api?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `property_type` | 房源类型（公寓/别墅/民宿等）。 |
| `person_capacity` | 可住人数上限。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `lat` | 纬度。 |
| `lng` | 经度。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `host_name` | 房东名称。 |
| `amenities` | 设施清单（WiFi/厨房/洗衣机等）。 |
| `image_url` | 图片链接。 |
| `check_in` | 这条结果对应的那次住宿的入住日期，格式 YYYY-MM-DD。 |
| `check_out` | 这条结果对应的那次住宿的退房日期，格式 YYYY-MM-DD。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/airbnb-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_fields_search>

#### `property_detail`（房源详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `property_type` | 房源类型（公寓/别墅/民宿等）。 |
| `room_type` | 房间类型（整套/独立房间/合住房间）。 |
| `person_capacity` | 可住人数上限。 |
| `bathrooms` | 卫生间数。 |
| `beds` | 床位数。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `host_name` | 房东名称。 |
| `is_superhost` | 是否为超赞房东。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/airbnb-api/property_detail?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_fields_property_detail>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `author_name` | 作者昵称（显示名）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/airbnb-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_fields_reviews>

#### `calendar`（房源可订日历）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `date` | 该日历项对应的日期。 |
| `available` | 该日期是否可订。 |
| `available_for_checkin` | 该日期是否可作为入住日。 |
| `available_for_checkout` | 该日期是否可作为退房日。 |
| `bookable` | 当前是否可预订。 |
| `min_nights` | 最少连住晚数。 |
| `max_nights` | 最多连住晚数。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/airbnb-api/calendar?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_fields_calendar>

### 常见问题

**调用时要不要提供 Airbnb 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_faq>

**能把 Airbnb 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_faq>。

**用 Airbnb 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Airbnb 的哪些数据？**

Airbnb 有 5 个能力：关键词搜索、房源详情、评价、房东资料、房源可订日历。每个能力的参数和返回字段见平台页 <https://everyinfra.com/airbnb-api?utm_source=github&utm_medium=example_repo&utm_campaign=airbnb-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search London --out listings.csv` | 2026-11-29 18:55 | 20 | $0.001389 |
| `python main.py listing "<房源链接>" --out listing.json` | 2026-11-29 18:55 | 1 | $0.001389 |
| `python main.py reviews "<房源链接>" --out reviews.csv` | 2026-11-29 18:56 | 20 | $0.001389 |
| `python main.py calendar "<房源链接>" --out calendar.csv` | 2026-11-29 18:56 | 31 | $0.001389 |

`property_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1659276604029181120",
  "title": "Otherwander Soho - Adults Only, Upper Single Nest.",
  "text": "Upper single nest offers a quiet, comfortable stay with soun…",
  "rating": 4.65,
  "review_count": 133,
  "rating_scale": 5
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
