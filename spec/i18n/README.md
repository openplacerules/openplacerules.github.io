# Display labels in other languages

File: [`labels.json`](labels.json). Published at <https://openplacerules.org/spec/i18n/labels.json>.

OpenPlaceRules keeps one set of machine values everywhere: the activity keys (`camera_glasses`, `recording`, `ai_capture`, `robots`, `drones`, `ai_agents`) and the values `allowed`, `restricted` and `prohibited`. An activity that is left out stays **unspecified**, and unspecified never means allowed. None of that changes.

`labels.json` only says how to **show** those values to a person in their own language. A device set to Spanish can show "restringido" while the data behind it still says `restricted`.

## What is in the file

* `values`: `allowed`, `restricted`, `prohibited`, and `unspecified` (the label for an omitted activity).
* `activities`: the six activity keys.
* `status`: the registry lifecycle values `in_force`, `in_force_temporary`, `starts_soon` and `proposed`.

Languages: `en` (canonical), `es`, `ja`, `zh-Hans`, `ko`, `de`, `fr`. Every language except English is marked `"review": "needs native review"`. Native speakers are invited to correct the wording (see the review issue linked from the repository issues).

## Which language to use

Apps SHOULD pick the label from the device or user language setting, given as a BCP 47 tag such as `es` or `es-MX`.

1. Use the full tag if `labels.json` has it (match without regard to upper or lower case).
2. Otherwise fall back to the base language, so `es-MX` falls back to `es`, `de-AT` to `de`, and `ja-JP` to `ja`.
3. For Chinese, `zh`, `zh-CN`, `zh-SG` and `zh-Hans-*` use `zh-Hans`. Traditional Chinese (`zh-Hant`, `zh-TW`, `zh-HK`, `zh-MO`) has no label set yet, so it falls back to English.
4. Otherwise use English.

Example: a device set to `es` shows `restricted` as **restringido**. A device set to `es-MX` also shows **restringido**. A device set to a language that is not listed shows **restricted**.

The reference helper is [`lib/labels.js`](../../lib/labels.js) (`resolveLanguage(tag)` and `label(group, key, tag)`).

## Rules

* Labels are display only. They never change the meaning of a value or the machine value itself.
* Apps still read and compare the English machine values. Never store, send or match on a translated label.
* An omitted activity is shown with the `unspecified` label. It is never shown as allowed.
* The API and the MCP server return the English machine values only. They do not return display text, so they have no `lang` parameter; the app or device chooses the label.

## Original-language source wording

Registry entries may carry an optional `source_quote` (`text`, `lang`, and optionally `url`) with the official source's exact wording in its original language, next to the English `summary`. The optional `source.lang` says which language the cited source page is in. See SPEC.md section 12.
