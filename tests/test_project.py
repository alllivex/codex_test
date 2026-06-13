import unittest

from codex_python_tutorial.server import WEB_ROOT


class ProjectStructureTest(unittest.TestCase):
    def test_web_assets_exist(self) -> None:
        self.assertTrue((WEB_ROOT / "index.html").exists())
        self.assertTrue((WEB_ROOT / "static" / "styles.css").exists())
        self.assertTrue((WEB_ROOT / "static" / "app.js").exists())

    def test_page_contains_core_tutorial_sections(self) -> None:
        html = (WEB_ROOT / "index.html").read_text(encoding="utf-8")
        for heading in [
            "推荐技术栈",
            "Codex 开发项目的正确流程",
            "先生成 PRD，再确定 MVP",
            "数据库模型是复杂项目的骨架",
            "先设计 API 合同",
            "按纵向切片开发功能",
            "测试与代码审查",
            "部署上线",
        ]:
            self.assertIn(heading, html)


if __name__ == "__main__":
    unittest.main()
