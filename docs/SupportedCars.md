<!-- Written by tools/supported_cars.py from config/profiles.conf and
docs/supported_cars.tsv. Change those and run it again, not this page. -->
# Supported cars

Look up your **firmware train**, not your model: two cars of the same model
can have different trains. See [How do I find my firmware train?](FAQ.md#find-train)
A `_1` or `_2` at the end makes no difference.

You need a digital cockpit that can show the car's own map. Trains that start
with `MST2_` or `MHI2Q_`, MIB3 and MH2P are [not supported](FAQ.md#other-units).

| Word | Meaning |
|---|---|
| **Works** | An owner has seen it on a car |
| Should work | Checked against the firmware, or the same program as a car that works. No car has confirmed it: [tell us](https://github.com/mib2h/mib2h-cluster-map/issues/new?template=4-works.yml) |
| Trial | Needs a trial line or its own settings, see the note or [Install](Install.md) |
| Update first | Too old. Update the car's firmware, at your own risk |
| Not known | Nobody has tried or checked it |

**Stays on a route** is whether the map stays when the phone starts a route.
"Needs a setting" is explained [here](FAQ.md#map-goes-on-route). **Extras** may need
switching on: see [Features](Features.md).

## VW

| Train | Cars | Android Auto map | CarPlay map | Stays on a route | Extras | Note |
|---|---|---|---|---|---|---|
| `MHI2_ER_VWG13_P4521` | Golf 7.5, Tiguan, Golf Alltrack | **Works** | **Works** | Yes | track and turn info |  |
| `MHI2_ER_VWG13_K4525` | Golf | **Works** | **Works** | Yes | track and turn info |  |
| `MHI2_ER_VWG13_P4512` | Golf R, Passat B8, Tiguan | **Works** | **Works** | Yes | track and turn info |  |
| `MHI2_ER_VWG13_P4174` | Passat R wagon | **Works** | Not known | Yes |  | [#49](https://github.com/mib2h/mib2h-cluster-map/issues/49) |
| `MHI2_ER_VWG13_P3657` | Golf GTE | **Works** | **Works** | Yes |  | [#100](https://github.com/mib2h/mib2h-cluster-map/issues/100), [#300](https://github.com/mib2h/mib2h-cluster-map/issues/300) |
| `MHI2_US_VWG13_P3662` | Golf (US) | **Works** | **Works** | Yes |  | [#10](https://github.com/mib2h/mib2h-cluster-map/issues/10) |
| `MHI2_US_VWG13_P3659` | US | Should work | **Works** | Needs a setting |  | [#213](https://github.com/mib2h/mib2h-cluster-map/issues/213) |
| `MHI2_ER_VWG11_K3342` | Passat B8 and GTE, Tiguan (8 in screen) | **Works** | **Works** | CarPlay yes, Android Auto needs a setting | track and turn info | With an iPhone leave `CLUSTERMAP_ADD_NAVIGNORE` at 0: CarPlay stops connecting ([#62](https://github.com/mib2h/mib2h-cluster-map/issues/62)) |
| `MHI2_ER_VWG11_K3332` | Golf 7, Passat B8 | **Works** | **Works** | CarPlay yes, Android Auto needs a setting |  | [#45](https://github.com/mib2h/mib2h-cluster-map/issues/45), [#231](https://github.com/mib2h/mib2h-cluster-map/issues/231) |
| `MHI2_ER_VWG11_P3301` | 8 in screen | **Works** | Should work | CarPlay yes, Android Auto needs a setting |  | [#33](https://github.com/mib2h/mib2h-cluster-map/issues/33) |
| `MHI2_ER_VWG11_S2125` | Passat B8, original firmware | Update first | Update first |  |  | Update to `K3342` first ([#39](https://github.com/mib2h/mib2h-cluster-map/issues/39)) |
| `MHI2_ER_VWG11_K2158` | 8 in screen, older firmware | Update first | Update first |  |  | Update to `K3342` first |
| `MHI2_JP_VW48x_P0953` | Japan | Trial | Not known | Needs a setting |  | [#37](https://github.com/mib2h/mib2h-cluster-map/issues/37) |
| `MHI2_JP_VW48x_P1001` | Arteon (Japan) | **Works** | Not known | Yes |  | [#317](https://github.com/mib2h/mib2h-cluster-map/issues/317) |
| `MHI2_CN_VW48x_P1102` | China | Should work | Not known | Needs a setting |  |  |
| `MHI2_CN_VW48x_P0841` | China | Should work | Should work | Needs a setting |  |  |
| `MHI2_CN_VW48x_P0627` | China | Not known | Should work | Needs a setting |  |  |

## SEAT

| Train | Cars | Android Auto map | CarPlay map | Stays on a route | Extras | Note |
|---|---|---|---|---|---|---|
| `MHI2_ER_SEG11_P4708` | Leon, Cupra | **Works** | Not known | Needs a setting | track and turn info |  |
| `MHI2_ER_SEG11_P4709` | Leon, Cupra, Tarraco | **Works** | **Works** | Yes | track and turn info |  |
| `MHI2_ER_SEG11_P4193` |  | Should work | Not known | Needs a setting |  |  |
| `MHI2_ER_SEG11_P4517` |  | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_SEG11_K4522` |  | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_SEG11_P3302` |  | Not known | Should work | Needs a setting |  |  |

## Skoda

| Train | Cars | Android Auto map | CarPlay map | Stays on a route | Extras | Note |
|---|---|---|---|---|---|---|
| `MHI2_ER_SKG13_P4526` | Superb 3, Kodiaq | **Works** | **Works** | Yes | track and turn info, CarPlay wheel zoom | [#15](https://github.com/mib2h/mib2h-cluster-map/issues/15), [#146](https://github.com/mib2h/mib2h-cluster-map/issues/146) |
| `MHI2_ER_SKG13_P4523` |  | **Works** | Not known | Needs a setting |  | [#56](https://github.com/mib2h/mib2h-cluster-map/issues/56) |
| `MHI2_ER_SKG13_P4518` |  | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_SKG11_K3343` |  | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_SKG11_K3333` |  | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_SKG11_K2129` | Older firmware | Update first | Update first |  |  | Update to `K3343` first |

## Audi

| Train | Cars | Android Auto map | CarPlay map | Stays on a route | Extras | Note |
|---|---|---|---|---|---|---|
| `MHI2_ER_AUG22_K3346` | A4 B9, Q5 FY | **Works** | **Works** | CarPlay yes, Android Auto needs a setting |  | [#14](https://github.com/mib2h/mib2h-cluster-map/issues/14), [#96](https://github.com/mib2h/mib2h-cluster-map/issues/96), [#295](https://github.com/mib2h/mib2h-cluster-map/issues/295) |
| `MHI2_ER_AUG22_K3344` | A4 B9, Q5 FY | **Works** | Not known | Needs a setting |  | The older name of `K3346` ([#14](https://github.com/mib2h/mib2h-cluster-map/issues/14)) |
| `MHI2_ER_AUG22_P3241` | A4 B9 with the colour display | Not known | **Works** | Needs a setting |  | [#304](https://github.com/mib2h/mib2h-cluster-map/issues/304) |
| `MHI2_US_AUG22_K3345` | A4 B9 (US) | Should work | **Works** | CarPlay yes, Android Auto needs a setting |  | [#301](https://github.com/mib2h/mib2h-cluster-map/issues/301) |
| `MHI2_US_AUG22_K3347` | A4 B9 (US) | Should work | Should work | CarPlay yes, Android Auto needs a setting |  |  |
| `MHI2_TW_AUG22_P0701` | A4 B9 (Taiwan) | **Works** | Not known | Needs a setting |  | A route still shows the compass ([#104](https://github.com/mib2h/mib2h-cluster-map/issues/104)) |
| `MHI2_JP_AUG22_P0623` | A4 B9 (Japan) | Not known | Trial | Needs a setting |  | [#277](https://github.com/mib2h/mib2h-cluster-map/issues/277) |
| `MHI2_CN_AUG22_K0730` | Q7 4M (China) | Should work | Trial | Needs a setting |  | [#274](https://github.com/mib2h/mib2h-cluster-map/issues/274), [#290](https://github.com/mib2h/mib2h-cluster-map/issues/290) |
| `MHI2_ER_AU37x_P5089` | A3, S3, RS3 8V | **Works** | Should work | Yes | cover art | [#51](https://github.com/mib2h/mib2h-cluster-map/issues/51), [#192](https://github.com/mib2h/mib2h-cluster-map/issues/192) |
| `MHI2_ER_AU37x_P5153` | A3, S3 8V | **Works** | Not known | Yes |  | [#63](https://github.com/mib2h/mib2h-cluster-map/issues/63), [#155](https://github.com/mib2h/mib2h-cluster-map/issues/155) |
| `MHI2_ER_AU37x_P4203` | A3, S3 8V | **Works** | Not known | Needs a setting |  | [#81](https://github.com/mib2h/mib2h-cluster-map/issues/81) |
| `MHI2_US_AU37x_P5107` | A3 (US) | Should work | Should work | Needs a setting |  |  |
| `MHI2_US_AU37x_K5512` | A3 (US) | Should work | Should work | Needs a setting |  |  |
| `MHI2_US_AU37x_P4219` | A3 (US) | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_AU276_P3243` | Q2 | Should work | Trial | Yes |  | [#157](https://github.com/mib2h/mib2h-cluster-map/issues/157) |
| `MHI2_ER_AU276_P5088` | Q2 | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_AU276_P5510` | Q2 | Should work | Should work | Needs a setting |  | [#330](https://github.com/mib2h/mib2h-cluster-map/issues/330) |
| `MHI2_US_AU276_P5083` | Q2 (US) | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_AU43x_P5098` | TT 8S | **Works** | Should work | Needs a setting |  | Needs its own settings ([#99](https://github.com/mib2h/mib2h-cluster-map/issues/99)) |
| `MHI2_US_AU43x_P5124` | TT 8S (US) | Should work | Should work | Needs a setting |  | Needs its own settings ([#99](https://github.com/mib2h/mib2h-cluster-map/issues/99)) |
| `MHI2_US_AU43x_P5180` | TT 8S (US) | Should work | Should work | Needs a setting |  | Needs its own settings ([#99](https://github.com/mib2h/mib2h-cluster-map/issues/99)) |
| `MHI2_ER_AU62x_P5099` | Q7 | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_AU62x_K3331` | Q7 | Should work | Should work | Needs a setting |  |  |
| `MHI2_US_AU62x_P5125` | Q7 (US) | Should work | Should work | Needs a setting |  |  |
| `MHI2_US_AU62x_P5181` | Q7 (US) | Should work | Should work | Needs a setting |  |  |
| `MHI2_ER_AU57x_K3663` | A6, A7, RS7 C7.5 | **Works** | **Works** | Yes | CarPlay wheel zoom | [#68](https://github.com/mib2h/mib2h-cluster-map/issues/68), [#140](https://github.com/mib2h/mib2h-cluster-map/issues/140), [#147](https://github.com/mib2h/mib2h-cluster-map/issues/147) |
| `MHI2_ER_AU57x_P3634` | A6 C7.5 | **Works** | **Works** | Needs a setting |  | [#158](https://github.com/mib2h/mib2h-cluster-map/issues/158), [#204](https://github.com/mib2h/mib2h-cluster-map/issues/204), [#230](https://github.com/mib2h/mib2h-cluster-map/issues/230) |
| `MHI2_ER_AU57x_P3236` | A6, A7 C7.5 | **Works** | Not known | Yes |  | [#127](https://github.com/mib2h/mib2h-cluster-map/issues/127) |
| `MHI2_US_AU57x_K3341` | A7 C7.5 (US) | **Works** | **Works** | Yes |  |  |
| `MHI2_US_AU57x_P3327` | A6, A7 C7.5 (US) | Should work | **Works** | Yes |  | [#168](https://github.com/mib2h/mib2h-cluster-map/issues/168) |
| `MHI2_US_AU57x_P3237` | A6, A7 C7.5 (US) | Should work | **Works** | Yes |  | [#176](https://github.com/mib2h/mib2h-cluster-map/issues/176) |
| `MHI2_US_AU57x_K3324` | A6, A7 C7.5 (US) | Not known | Should work | Yes |  |  |
| `MHI2_KR_AU57x_P0901` | A6, A7 C7.5 (Korea) | **Works** | Trial | Needs a setting |  | [#164](https://github.com/mib2h/mib2h-cluster-map/issues/164) |
| `MHI2_CN_AU57x_K1006` | A6L, A7 C7.5 (China) | **Works** | **Works** | Yes | CarPlay wheel zoom | [#279](https://github.com/mib2h/mib2h-cluster-map/issues/279) |
| `MHI2_TW_AUG11_S0011` | A6 C7.5 (Taiwan) | **Works** | Not known | Yes |  | [#313](https://github.com/mib2h/mib2h-cluster-map/issues/313) |
| `MHI2_TW_AUG11_P0011` | A6, A7 C7.5 (Taiwan) | Should work | Trial | Needs a setting |  | [#243](https://github.com/mib2h/mib2h-cluster-map/issues/243) |
| `MHI2_ER_AU57x_K2570` | A6, A7 C7.5, older firmware | Update first | Should work | Yes |  | Android Auto: update to `K3663` first |
| `MHI2_ER_AU57x_K2589` | A6, A7 C7.5, older firmware | Update first | Should work | Yes |  | Android Auto: update to `K3663` first |
| `MHI2_US_AU62x_K2569` | Q7 (US), older firmware | Update first | Should work | Needs a setting |  |  |
| `MHI2_US_AU62x_K2588` | Q7 (US), older firmware | Update first | Should work | Needs a setting |  |  |

## Porsche

| Train | Cars | Android Auto map | CarPlay map | Stays on a route | Extras | Note |
|---|---|---|---|---|---|---|
| `MHI2_ER_POG24_K5137` | Panamera 971 | Trial | Should work | Needs a setting |  | Needs its own settings ([#322](https://github.com/mib2h/mib2h-cluster-map/issues/322)) |
| `MHI2_ER_POG24_K4196` | Panamera | Should work | Should work | Needs a setting |  | Cockpit settings not known yet |
| `MHI2_ER_POG11_K5126` |  | Should work | Should work | Needs a setting |  | Cockpit settings not known yet |
| `MHI2_US_POG24_K5136` | US | Should work | Should work | Needs a setting |  | Cockpit settings not known yet |
| `MHI2_US_POG11_K5186` | US | Should work | Should work | Needs a setting |  | Cockpit settings not known yet |

## My train is not here

Install the latest release anyway. On firmware it does not know, it installs
nothing and collects the files we need. Then open an
[Add my car](https://github.com/mib2h/mib2h-cluster-map/issues/new?template=2-add-my-car.yml) issue.
