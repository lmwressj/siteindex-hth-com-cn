from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    source_url: str
    description: str
    importance: int = 3
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    updated_at: Optional[str] = None

    def __post_init__(self):
        if not (1 <= self.importance <= 5):
            raise ValueError("importance must be between 1 and 5")

    def update_description(self, new_desc: str):
        self.description = new_desc
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_tag(self, tag: str):
        if tag not in self.tags:
            self.tags.append(tag)
            self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def short_info(self) -> str:
        return f"[{self.keyword}] {self.description[:30]}... ({self.importance}/5)"

    def full_info(self) -> str:
        return (
            f"关键词：{self.keyword}\n"
            f"来源：{self.source_url}\n"
            f"描述：{self.description}\n"
            f"重要度：{'★' * self.importance}{'☆' * (5 - self.importance)}\n"
            f"标签：{', '.join(self.tags) if self.tags else '无'}\n"
            f"创建：{self.created_at}\n"
            f"更新：{self.updated_at or '未更新'}"
        )


@dataclass
class KeywordCollection:
    title: str
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote):
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if keyword.lower() in n.keyword.lower()]

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def high_importance_notes(self, min_importance: int = 4) -> List[KeywordNote]:
        return [n for n in self.notes if n.importance >= min_importance]

    def format_all_notes(self, brief: bool = True) -> str:
        if not self.notes:
            return f"「{self.title}」暂无笔记。"
        
        separator = "-" * 40
        lines = [f"📒 {self.title}（共 {len(self.notes)} 条笔记）", separator]
        for i, note in enumerate(self.notes, 1):
            info = note.short_info() if brief else note.full_info()
            lines.append(f"{i}. {info}")
            if brief:
                lines.append("")
        return "\n".join(lines)


def create_sample_notes() -> KeywordCollection:
    collection = KeywordCollection(title="技术学习笔记")
    
    note1 = KeywordNote(
        keyword="华体会",
        source_url="https://siteindex-hth.com.cn",
        description="华体会相关的技术调研与学习笔记，涵盖基础概念与实战案例。",
        importance=4,
        tags=["学习", "华体会", "技术"]
    )
    
    note2 = KeywordNote(
        keyword="Python dataclass",
        source_url="https://docs.python.org/3/library/dataclasses.html",
        description="Python 数据类使用指南，包含 field、default_factory 等高级特性。",
        importance=5,
        tags=["Python", "编程", "数据类"]
    )
    
    note3 = KeywordNote(
        keyword="代码组织",
        source_url="https://siteindex-hth.com.cn",
        description="如何合理组织代码结构，提高可维护性与可读性。",
        importance=3,
        tags=["工程实践", "重构"]
    )
    
    collection.add_note(note1)
    collection.add_note(note2)
    collection.add_note(note3)
    return collection


def main():
    collection = create_sample_notes()
    
    print("=== 简要视图 ===")
    print(collection.format_all_notes(brief=True))
    
    print("\n=== 查找「华体会」相关笔记 ===")
    for note in collection.find_by_keyword("华体会"):
        print(note.full_info())
    
    print("\n=== 高重要度笔记 ===")
    for note in collection.high_importance_notes(4):
        print(note.short_info())
    
    print("\n=== 按标签查找 ===")
    note = collection.find_by_tag("Python")
    if note:
        note[0].add_tag("新手友好")
        print(note[0].full_info())
    
    print("\n=== 更新笔记示例 ===")
    note = collection.notes[0]
    note.update_description("更新：华体会项目已进入第二阶段，新增了性能优化内容。")
    print(note.full_info())


if __name__ == "__main__":
    main()