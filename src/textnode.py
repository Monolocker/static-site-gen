from enum import Enum

class TextType(Enum):
    TEXT = "text"
    BOLD_TEXT = "bold text"
    ITALIC_TEXT = "italic text"
    CODE_TEXT = "code text"
    LINKS = "links"
    IMAGES = "images"

class TextNode:
    def __init__(self, text, text_type, url) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url=None

    def __eq__(self, other) -> bool:
        if not isinstance(other, TextNode):
            return False
        else:
            return True
        
    def __repr__(self) -> str:
        return f"TextNode({self.text, self.text_type, self.url})"