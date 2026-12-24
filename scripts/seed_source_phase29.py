"""Phase 29 (2026-12-11): registry expansion batch 7, mainland China and Hong Kong focus. Beijing's drone flight, possession and carriage ban (in force 15 Nov 2026),
whole-city controlled airspace in Tianjin, Shanghai's suitable-airspace notice, the Hangzhou Xiaoshan airport clearance measures, the national real-name registration standard,
the military-zone photography and low-flying ban, three categories of controlled airspace from Article 19 of the State Council and Central Military Commission drone regulation,
mainland museums (National Museum of China, Shanghai Museum, Capital Museum, the Terracotta Army museum, Mogao Caves) and Hong Kong museums and the airport, plus MTA New York,
LEGOLAND parks and the Heathrow and Gatwick drone zones. Each read from its official page on 2026-12-11. Summaries say only what the source says; anything else is not stated.
No sourced rule found is not permission: entries leave out any activity the source does not mention."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-11")
    E.append(kw)

# ---------------- Mainland China: drones and airspace ----------------
add(
    name="Beijing (drone flight, possession and carriage ban)",
    id="beijing-drone-flight-possession-and-carriage-ban-2026",
    kind="jurisdiction", scope="jurisdiction", country="CN", region="Beijing",
    boundary="Beijing, China", threshold=0.005,
    rules={"drones": "prohibited"},
    summary=(
        "The revised Beijing Municipal Provisions on Unmanned Aircraft (passed by the Beijing People's Congress Standing Committee on 11 September 2026, in force 15 November 2026) make the whole of "
        "Beijing unmanned-aircraft controlled airspace and prohibit flying unmanned aircraft anywhere in the municipality. They also prohibit possessing or storing unmanned aircraft and their core "
        "components in Beijing, and transporting or carrying them into Beijing; selling or renting them to people in Beijing is prohibited too. Article 6 allows purchase, transport and storage only "
        "where the city police approve after a safety assessment and list the unit, for counter-terrorism and security, disaster relief or major events; teaching, research and production by schools, "
        "research bodies and manufacturers; and agriculture and forestry. Article 8 sets penalties: for flying, stopping the flight, confiscating the aircraft and a fine of RMB 1,000 to 10,000; for "
        "possession, carrying in, sale or illegal modification, confiscation and, for individuals, a fine of RMB 500 to 5,000. The text does not mention camera glasses or recording."
    ),
    status="in_force", date="2026-09-11", effective_from="2026-11-15",
    lifecycle_note=(
        "Official text (Beijing Municipal Provisions on Unmanned Aircraft, revised 2026-09-11, Article 3, read 2026-12-11): “本市行政区域全域为无人驾驶航空器管制空域。禁止在本市行政区域内实施无人驾驶航空器飞行活动。"
        "禁止在本市行政区域内持有、存放无人驾驶航空器及其核心部件。禁止运输、携带无人驾驶航空器及其核心部件进入本市行政区域。” Article 12: in force from 15 November 2026. The Beijing government portal's report of 13 September 2026 "
        "confirms the revision and that the storage ban is the 'whole-city storage ban' (全域禁存). The earlier Beijing information-verification measures were stopped when this version took effect. "
        "Replaces the earlier Beijing rules in force from 1 May 2026."
    ),
    source="https://www.ncsti.gov.cn/kjdt/tzgg/202611/t20261117_263927.html",
    publisher="Beijing Municipal People's Congress Standing Committee (text on the Beijing government portal)",
    via="https://www.beijing.gov.cn/ywdt/yaowen/202609/t20260913_4861674.html", source_type="official",
)
add(
    name="Tianjin (whole city is drone controlled airspace)",
    id="tianjin-whole-city-drone-controlled-airspace",
    kind="jurisdiction", scope="jurisdiction", country="CN", region="Tianjin",
    boundary="Tianjin, China", threshold=0.005,
    rules={"drones": "restricted"},
    summary=(
        "Tianjin Municipal People's Government notice of 30 September 2026 states that the whole administrative area of Tianjin is unmanned-aircraft controlled airspace, and that the earlier notice of "
        "4 June 2026 publishing airspace suitable for micro, light and small unmanned aircraft is repealed. Under Article 19 of the national Interim Regulations on the Flight Management of Unmanned Aircraft, "
        "unmanned-aircraft flights in controlled airspace need prior approval from the air traffic management authority. The Tianjin notice itself does not describe exemptions, penalties or camera glasses."
    ),
    status="in_force", date="2026-09-30", effective_from="2026-09-30",
    lifecycle_note=(
        "Official text (Tianjin Municipal People's Government notice, 2026-09-30, read 2026-12-11): “天津市行政区全域为无人驾驶航空器管制空域。本通告自发布之日起施行。2026年6月4日发布的《天津市人民政府关于公布本市微型轻型小型无人驾驶航空器适飞空域范围的通告》同时废止。” "
        "The approval requirement is from the national regulation (State Council and Central Military Commission Order 761, Article 19): “未经空中交通管理机构批准，不得在管制空域内实施无人驾驶航空器飞行活动。”"
    ),
    source="https://www.tj.gov.cn/sy/tzgg/202609/t20260930_7386087.html",
    publisher="Tianjin Municipal People's Government",
    via="https://www.gov.cn/zhengce/zhengceku/202306/content_6888800.htm", source_type="official",
)
add(
    name="Shanghai (drone controlled airspace outside the designated suitable zones)",
    id="shanghai-drone-controlled-airspace-outside-suitable-zones",
    kind="jurisdiction", scope="jurisdiction", country="CN", region="Shanghai",
    boundary="Shanghai, China", threshold=0.005,
    rules={"drones": "restricted"},
    summary=(
        "Shanghai Municipal People's Government notice Hu Fu Fa [2026] No. 12 (29 July 2026) publishes the 2026 map of airspace suitable for micro, light and small unmanned aircraft: the green areas on the map, "
        "up to 120 m true height. Airspace outside those areas is unmanned-aircraft controlled airspace, where flights need approval from the air traffic management authority. The city's explanation of 7 August 2026 says "
        "the suitable airspace now covers 57% of the city's land area (46% in the 2023 version) and that micro, light and small drones flying in suitable airspace need not apply to the air traffic management authority. "
        "The map can be checked on the national unmanned aircraft platform and Shanghai's low-altitude platform. This entry marks the city as restricted because most flights depend on where exactly the aircraft is; check the official map. "
        "The notice does not mention camera glasses or recording."
    ),
    status="in_force", date="2026-07-29",
    lifecycle_note=(
        "Official text (Shanghai Municipal People's Government notice Hu Fu Fa [2026] No. 12, 2026-07-29, read 2026-12-11): “适飞空域范围为《上海市微型轻型小型无人驾驶航空器适飞空域范围（2026版）》绿色区域的真高120米以下空域……适飞空域范围以外的空域为无人驾驶航空器管制空域。” "
        "It replaces notice Hu Fu Fa [2025] No. 14 of December 2025. The 57% figure and the statement that flights in suitable airspace need no application are from the municipal explanation of 2026-08-07. "
        "The approval requirement for controlled airspace is in Article 19 of State Council and Central Military Commission Order 761."
    ),
    source="https://www.shanghai.gov.cn/202618zfwj/20260923/3563787dc3b547fb82e459ed74fef1e2.html",
    publisher="Shanghai Municipal People's Government",
    via="https://www.shanghai.gov.cn/wzjd/20260807/11c84a99f9c64c1cb19cacd0096c0124.html", source_type="official",
)
add(
    name="Hangzhou Xiaoshan International Airport (clearance protection and drone approval)",
    id="hangzhou-xiaoshan-international-airport-clearance-protection-drones",
    kind="airport", scope="venue", country="CN", region="Zhejiang",
    geo="Hangzhou Xiaoshan International Airport",
    rules={"drones": "restricted"},
    summary=(
        "Hangzhou Municipal People's Government measures Hang Zheng Han [2026] No. 72 (in force 1 November 2026) set a clearance protection area of 55 km radius around the Xiaoshan airport reference point, "
        "split into an inspection area and an attention area. Item 11 says that without approval from the air traffic management authority, no unmanned-aircraft flight may take place above the airport's obstacle "
        "limitation surface area. The official explanation says the measures also list ten kinds of act that endanger flight, including releasing racing pigeons and floating objects such as balloons. They do not mention camera glasses or recording. "
        "The registry shows a point; the obstacle limitation surface is set by the airport authority, not by this entry."
    ),
    status="in_force", date="2026-07-10", effective_from="2026-11-01",
    lifecycle_note=(
        "Official text (Hangzhou Municipal People's Government, Hang Zheng Han [2026] No. 72, issued 2026-07-10, item 11, read 2026-12-11): “未经空中交通管理机构批准，萧山机场障碍物限制面区域上空不得实施无人驾驶航空器飞行活动。” "
        "Item 15: in force from 1 November 2026; the 2018 measures (Hang Zheng Han [2018] No. 75) are repealed. The 55 km radius and the two area names are from item 1 and the official explanation of 2026-07-21."
    ),
    source="https://zfgb.hangzhou.gov.cn/15/107220263/t121220263074/530601.shtml",
    publisher="Hangzhou Municipal People's Government (gazette)",
    via="https://www.hzarchives.org.cn/jspcms/uploads/1/file/public/202608/20260807090619_cj8l5hf285.pdf", source_type="official",
)
add(
    name="China (civil drone real-name registration and activation)",
    id="china-civil-drone-real-name-registration-and-activation",
    kind="jurisdiction", scope="jurisdiction", country="CN", region=None,
    boundary="China", holes=["Hong Kong", "Macau"],
    rules={"drones": "restricted"},
    summary=(
        "The Civil Aviation Administration of China's mandatory national standard on real-name registration and activation of civil unmanned aircraft took effect on 1 May 2026. Newly produced aircraft must meet it from that date: "
        "an aircraft that has not been registered, or whose registration has been cancelled, cannot fly, and owners register under their real name before flying. Aircraft already sold and in use have a 12-month transition; "
        "after it, aircraft that do not meet the registration and activation requirements are not allowed to keep operating. It applies to civil aircraft flying outdoors in mainland China, including toys that are really "
        "drones; it does not apply to self-powered flying toys and model aircraft, or to police, customs and emergency management aircraft. Hong Kong and Macao have their own rules. The text does not mention camera glasses or recording."
    ),
    status="in_force", date="2026-04-21", effective_from="2026-05-01",
    lifecycle_note=(
        "Official text (CAAC interpretation of the standard, 2026-04-21, read 2026-12-11): “对于新生产的民用无人驾驶航空器，自2026年5月1日本标准实施之日起必须满足要求；对于已售在用的存量民用无人驾驶航空器，则留有12个月的过渡期……"
        "过渡期结束后，任何不满足实名登记和激活要求的民用无人驾驶航空器，将不允许继续运行。” Exact end date of the transition is not stated on the page."
    ),
    source="https://www.caac.gov.cn/xxgk/fdzdgknr/zcjd/art/2026/art_912810382.html",
    publisher="Civil Aviation Administration of China (CAAC)", source_type="official",
)
add(
    name="China (airspace over military zones, detention facilities, defence, nuclear and hazardous-storage sites)",
    id="china-airspace-over-military-detention-defence-nuclear-and-hazmat-sites",
    kind="airspace", scope="multi_site", country="CN", region=None,
    geo="China",
    rules={"drones": "restricted"},
    summary=(
        "Article 19 of the Interim Regulations on the Flight Management of Unmanned Aircraft (State Council and Central Military Commission Order 761, in force 1 January 2024) says the airspace above "
        "military restricted zones, military administrative zones, supervised places such as detention facilities and other secret-related units, and a certain range around them, must be designated "
        "controlled airspace; so must the airspace above important defence industry facilities, nuclear facility control areas, and production and storage areas for flammable, explosive and other dangerous goods, "
        "and large storage of combustible materials. Unmanned-aircraft flights in controlled airspace need approval from the air traffic management authority. The exact ranges are set by the air traffic management authorities "
        "and published by city-level governments; this entry has no site list or map."
    ),
    status="in_force", date=None, effective_from="2024-01-01",
    lifecycle_note=(
        "Official text (State Council policy library copy of Order 761, Article 19, read 2026-12-11): “（三）军事禁区、军事管理区、监管场所等涉密单位以及周边一定范围的区域；（四）重要军工设施保护区域、核设施控制区域、易燃易爆等危险品的生产和仓储区域，以及可燃重要物资的大型仓储区域” "
        "and “未经空中交通管理机构批准，不得在管制空域内实施无人驾驶航空器飞行活动。”"
    ),
    source="https://www.gov.cn/zhengce/zhengceku/202306/content_6888800.htm",
    publisher="State Council of China policy library, text of State Council and Central Military Commission Order 761", source_type="official",
)
add(
    name="China (airspace over revolutionary memorial sites and important immovable cultural relics)",
    id="china-airspace-over-revolutionary-memorials-and-immovable-cultural-relics",
    kind="airspace", scope="multi_site", country="CN", region=None,
    geo="China",
    rules={"drones": "restricted"},
    summary=(
        "Article 19(7) of the Interim Regulations on the Flight Management of Unmanned Aircraft (State Council and Central Military Commission Order 761, in force 1 January 2024) says the airspace above important "
        "revolutionary memorial sites and important immovable cultural relics, and a certain range around them, must be designated unmanned-aircraft controlled airspace. Flights in controlled airspace need approval from the air "
        "traffic management authority. The exact ranges are published by city-level governments; this entry has no site list or map. The text does not mention camera glasses or recording."
    ),
    status="in_force", date=None, effective_from="2024-01-01",
    lifecycle_note=(
        "Official text (State Council policy library copy of Order 761, Article 19, read 2026-12-11): “（七）重要革命纪念地、重要不可移动文物以及周边一定范围的区域” and “未经空中交通管理机构批准，不得在管制空域内实施无人驾驶航空器飞行活动。”"
    ),
    source="https://www.gov.cn/zhengce/zhengceku/202306/content_6888800.htm",
    publisher="State Council of China policy library, text of State Council and Central Military Commission Order 761", source_type="official",
)
add(
    name="China (airspace over transport hubs, power, water, ports, expressways and other public infrastructure)",
    id="china-airspace-over-transport-hubs-power-water-ports-and-expressways",
    kind="airspace", scope="multi_site", country="CN", region=None,
    geo="China",
    rules={"drones": "restricted"},
    summary=(
        "Article 19(5) of the Interim Regulations on the Flight Management of Unmanned Aircraft (State Council and Central Military Commission Order 761, in force 1 January 2024) says the airspace above power plants, "
        "substations, fuel and gas stations, water plants, public transport hubs, hydropower and navigation hubs, major water-conservancy facilities, ports, expressways and electrified railway lines, and a certain range around them, "
        "and drinking-water source protection areas, must be designated unmanned-aircraft controlled airspace. Flights in controlled airspace need approval from the air traffic management authority. The exact ranges are published by city-level "
        "governments; this entry has no site list or map. The text does not mention camera glasses or recording."
    ),
    status="in_force", date=None, effective_from="2024-01-01",
    lifecycle_note=(
        "Official text (State Council policy library copy of Order 761, Article 19, read 2026-12-11): “（五）发电厂、变电站、加油（气）站、供水厂、公共交通枢纽、航电枢纽、重大水利设施、港口、高速公路、铁路电气化线路等公共基础设施以及周边一定范围的区域和饮用水水源保护区” "
        "and “未经空中交通管理机构批准，不得在管制空域内实施无人驾驶航空器飞行活动。”"
    ),
    source="https://www.gov.cn/zhengce/zhengceku/202306/content_6888800.htm",
    publisher="State Council of China policy library, text of State Council and Central Military Commission Order 761", source_type="official",
)
add(
    name="China (military restricted zones and military administrative zones: photography and low-flying ban)",
    id="china-military-restricted-zones-photography-and-low-flying-ban",
    kind="military", scope="multi_site", country="CN", region=None,
    geo="China",
    rules={"drones": "prohibited", "recording": "prohibited"},
    summary=(
        "Article 17 of the Military Facilities Protection Law (revised 10 June 2021, in force 1 August 2021) prohibits people other than the zone's managing unit from entering land and water military restricted zones, "
        "prohibits aircraft from flying at low altitude over them, and prohibits photographing, filming, recording sound, surveying, positioning, drawing and describing a military restricted zone, unless the relevant military organ approves. "
        "Article 22 requires approval from the managing unit to enter a military administrative zone or to photograph, film or record it. Using material recorded in a restricted zone also needs military approval. "
        "The law does not list zones or show them on a map; this entry has no site list. Camera glasses are not named; the ban covers any photographing or filming."
    ),
    status="in_force", date="2021-06-10", effective_from="2021-08-01",
    lifecycle_note=(
        "Official text (Military Facilities Protection Law, text on China Military Online, read 2026-12-11), Article 17: “禁止航空器在陆地、水域军事禁区上空进行低空飞行，禁止对军事禁区进行摄影、摄像、录音、勘察、测量、定位、描绘和记述。但是，经有关军事机关批准的除外。” "
        "Article 22: “军事管理区管理单位以外的人员、车辆、船舶等进入军事管理区，或者对军事管理区进行摄影、摄像、录音、勘察、测量、定位、描绘和记述，必须经军事管理区管理单位批准。” Article 72: in force from 1 August 2021."
    ),
    source="https://www.81.cn/yw_208727/10047304.html?big=fan",
    publisher="Standing Committee of the National People's Congress (text on China Military Online)", source_type="official",
)

# ---------------- Mainland China: museums and sites ----------------
add(
    name="National Museum of China (Beijing)",
    id="national-museum-of-china-beijing",
    kind="museum", scope="venue", country="CN", region="Beijing",
    geo="National Museum of China",
    rules={"recording": "restricted"},
    summary=(
        "The museum's civilised-visit notice (21 July 2023) says visitors may not take photos in areas marked as no-photography, and may not use flash, selfie sticks or tripod-type equipment without permission. "
        "Without approval, lectures, performances, interviews, commercial filming, self-media live streaming and recording are not allowed. The museum's exhibit photography notice adds that visitors are welcome to photograph "
        "exhibitions of the museum's own collection without flash, selfie sticks or tripods, and that for temporary exhibitions the exhibition agreement decides whether photos are allowed, with signs at the entrance. "
        "Camera glasses are not mentioned."
    ),
    status="in_force", date="2023-07-21",
    lifecycle_note=(
        "Official text (National Museum of China, civilised visit notice, 2023-07-21, items 7 and 10, read 2026-12-11): “禁止在标有禁拍标识的区域拍照，未经允许禁止使用闪光灯、自拍杆和支架类摄影器材”; "
        "“未经批准，禁止进行讲学、表演、采访、商业性拍摄、自媒体直播、录播等非参观活动”. Exhibit photography notice: “基于中国国家博物馆藏品举办的陈列展览，欢迎观众拍照留念，但请勿使用闪光灯、自拍杆和脚架。”"
    ),
    source="https://www.chnmuseum.cn/gbgg/202307/t20230721_258934.shtml",
    publisher="National Museum of China", via="https://www.chnmuseum.cn/cg/cgxz/zppzxz/", source_type="official",
)
add(
    name="Shanghai Museum",
    id="shanghai-museum",
    kind="museum", scope="venue", country="CN", region="Shanghai",
    geo="Shanghai Museum",
    rules={"recording": "restricted"},
    summary=(
        "The Shanghai Museum's visitor notice (in force since 26 May 2023) says visitors should not use flash, selfie sticks or tripod-type equipment to take photos in the museum. For exhibitions held with other museums "
        "and for the museum shop, where a copyright agreement does not allow photographing exhibits, visitors must follow the warning signs and staff. Personal live streaming or recording is not allowed without permission. "
        "Camera glasses are not mentioned."
    ),
    status="in_force", date="2023-05-26", effective_from="2023-05-26",
    lifecycle_note=(
        "Official text (Shanghai Museum visitor notice, read 2026-12-11), items 7 and 8: “馆内勿使用闪光灯、自拍杆和支架类摄影器材拍照。在我馆与其他博物馆合作举办的展览以及特色商品店，如有版权协议，不允许观众拍照展品的，请注意警示标志并服从展厅工作人员的管理。” "
        "“未经允许，勿在馆内进行个人直播或录播活动。” “本须知自2023年5月26日开始实行。”"
    ),
    source="https://www.shanghaimuseum.net/mu/frontend/pg/service/admission",
    publisher="Shanghai Museum", source_type="official",
)
add(
    name="Capital Museum (Beijing)",
    id="capital-museum-beijing",
    kind="museum", scope="venue", country="CN", region="Beijing",
    geo="Capital Museum Beijing",
    rules={"recording": "restricted"},
    summary=(
        "The Capital Museum's visitor guide says that without the museum's permission visitors should not film or live stream, and should not use flash, tripods, selfie sticks, gimbals or other support-type photographic equipment in the museum. "
        "Taking still photos is not addressed beyond the flash and support-equipment limits. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Capital Museum visit guide, 'Visitor rules' item 8, read 2026-12-11): “未经馆方许可，请勿摄像、直播，请勿在馆内使用闪光灯、三脚架、自拍杆、云台等支架类摄影器材。” "
    ),
    source="https://www.capitalmuseum.org.cn/visit",
    publisher="Capital Museum", source_type="official",
)
add(
    name="Emperor Qinshihuang's Mausoleum Site Museum (Terracotta Army, Xi'an)",
    id="emperor-qinshihuang-s-mausoleum-site-museum-terracotta-army",
    kind="museum", scope="venue", country="CN", region="Shaanxi",
    geo="Qin Shi Huang Mausoleum Lintong",
    rules={"drones": "prohibited"},
    summary=(
        "The museum's ticketing page lists items visitors may not bring in, including aircraft (flying devices) and kites, loudspeakers and video-camera equipment ('摄像设备'), together with knives, flammables, pets and bicycles. "
        "Its luggage-storage notice also says valuables such as drones and phones are not accepted for storage. The page does not describe what photography is allowed inside the pits and galleries, so recording is left unspecified. "
        "Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Emperor Qinshihuang's Mausoleum Site Museum ticketing page, read 2026-12-11): “秦始皇帝陵博物院禁止携带：易燃、易爆物品……飞行器、风筝，扩音器、摄像设备，水枪，平衡车，自行车，滑板车等。” "
        "Left-luggage text: “不予存放……无人机、数码产品……”. The meaning of 摄像设备 (video-camera equipment) is not further explained on the page."
    ),
    source="https://www.bmy.com.cn/jingtai/bmyweb/ticketing.html",
    publisher="Emperor Qinshihuang's Mausoleum Site Museum", source_type="official",
)
add(
    name="Mogao Caves (Dunhuang Academy)",
    id="mogao-caves-dunhuang-academy",
    kind="heritage", scope="venue", country="CN", region="Gansu",
    geo="Mogao Caves, Dunhuang, Gansu",
    rules={"recording": "prohibited", "drones": "prohibited"},
    summary=(
        "The Dunhuang Academy's 2026 opening announcement for the Mogao Caves says photography and filming inside the caves are strictly prohibited, and that visitors must not take luggage, parcels of 20 inches and over, pets or drones into the cave area. "
        "Without permission, banners, selling, leaflets, and self-media live streaming, recording, interviews or performances are not allowed in the caves, cinemas, exhibition halls and visitor routes. "
        "Camera glasses are not mentioned; the ban covers any photography or filming inside the caves."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Dunhuang Academy, 2026 Mogao Caves opening announcement, items 4 and 5, read 2026-12-11): “请勿将行李箱、20寸及以上包裹、宠物、无人机带入窟区。” “严禁在洞窟内摄影摄像、刻划涂写、触摸文物……未经允许，不得在洞窟、影院、展馆及参观通道等开放区域……开展自媒体直播、录播、采访、表演等活动。” "
        "The page date is not shown; the announcement is titled 2026年莫高窟旅游开放公告."
    ),
    source="https://www.dha.ac.cn/info/1020/7498.htm",
    publisher="Dunhuang Academy", source_type="official",
)

# ---------------- Hong Kong ----------------
add(
    name="Hong Kong Palace Museum",
    id="hong-kong-palace-museum",
    kind="museum", scope="venue", country="HK", region=None,
    geo="Hong Kong Palace Museum",
    rules={"recording": "restricted"},
    summary=(
        "The Hong Kong Palace Museum's FAQ says that unless specified otherwise, visitors are welcome to take photos or videos for personal use. Flash photography, selfie sticks, monopods and tripods are prohibited. "
        "Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Hong Kong Palace Museum FAQ, read 2026-12-11): “Unless specified otherwise, you are welcome to take photos or videos for personal use. Flash photography, selfie sticks, monopods and tripods are prohibited.”"),
    source="https://www.hkpm.org.hk/en/faqs", publisher="Hong Kong Palace Museum", source_type="official",
)
add(
    name="Hong Kong Museum of History",
    id="hong-kong-museum-of-history",
    kind="museum", scope="venue", country="HK", region=None,
    geo="Hong Kong Museum of History, Tsim Sha Tsui",
    rules={"recording": "restricted"},
    summary=(
        "The museum's FAQ says photos may be taken inside the exhibition galleries, but not with flash-light or lighting apparatus or tripods. Video and audio recording are strictly prohibited at all museum areas, "
        "and photo-taking may not be allowed in some special exhibitions. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Hong Kong Museum of History FAQ, read 2026-12-11): “You are allowed to take photos inside exhibition galleries. However, please do not use flash-light / lighting apparatus or tripods inside the galleries. "
                    "Video and audio recording are strictly prohibited at all Museum areas. Photo-taking may not be allowed for some special exhibitions.”"),
    source="https://hk.history.museum/en/web/mh/about-us/faq.html", publisher="Hong Kong Museum of History (Leisure and Cultural Services Department)", source_type="official",
)
add(
    name="Hong Kong Heritage Museum",
    id="hong-kong-heritage-museum",
    kind="museum", scope="venue", country="HK", region=None,
    geo="Hong Kong Heritage Museum, Sha Tin",
    rules={"recording": "restricted"},
    summary=(
        "The museum's FAQ says photo-taking is generally allowed in the exhibition galleries and asks visitors to follow the shooting rules of each gallery. Flash-light or lighting apparatus, tripods and selfie sticks are not allowed in the "
        "exhibition galleries. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Hong Kong Heritage Museum FAQ, read 2026-12-11): “Photo-taking is generally allowed in the exhibition galleries. Please follow the shooting rules of each exhibition gallery. To maintain pleasant visiting experience, "
                    "flash-light/ lighting apparatus, tripods or selfie stick are not allowed within the exhibition galleries.”"),
    source="https://www.heritagemuseum.gov.hk/en/others/faqs.html", publisher="Hong Kong Heritage Museum (Leisure and Cultural Services Department)", source_type="official",
)
add(
    name="Hong Kong Museum of Art",
    id="hong-kong-museum-of-art",
    kind="museum", scope="venue", country="HK", region=None,
    geo="Hong Kong Museum of Art, Tsim Sha Tsui",
    rules={"recording": "restricted"},
    summary=(
        "The museum's visiting rules ask visitors not to use flash-light or lighting apparatus or tripods, and to follow the museum's photography and filming regulations. The page does not state what those regulations are. "
        "Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Hong Kong Museum of Art visiting rules, read 2026-12-11): “please do not use flash-light / lighting apparatus or tripods and follow the photography and filming regulations of the museum.”"),
    source="https://hk.art.museum/en/web/ma/visit/visiting-rules.html", publisher="Hong Kong Museum of Art (Leisure and Cultural Services Department)", source_type="official",
)
add(
    name="Hong Kong Correctional Services Museum",
    id="hong-kong-correctional-services-museum",
    kind="museum", scope="venue", country="HK", region=None,
    geo="Hong Kong Correctional Services Museum, Stanley",
    rules={"recording": "restricted"},
    summary=(
        "The museum's visiting rules say that nobody may obstruct others making photo or film shoots, and that flashlights, other lighting devices, selfie sticks and tripods must not be used unless an application has been submitted "
        "and prior permission granted. The museum has security cameras for surveillance and recording. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Hong Kong Correctional Services Museum, Contact Us and Visiting Rules, items 2 and 14, read 2026-12-11): “No person shall obstruct others in making photo/film shoots. Flashlights, other lighting devices, selfie sticks and tripods shall not be used unless an application has been submitted and prior permission granted.”"),
    source="https://www.csd.gov.hk/emuseum/en/contact_us.html", publisher="Correctional Services Department, Hong Kong", source_type="official",
)
add(
    name="Hong Kong Police Museum",
    id="hong-kong-police-museum",
    kind="museum", scope="venue", country="HK", region=None,
    geo="Hong Kong Police Museum",
    rules={"recording": "restricted"},
    summary=(
        "The museum's visiting rules ask visitors not to use flash, other lighting devices, selfie equipment or tripods to protect the exhibits, and to follow the photography rules of each exhibition hall. "
        "The page does not state those hall rules. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Hong Kong Police Force, Police Museum visiting rules, read 2026-12-11): “為保存警隊博物館內的珍貴展品，請勿使用閃光燈、其他發光裝置、自拍器材或腳架，並遵守各展廳的拍攝規則。”"),
    source="https://www.police.gov.hk/museum/tc/rules.html", publisher="Hong Kong Police Force", source_type="official",
)
add(
    name="Hong Kong International Airport (filming and photography authorisation)",
    id="hong-kong-international-airport-filming-and-photography",
    kind="airport", scope="venue", country="HK", region=None,
    geo="Hong Kong International Airport",
    rules={"recording": "restricted"},
    summary=(
        "The Airport Authority Hong Kong's Visits page says activities such as filming or photography are not allowed without proper authorisation from the Airport Authority, and points to its filming and photography section. "
        "That section sets out how to apply, with a shooting plan, equipment list, public liability insurance and fees (for example HK$12,000 for the first four hours inside the passenger terminal). The pages do not describe ordinary passengers taking snapshots, "
        "so that is not stated. Camera glasses are not mentioned. For the airport's drone restrictions, see the Hong Kong airport restricted flying zone entry."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Airport Authority Hong Kong, Visits page, read 2026-12-11): “activities such as filming or photography are not allowed without proper authorisation from the Airport Authority Hong Kong (AA).” "
                    "Filming and photography page (Chinese): applications go to filming@hkairport.com with a shooting plan, equipment list and insurance certificate."),
    source="https://www.hongkongairport.com/en/airport-authority/filming-surveys/visits.page", publisher="Airport Authority Hong Kong",
    via="https://www.hongkongairport.com/tc/airport-authority/filming-surveys/filming-photography.page", source_type="official",
)

# ---------------- Other high-traffic places ----------------
add(
    name="MTA New York (filming, photography and audio recording on MTA property)",
    id="mta-new-york-filming-photography-and-audio-recording",
    kind="venue", scope="multi_site", country="US", region="New York",
    geo="Grand Central Terminal, New York",
    rules={"recording": "restricted"},
    summary=(
        "The MTA says no location agreement, permit or fee is required for filming, photography or audio recording on MTA property (which includes the subway, buses, railroads, Grand Central Terminal and Grand Central Madison) for personal and "
        "non-commercial uses, except for those using ancillary equipment such as lights, reflectors or tripods, or planning operations that may disrupt transit operations or customers. Commercial filming, photography and audio recording "
        "(including sponsored social media content) needs a location agreement or permit, and a fee in some cases. The page does not mention camera glasses."
    ),
    status="in_force", date="2026-12-09",
    lifecycle_note=("Official text (MTA, Filming on MTA property, page dated 2026-12-09, read 2026-12-11): “No location agreement or other permit or fee is required for filming, photography, or audio recording on MTA property for personal and non-commercial uses, "
                    "except for those using ancillary equipment such as lights, reflectors, or tripods or those planning for filming or recording operations that have the potential to disrupt transit operations or MTA customers.”"),
    source="https://www.mta.info/doing-business-with-us/filming", publisher="Metropolitan Transportation Authority (New York)", source_type="official",
)
add(
    name="LEGOLAND Billund",
    id="legoland-billund",
    kind="theme_park", scope="venue", country="DK", region=None,
    geo="LEGOLAND Billund, Denmark",
    rules={"drones": "prohibited"},
    summary=(
        "LEGOLAND Billund's park regulations say it is not permitted to fly any type of drone on or above the park's premises. The park is under video surveillance. The regulations also list drones and other remote-controlled objects "
        "among items that may not be brought into the park. Photography and camera glasses are not addressed in the lines read."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (LEGOLAND Billund, Security and regulations, read 2026-12-11): “It is not permitted to fly any type of drones on or above the LEGOLAND® park's premises.” “LEGOLAND® is under video surveillance.”"),
    source="https://www.legoland.dk/en/security-and-regulations/", publisher="LEGOLAND Billund", source_type="official",
)
add(
    name="LEGOLAND California Resort",
    id="legoland-california-resort",
    kind="theme_park", scope="venue", country="US", region="California",
    geo="LEGOLAND California, Carlsbad",
    rules={"drones": "prohibited"},
    summary=(
        "LEGOLAND California's support page says the use of drones is not allowed anywhere at the resort, including the Park, Water Park, LEGOLAND Hotel and Castle Hotel, because of safety concerns and the proximity to moving rides and vehicles. "
        "Photography and camera glasses are not addressed in that answer."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (LEGOLAND California support centre, read 2026-12-11): “No, the use of drones is not allowed anywhere at LEGOLAND California Resort—including the Park, Water Park, LEGOLAND Hotel, and Castle Hotel—due to safety concerns and the proximity to moving rides and vehicles.”"),
    source="https://california-support.legoland.com/hc/en-us/articles/360001343591-Can-I-use-my-drone-anywhere-at-LEGOLAND-California-Resort-including-the-Park-Water-Park-LEGOLAND-Hotel-and-Castle-Hotel",
    publisher="LEGOLAND California Resort", source_type="official",
)
add(
    name="LEGOLAND Florida Resort",
    id="legoland-florida-resort",
    kind="theme_park", scope="venue", country="US", region="Florida",
    geo="LEGOLAND Florida, Winter Haven",
    rules={"drones": "prohibited"},
    summary=(
        "LEGOLAND Florida's support page says the use of drones is not permitted anywhere at the resort, including LEGOLAND Hotel, Pirate Island Hotel and Beach Retreat, for the safety of guests and because of the close proximity of rides, "
        "attractions and guest areas. Photography and camera glasses are not addressed in that answer."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (LEGOLAND Florida support centre, read 2026-12-11): “No, the use of drones is not permitted anywhere at LEGOLAND Florida Resort, including LEGOLAND Hotel, Pirate Island Hotel, and Beach Retreat.”"),
    source="https://florida-support.legoland.com/hc/en-us/articles/115000557092-Can-I-fly-a-drone-around-LEGOLAND-Florida-Resort-hotels-or-Beach-Retreat",
    publisher="LEGOLAND Florida Resort", source_type="official",
)
add(
    name="Heathrow Airport (drone flight restriction zone)",
    id="heathrow-airport-drone-flight-restriction-zone",
    kind="airport", scope="venue", country="GB", region="England",
    geo="Heathrow Airport, London",
    rules={"drones": "restricted"},
    summary=(
        "Heathrow's drone page says the UK Civil Aviation Authority has designated areas around airports as no-fly zones for drones, and that it is illegal to fly a drone in these areas without permission from the airport and the CAA. "
        "The Flight Restriction Zone is built from the aerodrome traffic zone and the Runway Protection Zones, a rectangle 5 km long and 1 km wide from the end of each runway, up to 2,000 ft above the airfield. "
        "To fly outside the airport, an Off Airfield Drone Permit is applied for through the NATS portal at least 14 days beforehand, and operators must register with the CAA. The registry shows a point only; check the map for the zone. "
        "Camera glasses and recording are not addressed."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Heathrow Airport, Drone operations, read 2026-12-11): “it is illegal to fly a drone in these areas without permission from the airport and the CAA.” “…a rectangular shape that is 5 kilometres long and 1 kilometre wide, starting from the end of each runway.”"),
    source="https://www.heathrow.com/company/local-community/noise/drone-operations", publisher="Heathrow Airport Limited", source_type="official",
)
add(
    name="London Gatwick Airport (5 km drone restricted zone)",
    id="london-gatwick-airport-5-km-drone-restricted-zone",
    kind="airport", scope="venue", country="GB", region="England",
    geo="London Gatwick Airport",
    rules={"drones": "restricted"},
    summary=(
        "Gatwick's drone pages say that permission is needed to fly a drone within the 5 km flight-restricted zone around the airport, applied for from air traffic control and the airfield operations team (drones@gatwickairport.com), "
        "and that flying in the zone without permission could lead to criminal charges. The safety page says it is against the law to fly a drone within 5 km of any UK airport and that operators must register with the CAA; permissions can take up to three working days. "
        "The registry shows a point only; check the map for the zone. Camera glasses and recording are not addressed."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (London Gatwick Airport, Drones | Permits, read 2026-12-11): “You must have permission to fly a drone within the 5km flight-restricted zone. … If you fly a drone in this area without permission, you could face criminal charges.” "
                    "The 'any UK airport' statement is from the airport's drone safety page."),
    source="https://www.gatwickairport.com/business/permits/drones.html", publisher="London Gatwick Airport",
    via="https://www.gatwickairport.com/company/noise-airspace/drone-safety.html", source_type="official",
)
