import random


class ARESMuseDirector:
    # ===== 风格系统 (英文输出) =====
    STYLE_MAP = {
        "中文流行": "modern Mandarin C-pop, emotional pop arrangement, clean commercial production, uplifting melodic structure",
        "华语情歌": "emotional Mandarin pop ballad, warm piano, emotional strings, heartfelt melodic structure",
        "city pop": "glossy electric piano, clean funk guitar, slap bass, analog synth pads, bright live drums, nostalgic urban atmosphere",
        "synth-pop": "shimmering synth arpeggios, punchy electronic drums, sidechained synth pads, glossy pop textures, wide stereo synth layers",
        "neo-soul": "Rhodes electric piano, fretless bass, soulful live drums, warm analog atmosphere, jazzy harmony",
        "R&B": "smooth R&B groove, deep bassline, modern trap-influenced drums, silky vocal atmosphere",
        "流行摇滚": "emotional electric guitars, live drums, powerful chorus dynamics, modern pop rock energy",
        "轻摇滚": "clean electric guitar, uplifting live band feeling, bright rock atmosphere",
        "朋克摇滚": "fast energetic drums, distorted guitars, youthful rebellious energy",
        "电子流行": "electronic pop groove, bright synth textures, modern dance atmosphere",
        "EDM": "festival-style synth leads, powerful electronic drums, energetic drop sections, wide sidechain compression",
        "dance-pop": "danceable groove, commercial pop hooks, bright energetic atmosphere",
        "future bass": "lush synth chords, emotional drops, future bass textures, wide emotional atmosphere",
        "house": "steady four-on-the-floor drums, deep house bassline, club atmosphere",
        "lo-fi": "soft vinyl texture, dusty drum groove, warm nostalgic atmosphere",
        "dream pop": "dreamy ambient textures, soft reverb-heavy guitars, floating emotional atmosphere",
        "indie pop": "indie pop groove, soft analog textures, emotional youthful atmosphere",
        "indie rock": "raw emotional guitars, live indie band energy, cinematic emotional lift",
        "民谣": "acoustic guitar fingerpicking, warm intimate atmosphere, minimal emotional arrangement",
        "民谣流行": "acoustic guitar strumming, soft piano accompaniment, commercial folk-pop production",
        "钢琴抒情": "emotional solo piano, cinematic strings, slow emotional progression",
        "电影配乐": "cinematic orchestration, emotional strings, epic atmosphere",
        "动漫歌曲": "anime-style emotional arrangement, bright melodic hooks, dramatic emotional lift",
        "J-pop": "bright Japanese pop arrangement, anime-inspired energy, catchy melodic phrasing",
        "K-pop": "modern K-pop production, tight dance groove, layered vocal harmonies",
        "trap pop": "808 bass, modern trap hi-hats, dark pop atmosphere",
        "hip-hop": "hip-hop beat groove, deep bass, rhythmic vocal phrasing",
        "爵士流行": "jazzy piano harmony, smooth bass groove, warm lounge atmosphere",
        "funk": "funk guitar rhythm, slap bass groove, energetic live drums",
        "disco": "retro disco groove, dance bassline, bright vintage energy",
        "复古流行": "retro pop production, vintage synth textures, nostalgic atmosphere",
        "80s synthwave": "80s analog synths, retro drum machines, neon cinematic atmosphere",
        "国风流行": "modern Chinese pop fused with traditional instruments, cinematic oriental atmosphere",
        "古风": "traditional Chinese instruments, ancient poetic atmosphere, cinematic emotional flow",
        "史诗音乐": "epic orchestration, massive cinematic drums, huge emotional progression",
        "氛围音乐": "ambient textures, immersive soundscape, slow emotional evolution",
        "治愈系": "warm emotional atmosphere, soft melodic flow, comforting sound textures",
        "夏日流行": "bright summer atmosphere, light upbeat groove, sunny youthful energy",
        "公路音乐": "driving rhythm, wide open atmosphere, freedom and travel feeling",
        "深夜电台": "late-night emotional atmosphere, soft urban textures, intimate storytelling mood",
        "Live Band": "realistic live band performance, natural instrument dynamics, concert-like atmosphere",
    }

    STYLE_CN = {
        "中文流行": "现代华语流行，情感丰富，商业级制作，旋律抓耳",
        "华语情歌": "经典华语抒情，温暖钢琴与弦乐，走心旋律结构",
        "city pop": "都市复古流行，华丽电钢与放克吉他，八十年代都市氛围",
        "synth-pop": "合成器流行，闪烁琶音与强劲电子鼓，光泽感流行音色",
        "neo-soul": "新灵魂乐，罗德电钢与无品贝斯，温暖模拟质感与爵士和声",
        "R&B": "节奏蓝调，顺滑律动与深沉贝斯，现代陷阱鼓点与丝滑人声",
        "流行摇滚": "流行摇滚，情绪化电吉他与真鼓，强劲副歌动态",
        "轻摇滚": "清新轻摇滚，干净电吉他，明朗的乐队氛围",
        "朋克摇滚": "朋克摇滚，快速强劲鼓点与失真吉他，青春反叛能量",
        "电子流行": "电子流行，明亮合成器织体，现代舞曲氛围",
        "EDM": "电子舞曲，音乐节风格合成器主音，强劲段落与宽声场侧链",
        "dance-pop": "舞曲流行，强节奏律动与商业流行钩子，明亮活力氛围",
        "future bass": "未来贝斯，丰满合成器和弦与情感段落，广阔情绪空间",
        "house": "浩室音乐，稳健四四拍鼓点与深沉贝斯，俱乐部氛围",
        "lo-fi": "低保真，柔软黑胶底噪与慵懒鼓点，温暖怀旧氛围",
        "dream pop": "梦幻流行，空灵氛围织体与混响吉他，漂浮情绪质感",
        "indie pop": "独立流行，柔和模拟质感，青春情感氛围",
        "indie rock": "独立摇滚，粗粝情绪吉他与现场乐队能量，电影感情绪升华",
        "民谣": "传统民谣，木吉他指弹，温暖私密氛围，极简情感编排",
        "民谣流行": "民谣流行，木吉他扫弦与柔和钢琴，商业化民谣制作",
        "钢琴抒情": "钢琴抒情，情感独奏钢琴与电影感弦乐，缓慢情绪推进",
        "电影配乐": "电影配乐，管弦乐编排与情感弦乐，宏大史诗氛围",
        "动漫歌曲": "动漫主题曲，明亮旋律钩子，戏剧性情绪升华",
        "J-pop": "日本流行，明亮日系编曲，动漫活力与抓耳旋律",
        "K-pop": "韩国流行，现代韩流制作，精准舞蹈律动与多层和声",
        "trap pop": "陷阱流行，八零八贝斯与现代踩镲，暗黑流行氛围",
        "hip-hop": "嘻哈音乐，经典嘻哈节拍与深沉贝斯，节奏感人声编排",
        "爵士流行": "爵士流行，爵士钢琴和声与顺滑贝斯，温暖酒廊氛围",
        "funk": "放克音乐，放克吉他节奏与击勾贝斯，活力现场鼓点",
        "disco": "迪斯科，复古迪斯科律动与舞蹈贝斯，明亮复古能量",
        "复古流行": "复古流行，复古流行制作与合成器音色，怀旧氛围",
        "80s synthwave": "八十年代合成波，模拟合成器与复古鼓机，霓虹电影感",
        "国风流行": "国风流行，现代流行融合传统民乐，东方电影感氛围",
        "古风": "传统古风，中国古典乐器，古典诗意与电影感情绪流动",
        "史诗音乐": "史诗音乐，宏大管弦乐与震撼电影鼓点，巨大情绪推进",
        "氛围音乐": "氛围音乐，环境音景织体，缓慢情绪演变",
        "治愈系": "治愈系，温暖情感氛围与柔和旋律，抚慰心灵音色",
        "夏日流行": "夏日流行，明亮夏日氛围与轻快律动，阳光青春能量",
        "公路音乐": "公路音乐，行进节奏与开阔氛围，自由旅行感",
        "深夜电台": "深夜电台，深夜情感氛围与柔和都市质感，私密叙事氛围",
        "Live Band": "现场乐队，真实乐队演奏质感，自然乐器动态与演唱会氛围",
    }

    # ===== 人声系统 (英文输出) =====
    VOICE_MAP = {
        "甜美女声": "very sweet youthful female vocal, airy soft tone, bright resonance, smooth melodic flow",
        "温柔女声": "soft emotional female vocal, warm intimate tone, gentle breathy texture",
        "少女感女声": "cute youthful female vocal, playful melodic phrasing, bright youthful energy",
        "空灵女声": "ethereal female vocal, airy floating atmosphere, dreamlike vocal texture",
        "御姐女声": "mature confident female vocal, rich emotional tone, smooth powerful delivery",
        "烟嗓女声": "husky female vocal, smoky emotional texture, deep emotional resonance",
        "成熟情绪女声": "cinematic emotional female vocal, deep expressive delivery, powerful emotional control",
        "爆发力女声": "powerful soaring female vocal, high emotional intensity, dynamic chorus delivery",
        "治愈女声": "warm comforting female vocal, soft emotional texture, gentle healing atmosphere",
        "可爱女声": "cute playful female vocal, bright sweet delivery, energetic youthful phrasing",
        "性感女声": "smooth sensual female vocal, intimate breathy delivery, deep emotional atmosphere",
        "慵懒女声": "lazy soft female vocal, relaxed emotional phrasing, late-night atmosphere",
        "青春男声": "youthful bright male vocal, clean pop delivery, energetic melodic flow",
        "温柔男声": "warm emotional male vocal, smooth intimate delivery, gentle emotional texture",
        "深情男声": "deep emotional male vocal, heartfelt melodic delivery, rich emotional phrasing",
        "低沉男声": "deep resonant male vocal, cinematic low register, powerful emotional tone",
        "烟嗓男声": "husky textured male vocal, raw emotional delivery, gritty emotional atmosphere",
        "少年感男声": "youthful emotional male vocal, clean bright tone, anime-like emotional energy",
        "摇滚男声": "powerful rock male vocal, raw energetic delivery, live performance intensity",
        "R&B男声": "smooth R&B male vocal, silky melismatic phrasing, modern emotional groove",
        "情绪爆发男声": "intense emotional male vocal, powerful sustained notes, dramatic emotional climax",
        "男女合唱": "male and female duet, layered harmonies, emotional vocal chemistry",
        "青春情侣对唱": "young romantic duet vocals, sweet emotional chemistry, bright emotional interaction",
        "情绪对唱": "dramatic emotional duet, powerful vocal interaction, cinematic emotional layering",
        "多人和声": "layered choir harmonies, wide vocal stack, epic emotional atmosphere",
    }

    VOICE_CN = {
        "甜美女声": "甜美少女音，空气感轻柔，明亮共鸣",
        "温柔女声": "温柔知性女声，温暖亲密，气息细腻",
        "少女感女声": "俏皮元气女声，活泼咬字，青春明亮",
        "空灵女声": "飘逸空灵女声，悬浮氛围，梦境质感",
        "御姐女声": "成熟自信女声，饱满情感，沉稳有力",
        "烟嗓女声": "磁性沙哑女声，颗粒质感，深沉情绪",
        "成熟情绪女声": "影视级情绪女声，深度表达，控制力强",
        "爆发力女声": "高亢穿透女声，强烈张力，动态副歌",
        "治愈女声": "温暖抚慰女声，柔和质地，疗愈氛围",
        "可爱女声": "甜美俏皮女声，明亮轻快，活力咬字",
        "性感女声": "丝滑性感女声，亲密气息，深邃氛围",
        "慵懒女声": "松弛慵懒女声，随性咬字，深夜氛围",
        "青春男声": "阳光少年音，干净明亮，活力旋律",
        "温柔男声": "温暖陪伴男声，柔和亲密，细腻质感",
        "深情男声": "醇厚深情男声，走心叙事，丰富层次",
        "低沉男声": "低沉磁性男声，电影级低频，厚重情绪",
        "烟嗓男声": "粗粝质感男声，原始情绪，颗粒氛围",
        "少年感男声": "清澈少年音，干净透亮，动漫青春感",
        "摇滚男声": "力量摇滚男声，粗犷爆发，现场张力",
        "R&B男声": "丝滑转音男声，现代律动，节奏蓝调质感",
        "情绪爆发男声": "撕裂高亢男声，持续高音，戏剧高潮",
        "男女合唱": "男女双声部，和声交织，情感呼应",
        "青春情侣对唱": "年轻男女对唱，甜蜜互动，明亮氛围",
        "情绪对唱": "戏剧张力对唱，力量交锋，影视层级",
        "多人和声": "多层合唱堆叠，宽广声场，史诗氛围",
    }

    # ===== 抽象声纹预设 (无真人姓名，英文输出) =====
    VOCAL_PRESET_MAP = {
        "慵懒律动流行男声": "relaxed R&B phrasing, cool rhythmic male pop vocal, laid-back enunciation, hip-hop infused pop flow",
        "醇厚叙事男中音": "rich emotional baritone, warm storytelling male vocal, textured resonance, soulful grounded delivery, strong dynamic control",
        "戏剧抒情男中音": "elegant vibrato, rich theatrical male vocal, powerful resonance, sophisticated pop ballad delivery, smooth crooning technique",
        "明亮技巧型男高音": "bright high-pitched tenor, technical precision, silky smooth vocal texture, emotional pop intensity, clear resonance, agile melisma",
        "空灵高音男声": "ethereal high male register, crystal clear tone, wide vocal range, delicate emotional flow, neutral beauty, operatic crossover color",
        "极简都市男中音": "magnetic relaxed baritone, minimalist urban pop phrasing, distinctive rhythmic groove, laid-back male vocal texture, indie-pop sensibility",
        "戏剧悲情男声": "heavy emotional vibrato, deep sorrowful male vocal, dramatic ballad delivery, high emotional intensity, theatrical phrasing",
        "真诚民谣叙事男声": "sincere storytelling baritone, warm textured male vocal, low-key melodic phrasing, folk-pop influence, intimate delivery, raw authenticity",
        "力量高音男声": "powerful high-pitched male vocal, bright resonance, dynamic pop-rock energy, clean strong high notes, athletic vocal technique",
        "戏剧实验男高音": "theatrical high-pitched male vocal, high-energy rock resonance, expressive phrasing, dramatic vocal dynamics, experimental avant-pop style",
        "沙哑摇滚男声": "raspy rock male vocal, powerful grit, anthemic emotional delivery, stadium rock energy, intense lyrical tone",
        "温暖哲思民谣男声": "warm folk-rock male vocal, relaxed reflective delivery, clean acoustic texture, mellow resonant timbre",
        "空灵冷感女声": "ethereal female vocal, airy translucent tone, cool phrasing, dreamlike indie-pop atmosphere, elegant restrained delivery",
        "力量沙哑女声": "powerful husky female vocal, resonant soulful delivery, Mandarin pop ballad strength, deep emotional texture, commanding presence",
        "Diva型力量女声": "soulful powerful female vocal, rich resonance, high-energy diva-style delivery, dynamic pop-rock intensity, wide expressive range",
        "明亮清脆流行女声": "bright textured female vocal, clean energetic pop phrasing, crisp melodic delivery, youthful sharp resonance, indie-pop authenticity",
        "慵懒都市爵士女声": "sensual husky female vocal, lazy storytelling style, sophisticated urban pop phrasing, intimate textured delivery, jazz-inflected tone",
        "爆发高音女声": "explosive high-pitched female vocal, powerful modern resonance, rhythmic pop-soul delivery, wide range control, agile belting technique",
        "影视OST女声": "emotional cinematic female vocal, smooth textured resonance, elegant melodic flow, dramatic ballad delivery, soundtrack-ready clarity",
        "舞曲能量女声": "energetic dance-pop female vocal, bright rhythmic phrasing, modern commercial pop production, crisp clean delivery, precise vocal control",
        "清冷文艺女声": "cool ethereal female vocal, clean melodic phrasing, artistic indie-pop vibe, sophisticated airy texture, introspective emotional depth",
        "低磁R&B女声": "low-pitched magnetic female vocal, R&B-inflected phrasing, soulful rhythmic delivery, cool urban pop texture, confident presence",
        "甜美抒情女高音": "silky sweet soprano, crystal clear diction, gentle vibrato, romantic phrasing, elegant Mandarin pop delivery, soft emotional resonance",
        "激情摇滚男高音": "passionate rock tenor, raw emotional grit, anthemic vocal power, heartfelt storytelling, Cantonese-flavored rock energy",
        "民谣人文男中音": "poetic baritone, folk-rock narrative delivery, warm acoustic texture, introspective lyrical tone, Mandarin folk sensibility",
        "对话式叙事男中音": "warm conversational baritone, intimate storytelling delivery, folk-pop authenticity, mature emotional resonance, minimalist acoustic arrangement",
        "浪漫抒情男高音": "emotional tenor, soaring melodic phrasing, romantic ballad mastery, clear resonant tone, Mandarin pop sensitivity",
        "清澈传统男高音": "crystal clear tenor, elegant traditional phrasing, smooth operatic technique, refined classical-pop fusion",
        "醇厚女低音": "rich contralto, velvety warm texture, sophisticated jazz-pop delivery, intimate late-night atmosphere, elegant emotional depth",
        "灵魂力量女声": "powerful soulful female vocal, dynamic rock-pop intensity, raw emotional expression, commanding stage presence",
        "全能律动男高音": "versatile tenor, R&B-inflected phrasing, technical vocal agility, modern pop-rock fusion, polished bilingual-ready delivery",
        "丝滑R&B男高音": "smooth R&B tenor, soulful melismatic runs, sophisticated harmonic sense, laid-back groove delivery",
        "雌雄质感男中音": "androgynous elegant baritone, theatrical emotional delivery, dreamy romantic texture, sophisticated ballad phrasing",
        "戏剧女低音": "powerful husky contralto, dramatic theatrical delivery, versatile genre range, commanding stage presence",
        "明亮活力男高音": "bright energetic tenor, upbeat romantic delivery, polished vocal technique, timeless pop-rock energy",
        "精致都市女声": "sophisticated versatile female vocal, jazz-inflected phrasing, dynamic emotional range, urban R&B sensibility, elegant expression",
        "温暖亲密女声": "warm intimate female vocal, gentle storytelling phrasing, folk-pop authenticity, soft emotional resonance, everyday warmth",
        "甜美抒情女声": "sweet emotional female vocal, clear melodic delivery, romantic ballad mastery, gentle vibrato, youthful Mandarin pop sensitivity",
        "戏剧美声流行男高音": "powerful dramatic tenor, operatic pop technique, soaring high notes, emotional ballad mastery, stadium-ready vocal presence",
        "高原音色力量女声": "rich powerful contralto, high-plateau tonal color in folk fusion, emotional depth, commanding resonant presence",
        "诗意独立男高音": "ethereal high-pitched male vocal, poetic delicate phrasing, indie-folk sensibility, emotional vulnerability, artistic indie style",
        "清澈叙事民谣女声": "clear emotional female vocal, folk-pop storytelling, intimate acoustic texture, gentle dynamic control, sincere youthful expression",
        "爵士灵魂女声": "powerful soulful female vocal, jazz-R&B fusion technique, agile belting runs, dynamic emotional expression, modern Mandarin soul",
        "青春抒情男高音": "emotional tenor, romantic ballad mastery, clear melodic phrasing, youthful Mandarin pop sensitivity, heartfelt storytelling delivery",
        "都市灵魂沙哑女声": "soulful husky female vocal, jazz-pop phrasing, intimate emotional delivery, sophisticated urban texture, artistic R&B sensibility",
        "独立摇滚男女声交织": "indie rock ensemble vocal blend, raw emotional male-female interplay, alternative pop energy, cinematic emotional lift",
        "现代灵魂R&B女声": "silky smooth R&B female vocal, agile melismatic runs, modern soulful phrasing, youthful emotional depth, contemporary Mandarin R&B",
        "爵士都市男中音": "jazzy baritone, sophisticated harmonic phrasing, urban R&B sensibility, intimate late-night atmosphere, artistic jazz-pop",
        "未来空灵实验女声": "futuristic ethereal female vocal, experimental electronic phrasing, avant-garde pop sensibility, multilingual-ready delivery, cyber-pop innovation",
        "美声跨界高音女声": "explosive high-pitched female vocal, operatic-pop crossover technique, massive vocal range, dramatic emotional intensity, athletic vocal control",
    }

    VOCAL_PRESET_CN = {
        "慵懒律动流行男声": "慵懒节奏蓝调咬字，律动型酷感流行男声",
        "醇厚叙事男中音": "醇厚情感男中音，温暖叙事，扎实共鸣",
        "戏剧抒情男中音": "优雅颤音，戏剧化抒情男声，流行叙事感",
        "明亮技巧型男高音": "明亮高音男声，技术精准，丝滑转音",
        "空灵高音男声": "空灵高音男声，清澈通透，宽音域与跨界色彩",
        "极简都市男中音": "磁性松弛男中音，极简都市流行，独特律动",
        "戏剧悲情男声": "厚重情感颤音，悲伤叙事男声，戏剧化表达",
        "真诚民谣叙事男声": "真诚叙事男中音，温暖质感，民谣流行底色",
        "力量高音男声": "力量高音男声，明亮共鸣，流行摇滚能量",
        "戏剧实验男高音": "戏剧化高音男声，高能摇滚质感，实验先锋",
        "沙哑摇滚男声": "沙哑摇滚男声，高亢粗粝，体育场史诗感",
        "温暖哲思民谣男声": "温暖民谣摇滚男声，松弛哲思感，自然共鸣",
        "空灵冷感女声": "空灵冷感女声，轻盈透明，文艺慵懒气质",
        "力量沙哑女声": "力量沙哑女声，深情爆发，华语流行大动态",
        "Diva型力量女声": "灵魂力量女声，宽广音域，天后级动态",
        "明亮清脆流行女声": "明亮清脆质感女声，利落流行咬字，青春锐利",
        "慵懒都市爵士女声": "性感沙哑女声，慵懒叙事，都市爵士质感",
        "爆发高音女声": "爆发高音女声，现代共鸣，节奏灵魂转音控制",
        "影视OST女声": "影视情感女声，丝滑共鸣，原声带级清澈",
        "舞曲能量女声": "能量舞曲女声，明亮节奏咬字，商业精准",
        "清冷文艺女声": "清冷空灵女声，干净旋律，独立文艺气质",
        "低磁R&B女声": "低磁性感女声，节奏蓝调律动，酷感都市流行",
        "甜美抒情女高音": "丝绸甜美女高音，清晰咬字，浪漫抒情",
        "激情摇滚男高音": "激情摇滚男高音，原始力量，粤语区摇滚能量",
        "民谣人文男中音": "诗意男中音，民谣叙事，人文底色",
        "对话式叙事男中音": "温暖对话男中音，亲密叙事，极简真挚",
        "浪漫抒情男高音": "情感男高音，高亢旋律线，浪漫抒情敏感度",
        "清澈传统男高音": "清澈男高音，优雅传统咬字，美声流行融合",
        "醇厚女低音": "醇厚女低音，天鹅绒质感，深夜爵士氛围",
        "灵魂力量女声": "力量灵魂女声，动态摇滚流行，高能量表达",
        "全能律动男高音": "全能男高音，节奏蓝调律动，双语友好，制作感强",
        "丝滑R&B男高音": "丝滑节奏蓝调男声，灵魂转音，现代律动",
        "雌雄质感男中音": "中性优雅男中音，戏剧情感，浪漫叙事",
        "戏剧女低音": "力量沙哑女低音，戏剧张力，舞台感强",
        "明亮活力男高音": "明亮活力男高音，浪漫轻快，流行摇滚",
        "精致都市女声": "精致多变女声，爵士律动，都市节奏蓝调气质",
        "温暖亲密女声": "温暖亲密女声，轻柔叙事，日常共鸣",
        "甜美抒情女声": "甜美情感女声，清晰旋律，抒情流行",
        "戏剧美声流行男高音": "力量戏剧男高音，美声流行融合，高音穿透",
        "高原音色力量女声": "醇厚力量女低音，高原民歌音色融合，震撼共鸣",
        "诗意独立男高音": "空灵高音男声，诗意咬字，独立文艺",
        "清澈叙事民谣女声": "清澈情感女声，民谣叙事，真挚青春",
        "爵士灵魂女声": "灵魂力量女声，爵士节奏蓝调融合，转音爆发",
        "青春抒情男高音": "情感男高音，抒情旋律，青春走心",
        "都市灵魂沙哑女声": "灵魂沙哑女声，爵士流行，都市亲密",
        "独立摇滚男女声交织": "独立摇滚男女声交织，台式独立气质",
        "现代灵魂R&B女声": "丝滑节奏蓝调女声，现代转音，年轻灵魂深度",
        "爵士都市男中音": "爵士男中音，精致和声咬字，深夜都市感",
        "未来空灵实验女声": "未来空灵女声，实验电子，赛博流行",
        "美声跨界高音女声": "爆发高音女声，美声跨界，动态控制极强",
    }

    # ===== 氛围关键词 =====
    ATMOSPHERE_MAP = {
        "霓虹灯": "neon lights, urban nightlife, cyberpunk aesthetic",
        "雨夜": "rainy night, melancholic atmosphere, wet streets reflection",
        "电影感": "cinematic quality, dramatic lighting, visual storytelling",
        "星空": "starry sky, cosmic atmosphere, dreamy celestial",
        "海边": "ocean waves, seaside breeze, coastal romantic",
        "森林": "forest ambiance, natural soundscape, organic textures",
        "城市夜景": "city nightscape, urban glow, metropolitan vibe",
        "日落": "sunset glow, golden hour, warm fading light",
        "清晨": "early morning, fresh dawn, peaceful awakening",
        "雪景": "snowy landscape, winter silence, crystalline atmosphere",
        "咖啡馆": "cozy cafe, warm intimate space, acoustic ambiance",
        "酒吧": "dimly lit bar, lounge atmosphere, smoky jazz club",
        "校园": "campus life, youthful nostalgia, academic atmosphere",
        "公路": "open road, highway driving, freedom journey",
        "卧室": "bedroom intimacy, personal space, late night solitude",
        "天台": "rooftop view, urban panorama, elevated perspective",
        "地铁": "subway underground, urban transit, metropolitan flow",
        "雨天": "rainy day, gentle precipitation, reflective mood",
        "夏日": "summer heat, sunny days, vibrant youthful energy",
        "冬季": "winter cold, seasonal melancholy, cozy warmth contrast",
        "复古": "vintage aesthetic, retro vibe, nostalgic texture",
        "未来": "futuristic soundscape, sci-fi atmosphere, technological edge",
        "赛博朋克": "cyberpunk dystopia, neon noir, high-tech low-life",
        "东方韵味": "oriental mystique, Asian aesthetics, traditional fusion",
        "欧式古典": "European classical, baroque elegance, aristocratic atmosphere",
    }

    ATMOSPHERE_CN = {
        "霓虹灯": "霓虹灯光，都市夜生活，赛博美学",
        "雨夜": "雨夜氛围，忧郁情绪，湿街倒影",
        "电影感": "电影质感，戏剧性光影，视觉叙事",
        "星空": "璀璨星空，宇宙氛围，梦幻天体",
        "海边": "海浪声声，海风轻拂，海岸浪漫",
        "森林": "森林氛围，自然音景，有机质感",
        "城市夜景": "城市夜景，都市光辉，大都会气息",
        "日落": "日落余晖，黄金时刻，温暖暮光",
        "清晨": "清晨曙光，新鲜黎明，平和苏醒",
        "雪景": "雪景风光，冬日寂静，晶莹剔透",
        "咖啡馆": "温馨咖啡馆，亲密空间，原声氛围",
        "酒吧": "昏暗酒吧，酒廊氛围，烟雾爵士",
        "校园": "校园生活，青春怀旧，学术气息",
        "公路": "开阔公路，高速驾驶，自由旅程",
        "卧室": "卧室私密，个人空间，深夜独处",
        "天台": "天台视野，都市全景，高处俯瞰视角",
        "地铁": "地铁地下，都市交通，都会流动",
        "雨天": "雨天氛围，轻柔降水，沉思情绪",
        "夏日": "夏日炎热，晴朗日子，活力青春",
        "冬季": "冬日寒冷，季节忧郁，温馨对比",
        "复古": "复古美学，怀旧气息，年代质感",
        "未来": "未来音景，科幻氛围，科技边缘",
        "赛博朋克": "赛博朋克反乌托邦，霓虹黑色，高科技低生活",
        "东方韵味": "东方神秘，亚洲美学，传统融合",
        "欧式古典": "欧洲古典，巴洛克优雅，贵族氛围",
    }

    # ===== 节奏 =====
    TEMPO_MAP = {
        "慢歌 (60-80 BPM)": "slow tempo ballad, 60-80 BPM, emotional breathing space, deliberate pacing",
        "中慢速 (80-100 BPM)": "moderate slow tempo, 80-100 BPM, relaxed groove, comfortable flow",
        "中速 (100-120 BPM)": "mid-tempo, 100-120 BPM, balanced rhythm, versatile pop standard",
        "中快速 (120-140 BPM)": "moderate fast tempo, 120-140 BPM, energetic drive, danceable pulse",
        "快歌 (140-160 BPM)": "fast tempo, 140-160 BPM, high energy, driving rhythm",
        "极快 (160+ BPM)": "very fast tempo, 160+ BPM, intense energy, rapid fire delivery",
        "抒情慢板": "lyrical slow ballad, expressive phrasing, emotional depth, spacious arrangement, rubato flexibility",
        "律动中板": "groovy mid-tempo, rhythmic pocket, syncopated feel, head-nodding beat, laid-back swing",
        "舞曲节奏": "dance floor tempo, four-on-the-floor kick, club-ready energy, steady 128 BPM pulse, electronic drive",
        "自由节奏 (Rubato)": "rubato free tempo, expressive timing flexibility, artistic interpretation, no strict metronome, classical freedom",
    }

    TEMPO_CN = {
        "慢歌 (60-80 BPM)": "抒情慢歌，情感呼吸空间，从容推进",
        "中慢速 (80-100 BPM)": "中慢速节奏，松弛律动，舒适流畅",
        "中速 (100-120 BPM)": "标准中速，平衡节奏，流行通用",
        "中快速 (120-140 BPM)": "中快速节奏，能量驱动，可舞性强",
        "快歌 (140-160 BPM)": "快速节奏，高能量，强劲推进",
        "极快 (160+ BPM)": "极速节奏，强烈能量，快速说唱",
        "抒情慢板": "抒情慢板，富有表现力的咬字，情感深度",
        "律动中板": "律动中板，节奏口袋，切分感觉",
        "舞曲节奏": "舞曲节奏，四四拍，俱乐部能量",
        "自由节奏 (Rubato)": "自由节奏，富有表现力的时值，艺术诠释",
    }

    # ===== 情绪 (英文写入提示词；中文仅作 UI) =====
    EMOTION_MAP = {
        "浪漫": "romantic tender atmosphere, soft longing, intimate emotional warmth",
        "治愈": "healing soothing comfort, gentle reassurance, emotional restoration",
        "伤感": "melancholic sorrow, delicate sadness, wistful emotional weight",
        "失恋": "heartbreak aftermath, emotional void, post-romantic grief",
        "暗恋": "secret yearning, unspoken crush tension, quiet anticipation",
        "遗憾": "regret and what-if nostalgia, bittersweet acceptance",
        "青春": "youthful vitality, bright coming-of-age energy, innocent optimism",
        "热血": "passionate fighting spirit, uplifting anthemic drive, motivational intensity",
        "希望": "hopeful dawn, resilient optimism, light after darkness",
        "梦幻": "dreamlike surreal softness, hazy imagination, otherworldly glow",
        "温暖": "cozy emotional warmth, human kindness, gentle closeness",
        "孤独": "solitary introspection, isolating stillness, quiet alienation",
        "自由": "liberated open-air freedom, unrestrained wanderlust, expansive release",
        "深夜感": "deep night intimacy, nocturnal solitude, after-hours stillness",
        "都市感": "metropolitan pulse, urban neon rhythm, city-life textures",
        "电影感": "cinematic widescreen drama, score-like emotional arcs",
        "夏日感": "blazing sun nostalgia, heat-haze joy, seasonal lightness",
        "怀旧": "nostalgic sepia-toned memory, retro sentimental longing",
        "复古": "vintage throwback groove, analog-era charm, period flair",
        "轻松": "breezy lighthearted ease, stress-free levity, playful nonchalance",
        "慵懒": "lazy slow-burn ease, late-afternoon torpor, velvet relaxation",
        "性感": "sensual slow-burn intimacy, smoldering allure, velvet darkness",
        "神秘": "mysterious veiled enigma, occult undertones, shadowy intrigue",
        "史诗感": "mythic grandeur, heroic scale, monumental emotional sweep",
        "孤独旅行": "lonesome journey motif, highway solitude, meditative motion",
        "情绪释放": "cathartic emotional release, breakthrough climax, therapeutic outpour",
        "成长感": "coming-of-age transformation, maturation arc, reflective self-discovery",
        "氛围感": "mood-first atmospheric wash, texture-over-lyrics emphasis",
        "甜蜜恋爱": "sugary romantic chemistry, playful infatuation, honeymoon glow",
        "心碎": "shattered love anguish, raw emotional fracture, desolate ache",
        "压抑": "claustrophobic tension, restrained angst, heavy emotional pressure",
        "思念": "longing ache of distance, memory-haunted tenderness",
        "告别": "farewell closure motifs, final chapter acceptance, bittersweet parting",
        "雨夜感": "rainy-night melancholy, wet-street reflection blues",
        "星空感": "cosmic awe and wonder, stellar vastness, ethereal night-sky hush",
        "未来感": "forward-looking sci-fi optimism, sleek tomorrow energy",
        "赛博朋克": "neon-drenched cyber-dystopian futurism, digital-noir edge",
        "动漫感": "anime OST emotional surge, dramatic dynamic jumps, vivid melodic color",
        "二次元": "otaku-culture melodic brightness, chiptune-tinted playfulness, hyper-emotional cadence",
        "高级感": "luxe refined minimalism, upscale restraint, polished sophistication",
    }

    EMOTION_CN = {
        "浪漫": "浪漫温柔，私密暖意",
        "治愈": "治愈抚慰，柔和安心",
        "伤感": "伤感忧郁，细腻哀愁",
        "失恋": "失恋心碎，情感空洞",
        "暗恋": "暗恋悸动，欲言又止",
        "遗憾": "遗憾回首，苦乐参半的释然",
        "青春": "青春活力，成长明亮",
        "热血": "热血激昂，励志战歌感",
        "希望": "希望曙光，坚韧乐观",
        "梦幻": "梦幻朦胧，超现实柔光",
        "温暖": "温暖亲密，人间善意",
        "孤独": "孤独内省，寂静疏离",
        "自由": "自由开阔，无拘漂泊感",
        "深夜感": "深夜私密，午夜独处",
        "都市感": "都市脉搏，霓虹节奏",
        "电影感": "电影宽幅，配乐级情绪弧线",
        "夏日感": "夏日骄阳，季节轻快",
        "怀旧": "怀旧褪色，复古思念",
        "复古": "复古年代，模拟质感",
        "轻松": "轻松俏皮，无压明快",
        "慵懒": "慵懒松弛，午后倦怠",
        "性感": "性感暧昧，丝绒暗涌",
        "神秘": "神秘莫测，暗影悬疑感",
        "史诗感": "史诗宏大，英雄尺度",
        "孤独旅行": "孤独旅途，公路冥想",
        "情绪释放": "情绪宣泄，突破高潮",
        "成长感": "成长蜕变，自省弧光",
        "氛围感": "氛围优先，织体重于歌词",
        "甜蜜恋爱": "甜蜜恋爱，俏皮热恋",
        "心碎": "心碎撕裂，荒芜痛楚",
        "压抑": "压抑窒息，沉重焦虑",
        "思念": "思念牵挂，回忆萦绕",
        "告别": "告别收束，苦乐参半的离别",
        "雨夜感": "雨夜忧郁，湿街倒影",
        "星空感": "星空浩瀚，宇宙敬畏",
        "未来感": "未来科幻，冷冽明日感",
        "赛博朋克": "赛博霓虹，数字黑色",
        "动漫感": "动漫配乐感，戏剧跳跃",
        "二次元": "二次元明亮，芯片音色俏皮",
        "高级感": "高级克制，奢华极简",
    }

    BASE_NEGATIVE = (
        "low quality audio, distorted mix, clipping, harsh digital noise, muddy low end, "
        "phase cancellation, robotic autotune artifacts, unwanted long silence, "
        "off-key vocals, amateur bedroom recording, watermarked samples"
    )

    # 与当前情绪相对的常见「不想要」元素（逗号分隔短语）
    EMOTION_NEGATIVE = {
        "浪漫": "metal screaming, chaotic noise wall, aggressive industrial slam",
        "治愈": "harsh distortion, panic-inducing intensity, grim death metal",
        "伤感": "cheerful polka, carnival fanfare, silly cartoon sfx",
        "失恋": "wedding march joy, naive bubblegum cheer, triumphant fanfare",
        "暗恋": "overt sexual explicitness, vulgar crass lyrics, shock humor",
        "遗憾": "triumphant victory anthem only, pure euphoria with no nuance",
        "青春": "funeral dirge only, nihilistic noise, ultra-slow doom",
        "热血": "sleepy lullaby only, whisper-only mix, extreme minimalism",
        "希望": "total hopeless void, nihilistic drone only",
        "梦幻": "brutalist concrete noise, dry sterile office ambience",
        "温暖": "ice-cold sterile void, hostile atonal cluster",
        "孤独": "crowded party chatter foreground, pep rally crowd",
        "自由": "claustrophobic tunnel reverb only, panic breathing loop",
        "深夜感": "midday picnic brightness, cartoon slapstick sfx",
        "都市感": "rural farm animal sfx, medieval lute solo only",
        "电影感": "cheap phone mic vlog, meme soundboard drops",
        "夏日感": "blizzard howling only, frozen tundra drones",
        "怀旧": "hyper-modern sterile glitch only, soulless edm cliché",
        "复古": "ultra futuristic glassy digital only, AI slop aesthetic",
        "轻松": "oppressive funeral march, relentless blast beats",
        "慵懒": "hyper-speed gabber only, frantic double-kick metal",
        "性感": "children choir lead, nursery rhyme simplicity",
        "神秘": "on-the-nose explanatory narrator, corny jump scare stinger",
        "史诗感": "tiny toy piano only, thin phone speaker mono",
        "孤独旅行": "crowded stadium chant, pep band parade",
        "情绪释放": "emotionally flat muzak, elevator hold music",
        "成长感": "infantile novelty song, joke parody only",
        "氛围感": "shouty rap battle only, harsh yelling foreground",
        "甜蜜恋爱": "bitter breakup screamo, toxic argument samples",
        "心碎": "forced comedy whistle, sitcom laugh track",
        "压抑": "pure sugar-pop euphoria only, relentless major-key cheer",
        "思念": "cold robotic detachment, emotionless speak-sing only",
        "告别": "nonstop party drop, confetti cannon sfx loop",
        "雨夜感": "desert dry heat ambience, harsh midday sun sfx",
        "星空感": "underground bunker claustrophobia, sewer drip only",
        "未来感": "solely baroque harpsichord, pre-industrial folk only",
        "赛博朋克": "acoustic campfire kumbaya only, purely pastoral",
        "动漫感": "dry corporate stock music, soulless hold music",
        "二次元": "grimdark horror only, ultra-realistic war documentary sfx",
        "高级感": "cheap meme bass, distorted meme drops, clown horn",
    }

    OUTPUT_FORMATS = ("多行带标签", "单行紧凑", "纯描述无标签")

    PRESET_NONE = "无 (使用下方人声类型)"

    @classmethod
    def _opt_combo(cls, keys, cn_map, tooltip):
        opts = [cls._display(k, cn_map[k]) for k in keys]
        return (opts, {"tooltip": tooltip})

    @staticmethod
    def _display(key, cn_line):
        return f"{key} | {cn_line}"

    @classmethod
    def INPUT_TYPES(cls):
        style_keys = list(cls.STYLE_MAP.keys())
        voice_keys = list(cls.VOICE_MAP.keys())
        preset_keys = list(cls.VOCAL_PRESET_MAP.keys())
        atmosphere_keys = list(cls.ATMOSPHERE_MAP.keys())
        tempo_keys = list(cls.TEMPO_MAP.keys())
        emotion_keys = list(cls.EMOTION_MAP.keys())

        tt_style = "主体编曲与制作方向；写入提示词的为右侧英文描述。"
        tt_lang = "目标演唱语言或双语习惯；影响英文语言标签段落。"
        tt_preset = "抽象声线预设。选「无」时改用下方「人声类型」。"
        tt_voice = "通用人声气质；仅在声纹预设为「无」时写入提示词。"
        tt_emotion = "主导情绪；输出为英文描述供模型理解。"
        tt_format = "多行带标签便于阅读；单行紧凑适合字符上限；纯描述无标签去掉方括号。"
        tt_random = "开启后每次执行忽略当前下拉选择，在各项内随机组合（仍尊重保留中文叙事与自定义补充）。"
        tt_keep_cn = "开启时在提示词中保留中文主题与剧情；关闭时改为英文抽象语境，避免中文叙事直接进入英文模型。"
        tt_theme = "一句话概括歌曲主题，可为中文。"
        tt_plot = "简单剧情或画面，多行合并为一行写入提示词（保留中文叙事开启时）。"
        tt_tempo = "速度与律动描述，英文写入提示词。"
        tt_atmo = "场景氛围，英文写入提示词。"
        tt_chorus = "强化副歌动态与情绪高潮相关英文描述。"
        tt_commercial = "强化商业级制作与母带相关英文描述。"
        tt_real_vox = "强化真实人声质感与录音室品质相关英文描述。"
        tt_extra = (
            "附加在提示词末尾的任意短语。第二个输出「负面提示词」为自动生成，无需在此填写。"
        )

        return {
            "required": {
                "歌曲风格": cls._opt_combo(style_keys, cls.STYLE_CN, tt_style),
                "歌曲语言": (
                    ["中文", "英文", "日文", "韩文", "中英混合", "日英混合", "韩英混合"],
                    {"tooltip": tt_lang},
                ),
                "声纹预设": (
                    [cls.PRESET_NONE] + [cls._display(k, cls.VOCAL_PRESET_CN[k]) for k in preset_keys],
                    {"tooltip": tt_preset},
                ),
                "人声类型": cls._opt_combo(voice_keys, cls.VOICE_CN, tt_voice),
                "歌曲情绪": cls._opt_combo(emotion_keys, cls.EMOTION_CN, tt_emotion),
                "输出格式": (list(cls.OUTPUT_FORMATS), {"default": cls.OUTPUT_FORMATS[0], "tooltip": tt_format}),
                "随机灵感": ("BOOLEAN", {"default": False, "tooltip": tt_random}),
                "保留中文叙事": ("BOOLEAN", {"default": True, "tooltip": tt_keep_cn}),
                "歌曲主题": ("STRING", {"multiline": False, "default": "城市夜晚的爱情", "tooltip": tt_theme}),
                "简单剧情": ("STRING", {"multiline": True, "default": "两个人在城市中慢慢走散", "tooltip": tt_plot}),
                "歌曲节奏": cls._opt_combo(tempo_keys, cls.TEMPO_CN, tt_tempo),
                "氛围关键词": cls._opt_combo(atmosphere_keys, cls.ATMOSPHERE_CN, tt_atmo),
                "强调副歌": ("BOOLEAN", {"default": True, "tooltip": tt_chorus}),
                "强调商业感": ("BOOLEAN", {"default": True, "tooltip": tt_commercial}),
                "强调真实人声": ("BOOLEAN", {"default": True, "tooltip": tt_real_vox}),
            },
            "optional": {
                "自定义补充": ("STRING", {"multiline": True, "default": "", "tooltip": tt_extra}),
            },
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("提示词", "负面提示词")
    FUNCTION = "generate_prompt"
    CATEGORY = "ARES/MuseDirector"

    @staticmethod
    def _extract_key(raw_val):
        return raw_val.split(" | ")[0] if " | " in raw_val else raw_val

    @classmethod
    def _randomize_inputs(cls, vals):
        """vals: dict of current widget strings; overwritten in place for random picks."""
        style_k = random.choice(list(cls.STYLE_MAP.keys()))
        vals["歌曲风格"] = cls._display(style_k, cls.STYLE_CN[style_k])
        vals["歌曲语言"] = random.choice(
            ["中文", "英文", "日文", "韩文", "中英混合", "日英混合", "韩英混合"]
        )
        # 声纹：含「无」与全部预设
        if random.random() < 0.25:
            vals["声纹预设"] = cls.PRESET_NONE
        else:
            pk = random.choice(list(cls.VOCAL_PRESET_MAP.keys()))
            vals["声纹预设"] = cls._display(pk, cls.VOCAL_PRESET_CN[pk])
        vk = random.choice(list(cls.VOICE_MAP.keys()))
        vals["人声类型"] = cls._display(vk, cls.VOICE_CN[vk])
        ek = random.choice(list(cls.EMOTION_MAP.keys()))
        vals["歌曲情绪"] = cls._display(ek, cls.EMOTION_CN[ek])
        tk = random.choice(list(cls.TEMPO_MAP.keys()))
        vals["歌曲节奏"] = cls._display(tk, cls.TEMPO_CN[tk])
        ak = random.choice(list(cls.ATMOSPHERE_MAP.keys()))
        vals["氛围关键词"] = cls._display(ak, cls.ATMOSPHERE_CN[ak])
        vals["输出格式"] = random.choice(list(cls.OUTPUT_FORMATS))
        vals["强调副歌"] = random.choice((True, False))
        vals["强调商业感"] = random.choice((True, False))
        vals["强调真实人声"] = random.choice((True, False))

    @classmethod
    def _build_negative(cls, emotion_key):
        extra = cls.EMOTION_NEGATIVE.get(emotion_key, "generic cliché stock music, soulless corporate muzak")
        return f"{cls.BASE_NEGATIVE}, {extra}"

    @classmethod
    def _format_blocks(cls, blocks, fmt):
        """blocks: list of (tag, english_content) 其中 tag 可为 None 表示仅拼接内容"""
        if fmt == "多行带标签":
            lines = []
            for tag, content in blocks:
                if tag and content:
                    lines.append(f"[{tag}: {content}]")
                elif content:
                    lines.append(content)
            return "\n".join(lines).strip()
        if fmt == "单行紧凑":
            parts = []
            for tag, content in blocks:
                if not content:
                    continue
                parts.append(f"{tag}: {content}" if tag else content)
            return " | ".join(parts).strip()
        # 纯描述无标签
        pieces = []
        for _, content in blocks:
            if content:
                pieces.append(content)
        return ", ".join(pieces).strip()

    def generate_prompt(
        self,
        歌曲风格,
        歌曲语言,
        声纹预设,
        人声类型,
        歌曲情绪,
        输出格式,
        随机灵感,
        保留中文叙事,
        歌曲主题,
        简单剧情,
        歌曲节奏,
        氛围关键词,
        强调副歌,
        强调商业感,
        强调真实人声,
        自定义补充="",
    ):
        vals = {
            "歌曲风格": 歌曲风格,
            "歌曲语言": 歌曲语言,
            "声纹预设": 声纹预设,
            "人声类型": 人声类型,
            "歌曲情绪": 歌曲情绪,
            "输出格式": 输出格式,
            "强调副歌": 强调副歌,
            "强调商业感": 强调商业感,
            "强调真实人声": 强调真实人声,
            "歌曲节奏": 歌曲节奏,
            "氛围关键词": 氛围关键词,
        }
        if 随机灵感:
            self._randomize_inputs(vals)
            歌曲风格 = vals["歌曲风格"]
            歌曲语言 = vals["歌曲语言"]
            声纹预设 = vals["声纹预设"]
            人声类型 = vals["人声类型"]
            歌曲情绪 = vals["歌曲情绪"]
            输出格式 = vals["输出格式"]
            强调副歌 = vals["强调副歌"]
            强调商业感 = vals["强调商业感"]
            强调真实人声 = vals["强调真实人声"]
            歌曲节奏 = vals["歌曲节奏"]
            氛围关键词 = vals["氛围关键词"]

        if 自定义补充 is None:
            自定义补充 = ""

        s_style = self._extract_key(歌曲风格)
        s_preset = self._extract_key(声纹预设)
        s_voice = self._extract_key(人声类型)
        s_emotion = self._extract_key(歌曲情绪)
        s_tempo = self._extract_key(歌曲节奏)
        s_atmosphere = self._extract_key(氛围关键词)

        style_desc = self.STYLE_MAP.get(s_style, "")
        emotion_en = self.EMOTION_MAP.get(s_emotion, "")
        tempo_desc = self.TEMPO_MAP.get(s_tempo, "")
        atmosphere_desc = self.ATMOSPHERE_MAP.get(s_atmosphere, "")

        if s_preset != self.PRESET_NONE:
            vocal_line = self.VOCAL_PRESET_MAP.get(s_preset, "")
            vocal_tag = "Vocal Style"
        else:
            vocal_line = self.VOICE_MAP.get(s_voice, "")
            vocal_tag = "Vocal"

        lang_tags = {
            "中文": "Mandarin Chinese vocal, natural pronunciation",
            "英文": "English pop vocal, expressive delivery",
            "日文": "Japanese melodic phrasing, anime emotional style",
            "韩文": "rhythmic K-pop phrasing, modern vocal production",
            "中英混合": "Mandarin and English mixed, bilingual phrasing",
            "日英混合": "Japanese and English mixed, bilingual transition",
            "韩英混合": "Korean and English mixed, K-pop bilingual style",
        }
        lang_desc = lang_tags.get(歌曲语言, "")

        boosts = []
        if 强调副歌:
            boosts.append("dynamic chorus lift, emotional climax")
        if 强调商业感:
            boosts.append("commercial production, professional mastering")
        if 强调真实人声:
            boosts.append("realistic human vocal texture, studio quality")
        prod = ", ".join(boosts) if boosts else ""

        plot_one_line = 简单剧情.replace("\n", " ").strip()
        if 保留中文叙事:
            ctx = f"{歌曲主题} - {plot_one_line}"
        else:
            ctx = (
                "abstract emotional arc only, evocative sonic imagery, "
                "no literal narrative tied to specific real-world entities or celebrity names"
            )

        blocks = [
            ("Style", style_desc),
            (vocal_tag, vocal_line),
            ("Language", lang_desc),
            ("Tempo", tempo_desc),
            ("Emotion", emotion_en),
            ("Context", ctx),
            ("Atmosphere", atmosphere_desc),
        ]
        if prod:
            blocks.append(("Production", prod))
        blocks.append(("Final", "high fidelity, detailed modern arrangement"))

        positive = self._format_blocks(blocks, 输出格式)
        if (自定义补充 or "").strip():
            positive = f"{positive}\n\n{自定义补充.strip()}".strip()

        negative = self._build_negative(s_emotion)
        return (positive, negative)


NODE_CLASS_MAPPINGS = {
    "ARES_MuseDirector": ARESMuseDirector,
    "ARES_ACE_Step_Music_Director": ARESMuseDirector,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "ARES_MuseDirector": "ARES MuseDirector 音乐导演",
    "ARES_ACE_Step_Music_Director": "ARES MuseDirector 音乐导演 (旧节点ID·兼容)",
}
