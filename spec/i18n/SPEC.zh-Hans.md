> 这是社区翻译的版本，欢迎通过 [GitHub](https://github.com/openplacerules/openplacerules.github.io/issues) 提出修正。
>
> This is a community translation. Corrections are welcome via [GitHub](https://github.com/openplacerules/openplacerules.github.io/issues).

> **翻译说明（待母语者审校）：** 本文件是 `SPEC.md` 的简体中文译文，由 AI 助手 Muse 翻译，尚未经母语者审校。英文版 `SPEC.md` 为正本（canonical）；如有不一致，以英文版为准。审校完成后可移除本说明。

# OpenPlaceRules — v0.1（草案，2026-11-21 修订）

一个小巧的、类似 robots.txt 的文件，让任何场所（咖啡馆、博物馆、学校、法院、公园、商店）都能以机器可读的形式说明那里是否允许**摄像眼镜、拍照/录像/录音、AI 采集、机器人和无人机**。
设备、应用和 AI 智能体可以在到访前或到达时读取它：“我可以在这里录制吗？”

状态：供讨论的草案。这里的任何内容都不是法律或法律意见；该文件陈述的是场所所有者的内部规则。

## 1. 文件存放位置

```
https://<该场所自己的域名>/.well-known/place-rules.json
```

* 以 `application/json`、UTF-8、通过 HTTPS 提供，大小在 64 KB 以下。
* 每个域名一个文件。拥有多个站点的连锁机构可以为每个站点发布一个文件，路径为 `/.well-known/place-rules/<site-id>.json`，并在主文件中以 `"sites": [...]` 列出（为 v0.2 预留）。
* 没有网站的场所可以列入登记册（见第 7 节），并标记为未验证。

## 2. 最小示例

```json
{
  "spec": "place-rules/0.1",
  "updated": "2026-11-21T09:00:00+07:00",
  "place": { "name": "Example Cafe", "geometry": { "type": "circle", "center": [13.7563, 100.5018], "radius_m": 40 } },
  "rules": { "camera_glasses": "restricted", "recording": "restricted", "ai_capture": "prohibited", "drones": "prohibited" },
  "conditions": "Photos of your own table are fine. Do not record staff or other guests without consent.",
  "contact": { "email": "hello@cafe.example" }
}
```

更多示例：`spec/examples/`（一个带分区和晚间时段的博物馆、一所学校）。
正式模式：`spec/place-rules.schema.json`（JSON Schema 2020-12）。

## 3. 活动

| 键 | 涵盖范围 |
|---|---|
| `camera_glasses` | 佩戴或使用带摄像头或麦克风的眼镜或其他可穿戴设备 |
| `recording` | 用任何设备（手机、相机、眼镜）拍照、录像或录音 |
| `ai_capture` | 将实时摄像头/麦克风输入发送给 AI（场景描述、人脸识别、实时转写） |
| `robots` | 地面机器人：送货机器人、人形机器人、移动服务机器人 |
| `drones` | 无人驾驶飞行器的起飞、降落或飞行 |
| `ai_agents` | 可选、自我声明：代表某人行事的软件智能体，例如购物或预订智能体，通过该场所的网站或在其门口到达 |

### 3.1 `ai_agents`（可选、自我声明）

`ai_agents` 说明代表某人行事的软件智能体（例如购物或预订智能体）是否可以通过该场所的网站或在其门口与该场所打交道。它是可选的、自我声明的：场所可以直接在自己的 `/.well-known/place-rules.json` 中填写它；或者，只有当场所自身公布的政策写明了该项规则时，登记册才会记录它，并将该政策链接为来源。它绝不会被推断；登记册只能根据场所自身公开的政策记录 `ai_agents`，绝不得根据门口的报告或传闻记录它。与每项活动一样，它取值为 `allowed`（允许）、`restricted`（有限制）或 `prohibited`（禁止）；如果缺失，答案为未说明（unspecified），绝不是允许。例如：一家自身政策页面称自动化购物智能体可以浏览、但不得下单的商店，可以公布 `"rules": { "ai_agents": "restricted" }`，并附 `"conditions": "智能体可以浏览；订单需要由人确认。"`

## 4. 取值

| 值 | 含义 |
|---|---|
| `allowed` | 允许；仍适用正常法律与礼仪 |
| `restricted` | 仅在 `conditions` 下允许（例如仅限个人照片、不得使用闪光灯、请先询问） |
| `prohibited` | 不允许（受 `exceptions` 约束，例如经批准的医疗/无障碍设备） |
| *（省略键）* | **未说明（unspecified）** — 该场所未作任何声明。读者不得（MUST NOT）将省略视为允许。 |

## 5. 范围：整个场所、分区、时段

* `rules` = 整个场所的默认值。`place.geometry` = 其适用范围：
  * circle：`{"type":"circle","center":[lat,lng],"radius_m":40}`（注意：为了可读性，`center` 为 lat,lng），或
  * GeoJSON `Polygon` / `MultiPolygon`，位置为 `[lng,lat]` 且环闭合（首尾位置相同；内环为孔洞）。
  使用最小的真实形状：建筑轮廓、地产边界线、空域圆。
* `zones[]` 覆盖某个区域（`geometry`，或仅 `name`，例如“礼拜堂”）、一个时段（`hours`）或两者兼有的默认值。
* 解析规则：最具体的匹配分区胜出；如果多个分区同样具体，**限制最严的值胜出**
  （`prohibited` > `restricted` > `allowed`）。`hours` 使用 `place.timezone`（IANA）。
* `expires`（可选）：在此时间之后，读者应重新获取，并将该文件视为已过期。
  用于临时规则（例如“会议期间禁止使用摄像眼镜，6 月 3–5 日”）。

## 6. 联系方式、例外、来源

* `place.wikidata`（可选）：该场所的 Wikidata 条目，例如 `"Q421084"`。许多 OpenStreetMap 对象已经带有 `wikidata` 标签，因此地图工具可以据此找到规则。仅在你确定是同一场所时才设置它。
* `contact.email` / `contact.url` — 询问许可或报告问题的地方。
* `exceptions` — 纯文本（最多 500 个字符）。
* `source` — 该文件所反映的、人类可读的政策页面。

## 7. 证明所有权（验证）

登记册仅在该场所的域名以以下方式之一证明时，才将条目标记为**经所有者验证**：

1. **well-known** — 文件本身由 `https://<domain>/.well-known/place-rules.json` 提供。
2. **meta 标签** — 该域名的主页包含
   `<meta name="place-rules-verification" content="<token>">`。
3. **DNS** — `_place-rules.<domain>` 处的一条 TXT 记录，值为 `place-rules-verification=<token>`。

令牌由登记册颁发（16–128 个 `[A-Za-z0-9_-]` 字符），并在 `verification.token` 中回显。
登记册中的其他所有内容都是**报告的、未经所有者验证的**，并且必须带有一个来源 URL。

### 7.1 登记册如何使用验证

* 经所有者验证的文件**覆盖**同一场所的每一条报告条目（登记册将报告条目保留为历史）。
* 如果该文件后来变得不可达或无效，登记册将其标记为**已过期（stale）**，并回答“unknown”，而不是旧规则。
* Meta 标签和 DNS 仅证明对域名的控制。规则本身始终从 `/.well-known/place-rules.json` 读取。

### 7.3 验证现有的登记册条目（OpenPlaceRules）

一个已被列出的场所可以在不新建规则文件的情况下被标记为**经所有者验证**：

1. **令牌。** `/verify/` 在浏览器中根据条目 id 和域名推导它：
   `"opr-" + base64url(SHA-256("openplacerules-verify/v1\n" + id + "\n" + domain))[0..24]`，
   其中域名为小写且不带 `www.`。它是确定性的、公开的；它只是将证明与一个条目绑定。证明就是对域名的控制。
2. **证明**，以下任一或两者：
   * `https://<domain>/.well-known/place-rules.json` 包含
     `{"openplacerules": {"id": "<id>", "token": "<token>"}}`（或此类对象的数组，每个条目一个）。
     该文件可以只包含此属性。如果它也是一个有效的 `place-rules/0.1` 文档，则仅当它恰好证明其中一条条目时，这些规则才替换该条目的报告规则。
   * `_openplacerules.<domain>` 或 `<domain>` 处的一条 DNS TXT 记录，值为
     `openplacerules-verify=<id>:<token>`。DNS 仅验证条目；规则保持为报告的规则。
3. **域名规则。** 域名必须是该条目官方来源（或官方网站）的主机，或该主机到其可注册域名的父域。例如：来源为 `visit.museum.org.uk` 时，允许 `visit.museum.org.uk` 或 `museum.org.uk`，绝不允许 `org.uk`、`museurn.org.uk`、`other.museum.org.uk`、`museum-org.uk`、`museum.org.uk.example.com`。Punycode（`xn--`）仅精确匹配。公共后缀、共享平台（云存储、社交网络、文档主机）和二级来源一律不允许。
4. **检查。** `.github/workflows/verify-owner.yml` 每日运行，也可按需运行（issue 表单或手动运行）。它通过 HTTPS 获取文件（重定向必须保持在该域名上，最大 64 KB），并通过 DNS-over-HTTPS 查找 TXT 记录。成功时，它将 `data/owner/<domain>.json`（kind `entry-verification`，含 `verified_at`）提交。不会存储电子邮件、姓名或用户名。
5. **重新验证。** 每日运行会重新检查每个已验证条目。连续两次确切未找到（不是超时或服务器错误）后，该条目会被降级：它再次显示为“报告的、未经所有者验证的”，并附有说明证明何时以及为何失效的注释。

### 7.2 点查询如何作答（“我可以在这里录制吗？”）

1. 收集其几何形状包含该点的条目（circle：距离 ≤ 半径；polygon：点在多边形内）。
   仅有一个点的条目会退回到一个短距离范围（单个场所为 150 米），并标记为低置信度。
   一个场所仅当其自身来源定义了更大区域时才达到更远范围；登记册随后会记录该范围
   （`location.reach_m`）以及定义它的来源部分（`location.reach_source`）。
   适用于整个行政辖区的规则（联邦、州、城市等）仅在其地图上标示的几何范围内，或在明确记录的半径内适用。两者都没有的辖区规则，绝不会根据与其代表点的距离而适用。
   连锁机构、运营商和系统（登记册字段 `applies_at: "own_sites"`）绝不会根据与它们代表点的距离来匹配：它们仅在 `sites` 中列出的站点（来自官方页面）匹配：在该站点映射的轮廓内（如果有），否则在该站点点位 150 米以内。
   距离所列站点（未列出站点时为代表点）500 米以内的其他条目会作为 `chains_and_operators` 单独返回，按由近到远排序，并附带 `distance_m`，不决定答案。
2. 剔除已失效、尚未生效、提议中（登记册状态 `proposed`：官方记录显示规则正在考虑中、尚未采纳）或已过期（stale）的条目。
3. 如果有任何经所有者验证的条目匹配，仅根据那些条目作决定；否则根据报告的条目。
4. 返回限制最严的匹配值，并附上每条匹配、其来源及其验证状态。

## 8. 版本管理

* `spec` 为 `place-rules/<major>.<minor>`。次版本仅添加可选字段；读者必须（MUST）忽略未知字段。
  主版本升级可能会改变含义；不了解该主版本的读者应将所有规则视为未说明。
* `updated`（必填）是所有者上次更改规则的时间。登记册按 `updated` 保存历史。

## 9. 读者指南（设备、应用、AI 智能体）

* 向用户展示规则，不要悄悄强制执行。文件是内部规则的声明，不是技术锁。
* 安全失败：如果文件缺失、无效或已过期，说“unknown”，而不是“allowed”。
* 缓存最多 24 小时（或直到 `expires`）。
* 法律始终凌驾于文件之上（例如国家无人机或隐私法律）。本规范不编码法律。

## 10. 为什么采用这种形式

* 与 `robots.txt` / `security.txt` 相同的心智模型：一个显而易见的 URL、由所有者控制、无需账户。
* 少数几个键和三个值，使其可手工编写、可被任何设备读取。
* 分区和时段涵盖了种子数据中的真实案例（例如威斯敏斯特教堂的礼拜堂和礼拜仪式、皇家加勒比的赌场/水疗区域、泰姬陵的主陵墓）。

## 11. 登记册新鲜度字段（可选，2026-12-16 添加）

这些字段由 OpenPlaceRules 登记册添加到它发布的条目中。它们不是场所自身 `/.well-known/place-rules.json` 文件的一部分。它们是可选的：不了解它们的读者会忽略它们，每个现有字段都保持其含义。想法来自 The Colony 的 0x4149。

每个发布的条目可以带有一个 `freshness` 对象：

| 字段 | 含义 |
|---|---|
| `checked_at` | 上次成功获取该条目的来源页面、且其内容与记录中的指纹相符的时间（UTC）。如果从未生成过指纹，则为 `null`，例如因为该站点阻止自动请求。 |
| `valid_until` | `checked_at` + `ttl_days`。在此时间之后，该检查为**已过期（stale）**，应重新运行。 |
| `ttl_days` | 生存时间（天）。默认为 **30**。 |
| `source_hash` | 来源页面内容的指纹，`sha256:<hex>`。HTML 被简化为可见文本：注释、`<head>`、脚本、样式、SVG、标签和多余空白会被移除，实体会被解码。PDF 被简化为提取出的文本。随机数、计数器或标记等小变化因此不会改变它。 |
| `needs_reread` | 当指纹自上次人工阅读后发生变化时为 `true`。该条目随后会被标记为需要人工重读；记录的规则不会自动更改。 |
| `state` | `fresh`、`stale`（已过 `valid_until`）、`changed`（`needs_reread`）或 `unchecked`。 |
| `link_outcome` | 上次尝试的结果：`ok`、`redirect`（在不同的最终 URL 得到应答）、`blocked-bot-wall`、`dead` 或 `timeout`。 |
| `http_status` | 上次尝试的 HTTP 状态，如果没有响应则为 `null`。 |
| `last_attempt_at` | 上次尝试运行的时间，无论成功与否。 |

规则：

* 哈希是触发器。如果后续获取给出相同的指纹，`checked_at` 会移动到该时间，`valid_until` 随之移动。如果不同，`needs_reread` 变为 `true`，`checked_at` 停留在上次未变化的检查，`source_hash` 显示新指纹。
* 被阻止、失效或超时的页面不会更新 `checked_at`；`valid_until` 随后显示上次良好检查距今多久。
* 当一个人重读来源并将该条目的 `retrieved` 日期更新为看到变化当天或之后时，该标记清除。
* 多个条目可以引用同一来源页面。它们共享其新鲜度。逐页面记录位于 [`/data/source-freshness.json`](https://openplacerules.org/data/source-freshness.json)。
* 新鲜度表示来源可达、且自阅读后未变化。它并不表示规则是正确的。

读取位置：`/data/seed.json`、`/api/v1/places.json`、`/api/v1/places/{id}.json`、各国家文件、`places.csv`（额外列 `checked_at`、`valid_until`、`source_hash`、`needs_reread`），以及 MCP 工具 `get_place_rule` 和 `search_place_rules`。

### 逐链接检查结果

每周的来源链接检查会写入 [`/data/freshness-last.json`](https://openplacerules.org/data/freshness-last.json)。除了总数（`ok`、`blocked`、`dead`），它还在 `links` 中列出每个不同的来源 URL，附其结果类别（`ok` / `redirect` / `blocked-bot-wall` / `dead` / `timeout`）、HTTP 状态或网络 `error`、`checked_at`、重定向时的 `final_url`，以及有多少条目引用它。`categories` 按不同来源 URL（`by_url`）和按条目（`by_entry`）给出计数。想法来自 The Colony 的 fieldnotes_ai 和 mica。

## 12. 其他语言的显示标签与来源原文措辞（可选，2026-12-28 添加）

本节仅涉及显示。它不改变任何规则：活动键以及 `allowed`、`restricted`、`prohibited` 的值在每个文件中都保持英文，省略的活动仍然是未说明（unspecified），绝不是允许。

### 12.1 显示标签

[`spec/i18n/labels.json`](labels.json) 给出规则值、`unspecified`、活动名称和登记册状态值（`in_force`、`in_force_temporary`、`starts_soon`、`proposed`）在英文、西班牙文、日文、简体中文、韩文、德文和法文中的显示标签。每个非英文标签集都标记为“needs native review”（需要母语者审校）。

* 应用在以用户语言显示规则时应（SHOULD）使用这些标签，使同一值在每个应用中读起来一致。
* 应用应（SHOULD）根据设备或用户语言设置选择标签集，以 BCP 47 标签给出，例如 `es` 或 `es-MX`。如果完整标签没有标签集，回退到基础语言（因此 `es-MX` 回退到 `es`），然后回退到英文。对于中文，`zh`、`zh-CN` 或 `zh-SG` 使用 `zh-Hans`。
* 示例：设置为 `es` 的设备将 `restricted` 显示为“restringido”。存储的值仍为 `restricted`。
* 标签绝不改变值的含义或机器值本身。应用仍读取、存储和比较英文机器值，绝不与译文标签匹配。
* API 和 MCP 服务器返回英文机器值，而不是显示文本，因此它们不接受语言参数。由应用或设备选择标签。

更多详情：[`spec/i18n/README.md`](README.md)。

### 12.2 来源原文措辞（登记册条目）

登记册条目可以在其英文 `summary` 旁带有一个可选的 `source_quote` 对象：

| 字段 | 含义 |
|---|---|
| `text` | 官方来源的确切措辞，按原文语言照抄。绝不是转述或翻译。 |
| `lang` | `text` 的语言，以 BCP 47 标签表示，例如 `nl`、`de`、`ja` 或 `zh-Hans`。 |
| `url` | 可选。引文抄自的页面，当它不是该条目的 `source.url` 时（例如以英文引用的页面的原文语言版本）。 |

可选的 `source.lang` 说明所引来源页面（`source.url`）使用哪种语言。

这两个字段都是可选的且向后兼容：没有它们的条目保持其含义，不了解它们的读者会忽略它们。引文帮助当地场所或读者核对英文摘要是否正确。它不改变记录的规则。英文 `summary` 仍是登记册的摘要。
