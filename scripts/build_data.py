# -*- coding: utf-8 -*-
"""构建设计史论知识库的真实来源、知识元与关系数据。

数据来源：WorkBuddy 资料库中已实际上传的文件 + 课程考核说明 + 公开网络参考。
所有条目均可回溯到 sources.json 中的 source_id，不虚构 PDF 全文内容。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)


def lib(node_id):
    return f"https://www.workbuddy.cn/space/d/{node_id}"


sources = []


def add_source(sid, stype, title, author="", year="", node_id="", url="", note=""):
    sources.append({
        "id": sid,
        "type": stype,
        "title": title,
        "author": author,
        "year": year,
        "library_url": lib(node_id) if node_id else "",
        "url": url,
        "note": note,
    })


# 已实际上传的 19 篇论文（作者/年份来自首页可提取文本；扫描件标为待补充）
papers = [
    ("p01", "文化创意视角下传统工艺美术开发创新路径研究", "石行毅", "2026", "MR0ns4gABi7m2GSmfNsRdP"),
    ("p02", "作为一种“消遣艺术”的工艺美术之美——威廉·莫里斯工艺美术思想研究", "姚唯一、刘旭光", "待补充", "5fAKSTapK8CJRiPifO6WdV"),
    ("p03", "黎族妇女服饰及工艺", "待补充", "待补充", "s5QyRyKdCui6fI7uMLTxIs"),
    ("p04", "美的历程：从机织专业到工艺美术刍议——陈之佛先生对美的探求", "陈之佛", "待补充", "dKBSHE7zkFv8Vm0uKhMT8F"),
    ("p05", "重构差异化EMI专业课堂教学新生态——以“产业用纺织品”全英文课程为例", "李庭晓等", "2026", "FXQpXgU2JDI8O7tqhO685k"),
    ("p06", "工艺美术运动中装饰纹样在现代设计中的应用研究", "刘华彬", "待补充", "BbkovyIoZcKachg2fvsUn9"),
    ("p07", "工艺美术运动对当代平面设计发展的影响及启示——基于唯物辩证视角分析", "雷子熠", "待补充", "zcLihXIC40CszKC4KvOsmB"),
    ("p08", "工艺美术运动中工匠精神的启示", "孙彦德", "待补充", "xYueGdxgZJYxsjIDVi0YBO"),
    ("p09", "工艺美术运动背景下的产品设计发展", "那苏敖日格勒", "2023", "2xMCu1qBkDHe1qw1PpiN21"),
    ("p10", "威廉·莫里斯“艺术社会主义”美学思想研究", "马爽", "待补充", "ebpl688crvtKZKaTXdNXpL"),
    ("p11", "威廉·莫里斯设计思想研究", "滕晓铂", "2008", "7v8Oen4FkNZlPt0l5opUfd"),
    ("p12", "威廉·莫里斯图案在现代家用纺织品设计中的应用研究", "郝嘉婧", "待补充", "Runad5sP9RozkqnKrIroc0"),
    ("p13", "纺织纹样设计的传统与创新", "待补充", "待补充", "raMDRyyxm6nidXWqcczSIk"),
    ("p14", "英美“艺术与手工艺运动”的当代思考", "刘须明", "待补充", "qHKnmXQffLErSliQkvHKLK"),
    ("p15", "20世纪早期英国艺术与手工艺运动对中国的传播与影响", "郑立君", "2012", "oQkb3vpx0TQtsVHAPzJXDw"),
    ("p16", "论英国工艺美术运动中艺术教育观的变迁", "孙晓斌", "待补充", "1RKzJWKUKVVME61sz5T6eE"),
    ("p17", "多元融合视域下中国工艺美术史课程的教学创新与文化延续研究", "待补充", "待补充", "LkxvShQYoZOrdBmF6QJzgX"),
    ("p18", "日常生活审美体系建构——从威廉·莫里斯谈起", "白雪花、杨金才", "2026", "rM2EYUHahRDDbfErFePzeh"),
    ("p19", "数智化时代设计的人文与建构：基于威廉·莫里斯的设计反思", "待补充", "2025", "W1ej05q5DDZJPJTrF7WFW8"),
]
for sid, title, author, year, nid in papers:
    note = "扫描件/加密 PDF，文本提取失败；题录字段依据文件名保留，未可靠核实的部分标为待补充" if sid in {"p03", "p04", "p06", "p10", "p12", "p13"} else ""
    add_source(sid, "paper", title, author, year, nid, note=note)

# 已实际上传的《世界设计史 II》21 个章节 PDF
chapters = [
    ("c00", "导论"), ("c01", "目录"), ("c20", "第20章 苏联"), ("c21", "第21章 魏玛德国"),
    ("c22", "第22章 法国"), ("c23", "第23章 英国"), ("c24", "第24章 西欧与南欧"),
    ("c25", "第25章 中欧和东欧"), ("c26", "第26章 斯堪的纳维亚"),
    ("c27", "第27章 意大利、德国、苏联和葡萄牙"), ("c28", "第28章 美国"),
    ("c29", "第29章 拉丁美洲：古巴、墨西哥和巴西"), ("c30", "第30章 拉丁美洲：智利、阿根廷"),
    ("c31", "第31章 英联邦国家：加拿大、澳大利亚和新西兰"), ("c32", "第32章 近东及中东地区"),
    ("c33", "第33章 非洲"), ("c34", "第34章 亚洲：印度、缅甸及其他地区"),
    ("c35", "第35章 亚洲：中国和暹罗"), ("c36", "第36章 亚洲：日本"), ("c37", "第37章 二战时期"),
    ("c99", "参考文献"),
]
chapter_nodes = {
    "c00": "cgtmLl7yh2Ou3GQr9eMtse", "c01": "FLZoHmgDLGsWloqrpXOczZ",
    "c20": "FMIlzleXTDxj00fxEt4W7I", "c21": "4hfncCCorwK9MvzaD7VWAO",
    "c22": "yIgkAsjICXR1IM5vUruDqR", "c23": "Gb5DYmmeHM3vu8FkUMAsYD",
    "c24": "mLdFrqs9fw5vlXRctv5scG", "c25": "uxIqc0OUzJTlnj5JcYL5W2",
    "c26": "WamKHbnsw7S8bSm9GpJwDx", "c27": "GKKQVhq4RXWA5mXoZbrVSk",
    "c28": "z6YaEAk0cgnF8zOTqmkiD5", "c29": "N0DhzcpjqFL2Dbm4B5hGBb",
    "c30": "5Br4ebvbQiCXDlRrSpz05g", "c31": "jie4WliPX9zjGFTg7abaiT",
    "c32": "2U3OJrcYLHgqH7PtrhKVnG", "c33": "n6LQRM1y5DSDnpUcvSGDFm",
    "c34": "KFl58cfxAJFgbUeidaszj9", "c35": "abDwCfIU9udTNdfgoLURN6",
    "c36": "PJFhokCjjUhSOW819lgK0r", "c37": "RsfxhBzSnxTB0Z5OVE8uM0",
    "c99": "AMmrTto0KpYbcp8p15kz9C",
}
for sid, title in chapters:
    add_source(sid, "chapter", title, "《世界设计史 II》", "", chapter_nodes[sid],
               note="世界设计史II_章节切分目录，PDF 全文存放于资料库")

# 2 张 Europeana 图像著录
add_source("i01", "image", "威廉·莫里斯肖像与《Meister der Farbe》1909年第6卷第5期",
           "Europeana 藏", "1909", url="https://workbuddy-space-static.codebuddy.work/image/sPSMYO5QvhZpYCFGV61Eve.jpeg",
           note="图像著录来自 Europeana 条目，本地 1000×1273")
add_source("i02", "image", "The Arts and Crafts Exhibition 文献页面",
           "Bernard H. Newdigate / Europeana 藏", "", url="https://workbuddy-space-static.codebuddy.work/image/t1w6Zhv18gQUqgt8fino8D.jpeg",
           note="图像著录来自 Europeana 条目，本地 1000×1256")

# 课程要求文档
add_source("d01", "course", "《设计史论》课程考核说明", "课程组", "2026",
           note="任务一报告 4 模块要求、评分标准与学术诚信红线")

# 公开网络参考（Swiss Style 系统参照；只用于方法与版式参照，不冒充馆藏文献）
web_refs = [
    ("w01", "Swiss International Style", "https://kennethreitz.org/knowledge/typography/history/swiss-international-style"),
    ("w02", "瑞士风格", "https://aglaia.design/styles/swiss-style"),
    ("w03", "Swiss International Style: What It Is and How to Use It", "https://designbycurio.com/learn/swiss-international"),
    ("w04", "swiss-style-theme", "https://github.com/rampstackco/swiss-style-theme/"),
    ("w05", "danielpradilla-swiss-style", "https://github.com/danielpradilla/danielpradilla-swiss-style/"),
    ("w06", "极光：构建企业大模型知识库 / GPTBots 知识图谱升级", "https://jiguang.cn/tips/1847"),
]
for sid, title, url in web_refs:
    add_source(sid, "web", title, "公开网络资料", "", url=url,
               note="系统参照资料，不计入设计史论核心文献")

# 用户提供的系统建设资料：方法参照，不计入设计史论核心文献
method_docs = [
    ("m01", "知识蒸馏系统搭建手册", "用户提供的 Markdown 手册", "2026",
     "七步搭建、六工作区、九层流程、15 类、44 谓词、证据 9 列、五层发现与质量门禁"),
    ("m02", "knowledge-distillation-workflow（COPYS 复刻包）", "工作流复刻包", "2026",
     "18 Skills / 41 脚本 / 39 测试文件；隔离测试 250 项通过；候选账本与类型化写回"),
    ("m03", "知识元分析：INFO-KU / PNP-KU", "字段与写作规范包", "2026-11-03",
     "8 类示范；原库 1,665 条知识元、491 字段路径/400 顶层字段名，仅供字段设计参照"),
    ("m04", "风格克隆系统解析（SC-IMG）", "冯白帆", "2026-10",
     "四证记录、六环节工作流、五总控十三分系统、合适性先于相似性"),
    ("m05", "AURORA 极光·智能决策工作台 V3 流光增强", "本地 HTML 演示", "2026",
     "可拖拽路由图、确定性回放、案例 A/B 与 0.85 示例门槛；演示数据无模型连接"),
]
for sid, title, author, year, note in method_docs:
    add_source(sid, "method-doc", title, author, year, note=note)

# 知识元：以“可独立著录、可回溯到来源的史论实体/命题”为切分粒度
elements = []


def add_e(eid, label, etype, definition, srcs, confidence="high"):
    elements.append({
        "id": eid, "label": label, "type": etype,
        "definition": definition,
        "source_ids": srcs.split(),
        "confidence": confidence,
        "verification": "人工核对题名/著录与公开摘要后纳入",
    })


add_e("e01", "威廉·莫里斯", "person", "英国设计思想家，工艺美术运动核心人物；本库围绕其设计思想、艺术社会主义与当代转化形成主轴。", "p02 p10 p11 p12 p18 p19 i01")
add_e("e02", "工艺美术运动", "movement", "19 世纪英国以手工艺复兴与设计改革为核心的运动，本库最主要的研究对象。", "p01 p06 p07 p08 p09 p14 p16 i02")
add_e("e03", "艺术与手工艺运动", "movement", "Arts and Crafts Movement 的英美学界称谓，与 e02 存在术语同一性与语境差异，需消歧。", "p14 p15 p19")
add_e("e04", "工匠精神", "concept", "从工艺美术运动伦理中提炼出的职业伦理命题。", "p08")
add_e("e05", "装饰纹样", "concept", "工艺美术运动中连接图案、生产与现代设计的形式语言。", "p06 p13")
add_e("e06", "艺术社会主义", "concept", "莫里斯美学思想中的社会批判维度。", "p10")
add_e("e07", "设计思想", "concept", "关于设计目的、方法与社会功能的观念集合。", "p02 p11 p19")
add_e("e08", "日常生活审美", "concept", "以莫里斯为起点的日常生活美学体系建构命题。", "p18")
add_e("e09", "数智化设计", "concept", "以数字与智能技术为条件的设计人文反思语境。", "p19")
add_e("e10", "纺织纹样", "concept", "图案设计与纺织生产的交叉对象。", "p12 p13")
add_e("e11", "家用纺织品设计", "concept", "莫里斯图案当代应用的具体场域。", "p12")
add_e("e12", "平面设计", "concept", "工艺美术运动影响延伸至现代视觉传达的领域。", "p07")
add_e("e13", "产品设计", "concept", "工艺美术运动背景下的产品设计发展议题。", "p09")
add_e("e14", "艺术教育", "concept", "工艺美术运动中艺术教育观念的变迁及课程延续。", "p16 p17")
add_e("e15", "EMI 教学", "method", "以“产业用纺织品”全英文课程为例的专业课堂教学改革方法。", "p05")
add_e("e16", "课程教学改革", "concept", "专业课程与史论课程的教学创新命题。", "p05 p17")
add_e("e17", "文化延续", "concept", "中国工艺美术史课程中的文化传承目标。", "p17")
add_e("e18", "传播与影响", "concept", "英国艺术与手工艺运动向中国传播的历史过程。", "p15")
add_e("e19", "唯物辩证视角", "method", "分析运动影响当代平面设计的辩证法框架。", "p07")
add_e("e20", "传统与创新", "concept", "纹样设计与工艺美术开发的核心张力。", "p01 p13")
add_e("e21", "民族服饰工艺", "concept", "黎族妇女服饰及工艺的个案对象。", "p03")
add_e("e22", "陈之佛", "person", "中国工艺美术教育与“美的探求”个案人物。", "p04")
add_e("e23", "石行毅", "person", "《文化创意视角下传统工艺美术开发创新路径研究》作者。", "p01")
add_e("e24", "姚唯一", "person", "莫里斯工艺美术思想研究作者之一。", "p02")
add_e("e25", "刘旭光", "person", "莫里斯工艺美术思想研究作者之一。", "p02")
add_e("e26", "刘华彬", "person", "装饰纹样应用研究作者。", "p06")
add_e("e27", "雷子熠", "person", "平面设计影响研究作者。", "p07")
add_e("e28", "孙彦德", "person", "工匠精神启示研究作者。", "p08")
add_e("e29", "那苏敖日格勒", "person", "产品设计发展研究作者。", "p09")
add_e("e30", "马爽", "person", "莫里斯艺术社会主义美学思想研究作者。", "p10")
add_e("e31", "滕晓铂", "person", "莫里斯设计思想研究作者。", "p11")
add_e("e32", "郝嘉婧", "person", "莫里斯图案在家用纺织品应用研究作者。", "p12")
add_e("e33", "刘须明", "person", "英美艺术与手工艺运动当代思考作者。", "p14")
add_e("e34", "郑立君", "person", "传播与影响研究作者。", "p15")
add_e("e35", "孙晓斌", "person", "艺术教育观变迁研究作者。", "p16")
add_e("e36", "白雪花", "person", "日常生活审美体系建构作者之一。", "p18")
add_e("e37", "杨金才", "person", "日常生活审美体系建构作者之一。", "p18")
add_e("e38", "李庭晓", "person", "EMI 课堂教学研究作者之一。", "p05")
add_e("e39", "《Meister der Farbe》1909年第6卷第5期", "work", "Europeana 图像著录中的期刊文献，含莫里斯肖像。", "i01")
add_e("e40", "The Arts and Crafts Exhibition", "work", "Europeana 图像著录中的展览文献。", "i02")
add_e("e41", "魏玛德国", "context", "《世界设计史 II》第21章，现代设计制度转型的关键语境。", "c21")
add_e("e42", "苏联设计", "context", "《世界设计史 II》第20章，社会主义语境下的设计史个案。", "c20")
add_e("e43", "法国设计", "context", "《世界设计史 II》第22章。", "c22")
add_e("e44", "英国设计", "context", "《世界设计史 II》第23章，工艺美术运动的历史语境。", "c23")
add_e("e45", "美国设计", "context", "《世界设计史 II》第28章。", "c28")
add_e("e46", "斯堪的纳维亚设计", "context", "《世界设计史 II》第26章。", "c26")
add_e("e47", "日本设计", "context", "《世界设计史 II》第36章。", "c36")
add_e("e48", "中国设计", "context", "《世界设计史 II》第35章，与传播研究形成互证。", "c35")
add_e("e49", "二战时期设计", "context", "《世界设计史 II》第37章，时段边界参照。", "c37")
add_e("e50", "瑞士国际主义风格", "movement", "以网格、无衬线字体与客观传播为核心的国际排版风格，作为系统版式参照。", "w01 w02 w03")
add_e("e51", "网格系统", "concept", "瑞士风格的组织方法，本系统将字段与关系映射到可见网格。", "w01 w02 w03 w04")
add_e("e52", "Helvetica", "work", "1957 年问世的瑞士无衬线字体，新字体排印的代表。", "w01 w02 w03")
add_e("e53", "约瑟夫·米勒-布罗克曼", "person", "苏黎世设计师、《网格系统》作者，瑞士风格关键人物。", "w01 w02 w03")
add_e("e54", "阿明·霍夫曼", "person", "巴塞尔设计学院教育家，瑞士风格教学代表。", "w02 w03")
add_e("e55", "埃米尔·鲁德", "person", "巴塞尔排版教育家，《Typographie》作者。", "w02 w03")
add_e("e56", "马克斯·比尔", "person", "包豪斯出身、乌尔姆设计学院首任院长，连接两代现代主义。", "w02 w03")
add_e("e57", "乌尔姆设计学院", "institution", "1953 年成立，继承并改造包豪斯教育大纲。", "w03")
add_e("e58", "巴塞尔设计学院", "institution", "霍夫曼与鲁德任教、形成瑞士排版教学的机构。", "w02 w03")
add_e("e59", "《新平面设计》杂志", "work", "1958—1965 年三语杂志，国际传播瑞士方法。", "w01 w02 w03")
add_e("e60", "《网格系统》", "work", "米勒-布罗克曼 1981 年出版的方法手册。", "w01 w02 w03")
add_e("e61", "包豪斯", "movement", "现代主义设计教育源头，经比尔传入瑞士与乌尔姆。", "w02 w03")
add_e("e62", "物质文化研究", "method", "课程论题一提示的设计史多元方法论之一。", "d01")
add_e("e63", "社会史", "method", "课程论题一提示的设计史多元方法论之一。", "d01")
add_e("e64", "技术决定论", "method", "课程论题一提示的设计史多元方法论之一。", "d01")
add_e("e65", "多元方法论", "method", "跨越“大师与名作”的设计史书写路径。", "d01")

# 系统方法知识元：来自用户提供的蒸馏手册、工作流复刻包、极光工作台与风格克隆资料
add_e("e66", "知识蒸馏系统", "method", "把来源读成可追溯知识卡、以关系聚成主题的人机协同系统；本项目的建库方法底座。", "m01 m02")
add_e("e67", "七步建系统", "method", "先定分类、字段、关系、证据、工作流、发现、门禁，再写脚本与数据；后一步依赖前一步。", "m01")
add_e("e68", "九层流程", "method", "来源→转写→提炼→证据→判读→状态→关系→结构→呈现；每层有明确的人/脚本边界。", "m01")
add_e("e69", "十五类知识元", "method", "人物、家族、机构、政治主体、文明、文化、地点、建筑、作品、出版物、档案、术语、观念、事件、工序；按知识种类而非对象属性分类。", "m01 m03")
add_e("e70", "准入四问", "method", "断言问、端点问、区分问、角色问；结论为 admit / pending / reject，pending 不建卡。", "m01")
add_e("e71", "元数据14项", "method", "标题、英文名、类型、来源、创建、更新、别名、子类、状态、争议、派生证据状态、派生置信度、外部链接、所在地。", "m01")
add_e("e72", "证据9列", "method", "evidence_id 至 accessed_date 的九列证据表；原书逐字引文必填，claim_scope 五级且不越级。", "m01")
add_e("e73", "状态派生", "method", "逐陈述→字段→整卡取最低；unverified / source_backed / partially_verified / externally_verified 由证据计算而非手填。", "m01")
add_e("e74", "受控谓词44", "method", "44 个正向谓词，domain/range 强制；禁止 related_to、associated_with 等泛关联。", "m01")
add_e("e75", "候选账本", "method", "来源内、库内、图谱、外部研究与输出回写先入候选，统一 candidate→applied 等九种状态，不直接等同正式 KU。", "m02")
add_e("e76", "三条工作循环", "method", "生产、成长、治理三条循环；由对象状态触发路由，不按固定线性阶段推进。", "m02")
add_e("e77", "类型化写回", "method", "验证、来源、KU、claim、relation、theme、hierarchy 各有权威入口，不建立自动决定语义的通用 writer。", "m02")
add_e("e78", "人机分工铁律", "method", "Agent 做语义，脚本做机械；脚本不判类型、不判关系方向、不判知识结构。", "m01 m02")
add_e("e79", "极光工作台", "method", "本地演示的智能决策工作台：路由图、运行日志与统计、节点详情；案例 B 在人工审核前保持等待，不自动发布。", "m05 w06")
add_e("e80", "路由图交互", "method", "拖动画布平移、滚轮缩放、Shift 框选、单击详情、时间轴确定性回放、Ctrl/⌘K 快速定位。", "m05")
add_e("e81", "风格克隆系统 SC-IMG", "method", "从参考中提取有识别作用的视觉关系，编码为可解释规则并在新主题中可控转译；合适性先于相似性。", "m04")
add_e("e82", "四证记录", "method", "来源、AI 参与、人工决策、核验与责任四项随交付归档，缺一不可，用于可追溯与责任清晰。", "m04")
add_e("e83", "五总控十三分系统", "method", "美学定位、视觉形式、绘画表现、内容生成、视觉控制共十三模块；按任务启用而非机械填满。", "m04")
add_e("e84", "五层知识发现", "method", "KU→Topic→Theme→Dimension→Domain；攒够 20 个 KU 触发增量发现，多对多网状而非预设树。", "m01")
add_e("e85", "人工核验门禁", "method", "机械通过不等于语义成立；partial / unsupported 单独报告，不删陈述换取门禁变绿。", "m01 d01")

# 关系：type 采用老师给出的类别为主，另设必要的 belongs_to / applies
relations = []


def R(rtype, s, t, evidence):
    relations.append({"type": rtype, "source": s, "target": t, "evidence": evidence})


R("belongs_to", "e02", "e44", "工艺美术运动发生于英国，章节 c23 提供时段语境")
R("belongs_to", "e03", "e02", "同一运动的中英文称谓差异，需实体消歧")
R("proposes", "e11", "e01", "莫里斯图案在现代家用纺织品中的应用研究")
R("proposes", "e06", "e01", "艺术社会主义美学思想研究")
R("proposes", "e07", "e01", "莫里斯设计思想研究")
R("proposes", "e08", "e01", "日常生活审美体系建构从莫里斯谈起")
R("proposes", "e04", "e02", "工艺美术运动中工匠精神的启示")
R("proposes", "e05", "e02", "装饰纹样在运动与现代设计之间")
R("proposes", "e13", "e02", "工艺美术运动背景下的产品设计发展")
R("proposes", "e12", "e02", "运动对当代平面设计发展的影响")
R("proposes", "e14", "e02", "英国工艺美术运动中艺术教育观的变迁")
R("proposes", "e20", "e01", "传统与创新命题在文化创意开发路径中")
R("proposes", "e21", "e20", "黎族服饰工艺作为传统工艺个案")
R("influences", "e01", "e04", "莫里斯思想为工匠精神提供伦理资源")
R("influences", "e01", "e05", "莫里斯图案实践影响装饰纹样研究")
R("influences", "e01", "e11", "莫里斯图案转化为家用纺织品设计")
R("influences", "e01", "e08", "莫里斯美学进入日常生活审美建构")
R("influences", "e02", "e12", "工艺美术运动影响当代平面设计")
R("influences", "e02", "e13", "工艺美术运动影响产品设计发展")
R("influences", "e02", "e14", "运动推动艺术教育观变迁")
R("influences", "e02", "e20", "运动激活传统与创新的持续张力")
R("influences", "e03", "e18", "英国运动向中国传播与影响")
R("influences", "e03", "e33", "英美运动触发当代思考")
R("influences", "e01", "e19", "以唯物辩证视角重估运动影响")
R("influences", "e01", "e09", "数智化时代对莫里斯设计思想作当代反思")
R("disseminates", "e03", "e48", "20 世纪早期向中国的传播")
R("disseminates", "e02", "e45", "英美运动影响跨大西洋语境")
R("evolves_to", "e02", "e05", "运动形式语言转化为装饰纹样研究")
R("evolves_to", "e05", "e10", "装饰纹样研究延伸至纺织纹样")
R("evolves_to", "e10", "e11", "纺织纹样转化为家用纺织品设计")
R("evolves_to", "e14", "e16", "艺术教育观变迁进入课程教学改革")
R("evolves_to", "e16", "e17", "课程改革承接文化延续目标")
R("evolves_to", "e15", "e16", "EMI 教学属于专业课堂教学改革")
R("evolves_to", "e19", "e12", "辩证视角转化为平面设计分析方法")
R("critiques", "e19", "e02", "对运动影响进行辩证分析而非单纯礼赞")
R("critiques", "e09", "e01", "数智化语境对莫里斯思想作当代反思")
R("cites", "e23", "e20", "作者石行毅讨论传统工艺美术创新路径")
R("cites", "e24", "e02", "姚唯一等研究莫里斯工艺美术思想")
R("cites", "e25", "e02", "刘旭光等研究莫里斯工艺美术思想")
R("cites", "e26", "e05", "刘华彬研究装饰纹样应用")
R("cites", "e27", "e12", "雷子熠研究平面设计影响")
R("cites", "e28", "e04", "孙彦德研究工匠精神")
R("cites", "e29", "e13", "那苏敖日格勒研究产品设计")
R("cites", "e30", "e06", "马爽研究艺术社会主义")
R("cites", "e31", "e07", "滕晓铂研究莫里斯设计思想")
R("cites", "e32", "e11", "郝嘉婧研究莫里斯图案应用")
R("cites", "e33", "e03", "刘须明讨论英美运动当代思考")
R("cites", "e34", "e18", "郑立君研究传播与影响")
R("cites", "e35", "e14", "孙晓斌研究艺术教育观变迁")
R("cites", "e36", "e08", "白雪花参与日常生活审美研究")
R("cites", "e37", "e08", "杨金才参与日常生活审美研究")
R("cites", "e38", "e15", "李庭晓等研究 EMI 教学")
R("cites", "e22", "e14", "陈之佛个案连接工艺美术教育")
R("cites", "e39", "e01", "Europeana 图像含莫里斯肖像")
R("cites", "e40", "e02", "The Arts and Crafts Exhibition 图像著录")
R("influences", "e41", "e57", "魏玛德国的现代主义教育语境影响乌尔姆模式")
R("influences", "e44", "e02", "英国设计语境孕育工艺美术运动")
R("influences", "e49", "e50", "战后语境促成国际主义风格的制度化传播")
R("cites", "e34", "e48", "传播研究与《世界设计史 II》中国章节互证")
R("influences", "e61", "e56", "包豪斯教育经马克斯·比尔传入瑞士")
R("influences", "e56", "e57", "比尔参与创办并主持乌尔姆设计学院")
R("belongs_to", "e57", "e50", "乌尔姆是战后国际主义设计教育的重要节点")
R("belongs_to", "e58", "e50", "巴塞尔设计学院是瑞士风格教学中心")
R("proposes", "e51", "e50", "网格系统是瑞士风格的核心方法")
R("proposes", "e52", "e50", "Helvetica 是国际排版风格的代表字体")
R("proposes", "e60", "e53", "米勒-布罗克曼著《网格系统》")
R("proposes", "e59", "e53", "米勒-布罗克曼参与创办《新平面设计》")
R("proposes", "e14", "e55", "鲁德系统化学徒制排版教学")
R("proposes", "e14", "e54", "霍夫曼建立巴塞尔形式与排版课程")
R("cites", "e53", "e51", "瑞士风格代表人物与网格方法")
R("cites", "e54", "e58", "霍夫曼执教巴塞尔")
R("cites", "e55", "e58", "鲁德执教巴塞尔")
R("influences", "e60", "e51", "《网格系统》手册使网格方法可复制、可教学")
R("cites", "e54", "e59", "巴塞尔教学与《新平面设计》共同构成传播网络")
R("disseminates", "e59", "e45", "《新平面设计》推动方法向美国传播")
R("evolves_to", "e61", "e57", "包豪斯教育大纲经乌尔姆转化")
R("evolves_to", "e50", "e51", "国际主义风格沉淀为网格方法")
R("critiques", "e50", "e65", "以多元方法论反思单一风格叙事")
R("proposes", "e65", "e62", "物质文化研究是多元方法论路径")
R("proposes", "e65", "e63", "社会史是多元方法论路径")
R("proposes", "e65", "e64", "技术决定论是多元方法论路径")
R("influences", "e65", "e02", "多元方法论重新解释工艺美术运动")
R("influences", "e65", "e50", "多元方法论重新解释国际主义风格")
R("applies", "e51", "e16", "本系统将 12 列网格与三色体系用于知识呈现与教学展示")
R("applies", "e65", "e01", "以莫里斯研究为多元方法论个案")
R("applies", "e62", "e21", "物质文化路径观照黎族服饰工艺")
R("applies", "e63", "e18", "社会史路径观照传播与影响")
R("applies", "e64", "e09", "技术语境路径观照数智化设计")
R("belongs_to", "e10", "e20", "纺织纹样属于传统与创新议题")

# 系统方法关系：把蒸馏系统与极光工作台的真实流程接入知识网络
R("proposes", "e66", "e67", "手册给出七步搭建的依赖顺序")
R("proposes", "e66", "e68", "九层流程把来源到呈现分段")
R("proposes", "e66", "e69", "15 类知识元是系统的分类契约")
R("proposes", "e66", "e71", "元数据 14 项是字段契约")
R("proposes", "e66", "e72", "证据 9 列是证据契约")
R("proposes", "e66", "e74", "44 谓词是关系契约")
R("proposes", "e66", "e78", "人机分工是系统铁律")
R("proposes", "e66", "e84", "结构从知识元涌现")
R("proposes", "e66", "e85", "质量门禁约束放行")
R("belongs_to", "e67", "e66", "七步搭建属于蒸馏系统建设过程")
R("belongs_to", "e68", "e66", "九层流程属于蒸馏系统执行框架")
R("belongs_to", "e69", "e66", "15 类属于蒸馏系统分类层")
R("belongs_to", "e71", "e66", "元数据 14 项属于字段层")
R("belongs_to", "e72", "e66", "证据 9 列属于证据层")
R("belongs_to", "e74", "e66", "受控谓词属于关系层")
R("belongs_to", "e78", "e66", "人机分工属于系统总原则")
R("belongs_to", "e84", "e66", "五层发现属于系统结构层")
R("belongs_to", "e85", "e66", "人工核验门禁属于质量层")
R("applies", "e70", "e69", "准入四问用于 15 类知识元建卡前判定")
R("applies", "e71", "e70", "元数据 14 项为空卡提供著录字段")
R("influences", "e72", "e73", "证据 9 列与 claim_scope 支撑状态派生")
R("influences", "e67", "e76", "七步中的工作流一步对应路由契约")
R("proposes", "e76", "e75", "三条循环把输入汇入候选账本")
R("proposes", "e76", "e77", "路由终点是类型化写回入口")
R("influences", "e75", "e77", "候选经证据与判读后由写回入口落地")
R("influences", "e78", "e85", "语义与机械分工落到人工核验门禁")
R("proposes", "e79", "e80", "极光工作台提供可探索路由图与回放")
R("influences", "e79", "e85", "案例 B 在人工审核前保持等待，体现发布门禁")
R("proposes", "e81", "e82", "风格克隆以四证记录保证可追溯")
R("proposes", "e81", "e83", "风格分析按五总控十三分系统组织")
R("influences", "e81", "e85", "合适性先于相似性，验收不能由单一相似度替代")
R("applies", "e82", "e85", "四证用于核验与责任归属")
R("applies", "e84", "e69", "五层发现以知识元为起点")
R("applies", "e85", "e65", "门禁约束多元方法论解释的准入")
R("influences", "e51", "e80", "网格化的节点—关系呈现影响工作台式图谱")
R("critiques", "e65", "e66", "多元方法论防止系统方法越界替代史论判断")
R("applies", "e81", "e16", "风格克隆的四证与六环节用于过程化教学评价")

# 范围标签：区分核心史论、课程/版式参照与系统方法，防止把方法资料冒充史料
def scope_of(sids):
    if any(s.startswith("m") for s in sids):
        return "system_method"
    if any(s.startswith(("p", "c", "i")) for s in sids):
        return "core_history"
    if any(s.startswith("d") for s in sids):
        return "course"
    return "swiss_reference"


for e in elements:
    e["scope"] = scope_of(e["source_ids"])
for s in sources:
    s["scope"] = scope_of([s["id"]])

# 校验：所有关系端点必须存在，所有知识元来源必须存在
eids = {e["id"] for e in elements}
sids = {s["id"] for s in sources}
for r in relations:
    assert r["source"] in eids, r
    assert r["target"] in eids, r
for e in elements:
    for sid in e["source_ids"]:
        assert sid in sids, (e["id"], sid)

(DATA / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
(DATA / "elements.json").write_text(json.dumps(elements, ensure_ascii=False, indent=2), encoding="utf-8")
(DATA / "relations.json").write_text(json.dumps(relations, ensure_ascii=False, indent=2), encoding="utf-8")
summary = {
    "sources": len(sources),
    "sources_by_type": {t: sum(1 for s in sources if s["type"] == t) for t in sorted({s["type"] for s in sources})},
    "elements": len(elements),
    "elements_by_type": {t: sum(1 for e in elements if e["type"] == t) for t in sorted({e["type"] for e in elements})},
    "relations": len(relations),
    "relations_by_type": {t: sum(1 for r in relations if r["type"] == t) for t in sorted({r["type"] for r in relations})},
    "elements_by_scope": {t: sum(1 for e in elements if e["scope"] == t) for t in sorted({e["scope"] for e in elements})},
    "sources_by_scope": {t: sum(1 for s in sources if s["scope"] == t) for t in sorted({s["scope"] for s in sources})},
}
(DATA / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=2))
