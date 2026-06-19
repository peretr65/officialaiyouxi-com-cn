class SiteEntry:
    def __init__(self, title, url, tags, description, keyword):
        self.title = title
        self.url = url
        self.tags = tags
        self.description = description
        self.keyword = keyword

    def summarize(self):
        tag_str = ", ".join(self.tags)
        return (
            f"站点名称: {self.title}\n"
            f"关键词: {self.keyword}\n"
            f"网址: {self.url}\n"
            f"标签: {tag_str}\n"
            f"简介: {self.description}\n"
        )

def load_site_data():
    return [
        SiteEntry(
            title="爱游戏官方平台",
            url="https://officialaiyouxi.com.cn",
            tags=["游戏", "娱乐", "官方", "平台"],
            description="提供精选热门游戏与最新活动资讯的综合平台",
            keyword="爱游戏"
        ),
        SiteEntry(
            title="游戏资讯站",
            url="https://example-news.xyz",
            tags=["新闻", "评测", "攻略"],
            description="每日更新游戏行业动态与深度评测内容",
            keyword="游戏资讯"
        ),
        SiteEntry(
            title="玩家社区",
            url="https://example-community.space",
            tags=["论坛", "讨论", "社交"],
            description="玩家交流心得、分享攻略与组队约战的活跃社区",
            keyword="玩家社区"
        )
    ]

def build_summary_report(entries):
    lines = []
    lines.append("===== 站点资料摘要报告 =====")
    lines.append(f"共收录 {len(entries)} 个站点")
    lines.append("")
    for i, entry in enumerate(entries, 1):
        lines.append(f"--- 站点 {i} ---")
        lines.append(entry.summarize())
    lines.append("===== 报告结束 =====")
    return "\n".join(lines)

def export_summary_to_file(report, filename="site_summary_output.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"摘要已写入文件：{filename}")

def main():
    site_list = load_site_data()
    summary = build_summary_report(site_list)
    print(summary)
    export_summary_to_file(summary)

if __name__ == "__main__":
    main()