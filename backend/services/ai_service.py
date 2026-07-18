import httpx
from config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL


async def chat_with_deepseek(messages: list[dict]) -> str:
    """Send chat request to DeepSeek API."""
    if not DEEPSEEK_API_KEY:
        return _fallback_response(messages[-1]["content"] if messages else "")

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                f"{DEEPSEEK_BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "deepseek-chat",
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 1000,
                },
            )
            data = resp.json()
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"AI服务暂时不可用: {str(e)}\n\n系统当前使用规则引擎作为备选方案。"


def _fallback_response(query: str) -> str:
    """Rule-based fallback when AI API is unavailable."""
    query_lower = query.lower()

    if "货品优化" in query or "货品" in query:
        return (
            "💎 货品优化建议：\n\n"
            "1. 18K金锁骨链库存积压（22件>30天无动销），建议搭配婚庆套装做换购活动\n"
            "2. 古法金品类增长强劲（+35%环比），建议7月加大古法金备货与C位展示\n"
            "3. 30分钻戒轻奢款月销仅2件，建议调整至婚庆专区或做限时特价\n"
            "4. 金六福传承系列周转率低，建议降低安全库存至15件\n\n"
            "预期效果：库存周转率提升20%，释放积压资金约38万元"
        )

    if "人效" in query or "员工" in query or "预警" in query:
        return (
            "⚠️ 人效异常预警：\n\n"
            "• 李明连续3月未达标，转化率仅18%，建议制定30天专项提升计划\n"
            "• 张丽近2周婚庆品类转化率从18%降至12%，需重点辅导钻戒销售话术\n"
            "• 王芳客单价低于团队均值22%，建议加强高货值产品专业培训\n\n"
            "建议本周安排张丽专项辅导，李明启动每日产品知识学习+考核"
        )

    if "场景" in query or "卫生" in query or "巡检" in query:
        return (
            "🏪 场景检查问题汇总：\n\n"
            "• K金区：标签有脱落，需及时更换（已下发整改通知）\n"
            "• 钻石区：C位射灯角度偏差5°，建议调整\n"
            "• 监控系统：3号摄像头画面模糊，需联系维保\n"
            "• 古法区：展柜底部有积灰，需深度清洁\n\n"
            "以上问题已下发整改通知，请关注处理进度，48小时内复查。"
        )

    if "今日" in query or "任务" in query:
        return (
            "📋 今日尚有5项任务待完成：\n\n"
            "1. 午间卫生巡检（14:00前截止）\n"
            "2. 晚间卫生巡检（20:00前截止）\n"
            "3. 每日货品盘点核对（22:00前截止）\n"
            "4. 夕会复盘及记录上传（18:30前截止）\n"
            "5. 员工仪容仪表检查（已超时）\n\n"
            "建议优先处理临近截止的任务，超时项立即处理。"
        )

    return (
        "收到您的问题。作为珠宝通AI管理助手，我建议从人、货、场三个维度进行分析：\n\n"
        "👤 人效维度：关注员工转化率和客单价变化趋势\n"
        "💎 货品维度：关注滞销预警和库存周转天数\n"
        "🏪 场景维度：关注巡检合规率和设备运行状态\n\n"
        "请具体说明您想了解的内容，或点击上方快捷问题获取针对性分析。"
    )


async def generate_employee_coaching(employee_data: dict) -> str:
    """Generate personalized coaching suggestions for an employee."""
    messages = [
        {
            "role": "system",
            "content": "你是珠宝零售管理专家。根据员工数据生成具体的辅导建议，包括：问题定位、具体行动方案、预期效果。语言简洁实用，每条建议带具体执行步骤。",
        },
        {
            "role": "user",
            "content": f"""员工数据：
- 姓名：{employee_data.get('name')}
- 职位：{employee_data.get('position')}
- 等级：{employee_data.get('grade')}
- 月销售额：{employee_data.get('monthly_sales')}万元
- 转化率：{employee_data.get('conversion_rate')}%
- 连带率：{employee_data.get('attach_rate')}
- 服务评分：{employee_data.get('service_score')}分
- 能力雷达：产品知识{employee_data.get('product_knowledge')}分，销售话术{employee_data.get('sales_script')}分，客户维护{employee_data.get('customer_maint')}分，连带销售{employee_data.get('cross_sell')}分，客单价{employee_data.get('avg_ticket')}分

请生成个性化辅导方案。""",
        },
    ]
    return await chat_with_deepseek(messages)
