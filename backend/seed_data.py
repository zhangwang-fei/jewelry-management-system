"""
Seed data based on the original demo's MOCK object.
Run: python seed_data.py
"""
from datetime import datetime, timedelta
from passlib.context import CryptContext
from database import engine, SessionLocal, Base
from models.user import User
from models.store import Store
from models.employee import Employee
from models.task import Task
from models.product import Product
from models.inspection import Inspection
from models.coaching import Coaching
from models.ai_suggestion import AISuggestion
from models.score_history import ScoreHistory
from models.device import Device

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    if db.query(User).first():
        print("Database already seeded. Skipping.")
        db.close()
        return

    # ===== USERS =====
    pw = pwd_context.hash("123456")
    admin = User(username="dai", password_hash=pw, name="戴先生", avatar="戴", role="admin", store_id=None)
    store_mgr = User(username="manager1", password_hash=pw, name="陈店长", avatar="陈", role="store_mgr", store_id=None)
    db.add_all([admin, store_mgr])
    db.flush()

    # ===== STORES =====
    main_store = Store(
        name="长沙北辰旗舰店", city="长沙", address="长沙市开福区北辰三角洲",
        area="华中", manager_id=store_mgr.id, score=92.6, rank=1,
    )
    db.add(main_store)
    db.flush()

    store_mgr.store_id = main_store.id
    db.add(store_mgr)

    other_stores = [
        Store(name="常德万达广场店", city="常德", address="常德市武陵区万达广场", area="华中", score=89.2, rank=2),
        Store(name="株洲王府井店", city="株洲", address="株洲市芦淞区王府井百货", area="华中", score=88.5, rank=3),
        Store(name="衡阳大洋百货店", city="衡阳", address="衡阳市蒸湘区大洋百货", area="华中", score=86.1, rank=4),
        Store(name="岳阳步步高店", city="岳阳", address="岳阳市岳阳楼区步步高广场", area="华中", score=84.8, rank=5),
        Store(name="湘潭万达广场店", city="湘潭", address="湘潭市岳塘区万达广场", area="华中", score=83.3, rank=6),
        Store(name="邵阳友阿国际店", city="邵阳", address="邵阳市大祥区友阿国际", area="华中", score=81.7, rank=7),
        Store(name="益阳凯德广场店", city="益阳", address="益阳市赫山区凯德广场", area="华中", score=80.2, rank=8),
        Store(name="郴州步步高店", city="郴州", address="郴州市北湖区步步高广场", area="华中", score=79.5, rank=9),
        Store(name="永州金水湾店", city="永州", address="永州市冷水滩区金水湾广场", area="华中", score=78.1, rank=10),
    ]
    db.add_all(other_stores)
    db.flush()

    # ===== SALES USERS =====
    sales_users = [
        User(username=f"staff{i}", password_hash=pw, name=name, avatar=avatar, role="sales", store_id=main_store.id)
        for i, (name, avatar) in enumerate([
            ("张丽", "张"), ("王芳", "王"), ("李明", "李"), ("赵强", "赵"), ("刘洋", "刘"), ("孙悦", "孙"),
        ], start=3)
    ]
    db.add_all(sales_users)
    db.flush()

    # ===== EMPLOYEES =====
    employees_data = [
        ("张丽", "高级导购", "标杆", "张", "#8b5cf6", 38.5, 0.32, 2.8, 92, 88, 75, 90, 82, 85),
        ("王芳", "导购", "达标", "王", "#14b8a6", 33.2, 0.28, 2.3, 85, 82, 80, 78, 75, 72),
        ("李明", "初级导购", "待提升", "李", "#f59e0b", 19.5, 0.18, 1.5, 68, 65, 60, 55, 58, 62),
        ("赵强", "导购", "达标", "赵", "#3b82f6", 31.8, 0.30, 2.1, 80, 78, 82, 85, 70, 76),
        ("刘洋", "初级导购", "待提升", "刘", "#ef4444", 12.8, 0.15, 1.2, 55, 50, 45, 48, 52, 50),
        ("孙悦", "高级导购", "标杆", "孙", "#c9a96e", 42.0, 0.35, 3.1, 95, 92, 90, 93, 88, 91),
    ]
    for name, pos, grade, avatar, color, sales, conv, attach, svc, pk, ss, cm, cs, at in employees_data:
        db.add(Employee(
            store_id=main_store.id, name=name, position=pos, grade=grade,
            avatar=avatar, color=color, monthly_sales=sales, conversion_rate=conv,
            attach_rate=attach, service_score=svc, product_knowledge=pk,
            sales_script=ss, customer_maint=cm, cross_sell=cs, avg_ticket=at,
        ))
    db.flush()

    # ===== TASKS =====
    tasks_data = [
        # Daily
        ("晨会执行+记录上传", "梳理今日目标、主推款、客户跟进重点，上传会议记录", "人", "daily", "09:30", True, "📋"),
        ("员工仪容仪表检查", "检查工装、妆容、饰品佩戴，拍照留存", "人", "daily", "09:15", True, "👔"),
        ("午间卫生巡检", "全面检查门店各区域卫生状况", "场", "daily", "14:00", True, "🧹"),
        ("当日业绩同步公示", "同步每位导购当日业绩数据至看板", "人", "daily", "18:00", False, "📊"),
        ("每日货品盘点核对", "核对当日成交、退换货、调货货品，做到账货相符", "货", "daily", "22:00", False, "📋"),
        ("晚间卫生巡检", "闭店前全区域深度清洁检查", "场", "daily", "20:00", True, "🧹"),
        ("展柜货品归位整理", "接待后整理展柜，货品摆放整齐、标签齐全", "场", "daily", "21:00", False, "💎"),
        ("货品养护检查", "检查黄金、钻石、K金、银饰清洁度、氧化情况", "货", "daily", "10:30", True, "✨"),
        ("夕会复盘+记录上传", "复盘当日成交、未成交原因、问题汇总", "人", "daily", "18:30", False, "📝"),
        ("门店设备检查", "灯光、空调、监控、音响、收银设备正常运行", "场", "daily", "09:30", False, "🔌"),
        # Weekly
        ("一对一员工面谈辅导", "与每位员工单独面谈：业绩问题、客户跟进难点、心态状态", "人", "weekly", "周三 17:00", False, "🤝"),
        ("周度人效复盘", "对比员工周业绩、成交率、连带率，筛选重点辅导对象", "人", "weekly", "周五 18:00", False, "📈"),
        ("周度动销分析", "统计本周爆款、平销、滞销货品，标记无动销单品", "货", "weekly", "周五 16:00", False, "📊"),
        ("标准化陈列全面检查", "按品牌陈列标准检查各品类区域陈列规范", "场", "weekly", "周三 10:00", True, "📸"),
        ("库存缺货预警核查", "核对畅销款库存，提前申报补货", "货", "weekly", "周四 11:00", False, "⚠️"),
        ("周度员工能力考核", "抽查珠宝产品知识、搭配技巧、接待话术", "人", "weekly", "周四 15:00", False, "📝"),
        ("门店氛围物料更新", "更新海报、吊旗、展架、活动物料", "场", "weekly", "周一 10:00", True, "🎨"),
        ("客户体验复盘", "梳理本周客户反馈、投诉、建议，优化服务场景", "场", "weekly", "周五 14:00", False, "💬"),
        ("货品陈列微调", "根据周销售数据调整爆款摆放位置、优化搭配", "货", "weekly", "周三 15:00", False, "💎"),
        ("员工状态一对一谈心", "对状态波动员工做深入沟通，了解困难与需求", "人", "weekly", "周二 16:00", False, "💙"),
        # Monthly
        ("月度员工绩效复盘", "录入员工月度总业绩、单品业绩、老客复购、新客开发", "人", "monthly", "20日 18:00", False, "📊"),
        ("月度员工分层定级", "根据业绩、服务评分、执行力将员工分为标杆/达标/待提升", "人", "monthly", "22日 12:00", False, "🏆"),
        ("下月新品推介方案策划", "确定下月新品主推清单、卖点梳理、展示方案", "货", "monthly", "20日 18:00", False, "🎯"),
        ("月度全盘库存盘点", "全品类货品逐一盘点，核对库存差异、损耗", "货", "monthly", "28日 18:00", True, "📦"),
        ("月度场景全面升级优化", "整体调整陈列布局、氛围布置、灯光搭配", "场", "monthly", "25日 18:00", False, "🏪"),
        ("滞销品清理规划", "筛选30天无动销货品，制定清货方案", "货", "monthly", "25日 16:00", False, "🏷️"),
        ("下月促销活动筹备", "完成促销方案申报、物料申领、话术培训", "货", "monthly", "25日 18:00", False, "🎉"),
        ("月度专项培训落地", "针对员工短板开展专项培训，记录签到考核", "人", "monthly", "25日 15:00", True, "📚"),
        ("卫生死角专项排查", "针对长期忽略死角做深度清洁", "场", "monthly", "28日 14:00", True, "🧹"),
        ("门店硬件设施深度检修", "展柜、灯具、座椅、监控、保险柜全面检修", "场", "monthly", "27日 10:00", False, "🔧"),
        ("高毛利货品专项推广", "确定下月重点推高毛利单品，绑定员工考核", "货", "monthly", "26日 16:00", False, "💎"),
        # Quarterly
        ("季度经营数据复盘", "汇总季度人货场核心数据，分析趋势，输出改进计划", "人", "quarterly", "季度末 18:00", False, "📊"),
        ("季度员工晋升评估", "综合评估员工表现，确定晋升/降级/调岗名单", "人", "quarterly", "季度末 16:00", False, "⭐"),
    ]
    for i, (title, desc, cat, period, deadline, photo, icon) in enumerate(tasks_data):
        status = "completed" if i < 12 else ("in_progress" if i < 16 else ("overdue" if i in (18, 22) else "pending"))
        db.add(Task(
            store_id=main_store.id, title=title, description=desc, category=cat,
            period=period, deadline=deadline, status=status, requires_photo=photo,
            category_icon=icon,
        ))
    db.flush()

    # ===== PRODUCTS =====
    products_data = [
        ("ZG-2024001", "中国黄金·古法传承手镯", "古法金", "中国黄金", 15800, 12, 18, "爆款", 0),
        ("ZG-2024002", "中国黄金·足金999项链", "黄金", "中国黄金", 6800, 25, 12, "平销", 3),
        ("ZL-2024003", "周六福·18K金锁骨链", "K金", "周六福", 3200, 22, 3, "滞销", 35),
        ("ZL-2024004", "周六福·30分钻戒轻奢款", "钻石", "周六福", 12800, 8, 2, "滞销", 28),
        ("LM-2024005", "老庙黄金·古法金吊坠", "古法金", "老庙黄金", 4200, 18, 15, "爆款", 1),
        ("LM-2024006", "老庙黄金·黄金转运珠", "黄金", "老庙黄金", 1800, 35, 22, "平销", 2),
        ("ZWF-2024007", "张万福·足金耳钉", "黄金", "张万福", 2200, 20, 8, "平销", 5),
        ("ZWF-2024008", "张万福·K金镶钻戒指", "钻石", "张万福", 9800, 10, 6, "平销", 7),
        ("JF-2024009", "金六福·银手镯", "银饰", "金六福", 680, 40, 28, "爆款", 0),
        ("JF-2024010", "金六福·黄金锁包", "黄金", "金六福", 3500, 15, 10, "平销", 4),
        ("ZG-2024011", "中国黄金·50分钻戒", "钻石", "中国黄金", 25800, 5, 4, "平销", 6),
        ("ZL-2024012", "周六福·K金耳环", "K金", "周六福", 2600, 28, 7, "滞销", 22),
        ("LM-2024013", "老庙黄金·银镶玉吊坠", "银饰", "老庙黄金", 1280, 30, 14, "平销", 3),
        ("ZWF-2024014", "张万福·古法金手链", "古法金", "张万福", 8600, 11, 9, "平销", 5),
    ]
    for sku, name, cat, brand, price, stock, ms, status, dws in products_data:
        db.add(Product(
            store_id=main_store.id, sku=sku, name=name, category=cat,
            brand=brand, price=price, stock=stock, monthly_sales=ms,
            status=status, days_without_sale=dws,
        ))
    db.flush()

    # ===== INSPECTIONS =====
    db.add(Inspection(store_id=main_store.id, type="早", score=96, photo_url=None, issues_json='[]'))
    db.add(Inspection(store_id=main_store.id, type="中", score=0, photo_url=None, issues_json='["待执行"]'))
    db.add(Inspection(store_id=main_store.id, type="晚", score=0, photo_url=None, issues_json='["待执行"]'))
    db.flush()

    # ===== COACHINGS =====
    zl = db.query(Employee).filter(Employee.name == "张丽").first()
    if zl:
        coachings = [
            Coaching(employee_id=zl.id, coach_id=store_mgr.id, topic="婚庆品类话术专项辅导", date="2024-06-22",
                     notes="张丽近2周婚庆品类转化率下滑较明显，从18%降至12%。主要原因是钻戒销售场景话术不够熟练，客户异议处理偏弱。",
                     actions_json='["每日模拟演练2组婚庆客户接待场景","整理5个近期婚庆成交案例提炼话术","下周安排跟听标杆员工孙悦的婚庆接待"]'),
            Coaching(employee_id=zl.id, coach_id=store_mgr.id, topic="高货值产品销售技巧", date="2024-06-15",
                     notes="围绕张丽的短板，强化高货值产品推荐意识和专业度。",
                     actions_json='["每周重点推荐高货值产品≥5次","学习钻石投资价值话术","记录每次推荐结果，周末复盘"]'),
            Coaching(employee_id=zl.id, coach_id=store_mgr.id, topic="6月工作目标共识", date="2024-06-01",
                     notes="6月销售目标40万，重点提升婚庆品类和老客户复购。",
                     actions_json='["制定婚庆客户专项话术手册","建立VIP客户生日提醒表","每周跟进目标进度"]'),
        ]
        db.add_all(coachings)

    # ===== AI SUGGESTIONS =====
    ai_data = [
        ("员工管理", "张丽婚庆品类话术薄弱", "连续2周转化率下滑，从18%降至12%", "重点培训钻戒销售场景话术，每日模拟2组婚庆接待演练", "预计2周内婚庆品类转化率回升至15%+", 92),
        ("员工管理", "李明需制定30天专项提升计划", "连续3月业绩未达标，转化率仅18%", "每日产品知识学习1小时+跟听标杆员工接待≥3次/周", "预计1个月内转化率提升至22%+", 88),
        ("货品运营", "18K金锁骨链滞销积压", "库存22件>30天无动销，占用资金约7万元", "建议搭配婚庆套装做换购活动，或限时8折特价", "预计清理库存15件，回笼资金4.8万元", 90),
        ("货品运营", "古法金品类增长强劲", "环比+35%，年轻客群喜爱度高", "建议7月加大古法金备货，C位展示，培训员工古法文化知识", "预计古法金品类月销售额提升25%", 95),
        ("门店场景", "K金区标签脱落需立即更换", "今日早巡检查发现K金区3处标签脱落", "下发整改通知，24小时内完成更换并拍照上传", "避免客户体验下降，防止陈列扣分", 98),
        ("门店场景", "钻石区C位射灯角度偏差", "射灯未对准主推钻戒展示区域，影响视觉效果", "调整射灯角度至30°，更换瓦数偏低的灯泡", "提升钻石区产品视觉吸引力，进店停留时长+15%", 85),
    ]
    for cat, title, evidence, rec, impact, conf in ai_data:
        db.add(AISuggestion(
            store_id=main_store.id, category=cat, title=title,
            evidence=evidence, recommendation=rec, impact=impact,
            confidence=conf, adopted_by=0,
        ))
    db.flush()

    # ===== SCORE HISTORY =====
    months = ["7月", "8月", "9月", "10月", "11月", "12月", "1月", "2月", "3月", "4月", "5月", "6月"]
    scores = [85.2, 86.1, 84.8, 87.5, 88.9, 87.2, 89.1, 88.5, 90.3, 91.2, 90.3, 92.6]
    for month, score in zip(months, scores):
        db.add(ScoreHistory(
            store_id=main_store.id, month=month, total_score=score,
            task_completion=score - 2, people_score=score - 3,
            goods_score=score - 1, scene_score=score - 4,
            customer_satisfaction=score - 5, ai_adoption=score - 6,
            training_completion=score + 2, compliance=score - 2,
        ))
    db.flush()

    # ===== DEVICES =====
    devices_data = [
        ("监控摄像头", "📹", "normal", "正常运行"),
        ("LED射灯", "💡", "normal", "正常运行"),
        ("中央空调", "❄️", "normal", "正常运行"),
        ("背景音响", "🔊", "warning", "音量偏小"),
        ("收银POS机", "💳", "normal", "正常运行"),
        ("保险柜", "🔐", "normal", "正常运行"),
        ("3号监控摄像头", "📹", "fault", "画面模糊需检修"),
        ("门头灯箱", "💡", "normal", "正常运行"),
    ]
    for name, icon, status, text in devices_data:
        db.add(Device(store_id=main_store.id, name=name, icon=icon, status=status, status_text=text))
    db.flush()

    db.commit()
    db.close()
    print("Database seeded successfully!")


if __name__ == "__main__":
    seed()
