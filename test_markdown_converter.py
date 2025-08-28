import unittest
from markdown_converter import markdown_to_html


class TestMarkdownConverter(unittest.TestCase):
    
    def test_empty_string(self):
        """Test that empty string returns empty string"""
        result = markdown_to_html("")
        self.assertEqual(result, "")
    
    def test_plain_text(self):
        """Test that plain text without markdown returns unchanged"""
        text = "This is plain text without any markdown."
        result = markdown_to_html(text)
        self.assertEqual(result, text)
    
    def test_headers(self):
        """Test header conversion"""
        # Test h1
        result = markdown_to_html("# Header 1")
        self.assertEqual(result, "<h1>Header 1</h1>")
        
        # Test h2
        result = markdown_to_html("## Header 2")
        self.assertEqual(result, "<h2>Header 2</h2>")
        
        # Test h3
        result = markdown_to_html("### Header 3")
        self.assertEqual(result, "<h3>Header 3</h3>")
        
        # Test h4
        result = markdown_to_html("#### Header 4")
        self.assertEqual(result, "<h4>Header 4</h4>")
        
        # Test h5
        result = markdown_to_html("##### Header 5")
        self.assertEqual(result, "<h5>Header 5</h5>")
        
        # Test h6
        result = markdown_to_html("###### Header 6")
        self.assertEqual(result, "<h6>Header 6</h6>")
    
    def test_bold_text(self):
        """Test bold text conversion"""
        result = markdown_to_html("**bold text**")
        self.assertEqual(result, "<strong>bold text</strong>")
        
        result = markdown_to_html("__bold text__")
        self.assertEqual(result, "<strong>bold text</strong>")
    
    def test_italic_text(self):
        """Test italic text conversion"""
        result = markdown_to_html("*italic text*")
        self.assertEqual(result, "<em>italic text</em>")
        
        result = markdown_to_html("_italic text_")
        self.assertEqual(result, "<em>italic text</em>")
    
    def test_bold_italic_text(self):
        """Test bold italic text conversion"""
        result = markdown_to_html("***bold italic***")
        self.assertEqual(result, "<strong><em>bold italic</em></strong>")
        
        result = markdown_to_html("___bold italic___")
        self.assertEqual(result, "<strong><em>bold italic</em></strong>")
    
    def test_code_inline(self):
        """Test inline code conversion"""
        result = markdown_to_html("`code`")
        self.assertEqual(result, "<code>code</code>")
    
    def test_code_block(self):
        """Test code block conversion"""
        markdown = "```\ncode block\n```"
        result = markdown_to_html(markdown)
        self.assertEqual(result, "<pre><code>code block</code></pre>")
        
        # Test with language specification
        markdown = "```python\ndef hello():\n    print('hello')\n```"
        result = markdown_to_html(markdown)
        self.assertEqual(result, '<pre><code class="language-python">def hello():\n    print(\'hello\')</code></pre>')
    
    def test_links(self):
        """Test link conversion"""
        result = markdown_to_html("[Link text](https://example.com)")
        self.assertEqual(result, '<a href="https://example.com">Link text</a>')
    
    def test_images(self):
        """Test image conversion"""
        result = markdown_to_html("![Alt text](image.jpg)")
        self.assertEqual(result, '<img src="image.jpg" alt="Alt text">')
    
    def test_unordered_lists(self):
        """Test unordered list conversion"""
        markdown = "- Item 1\n- Item 2\n- Item 3"
        result = markdown_to_html(markdown)
        expected = "<ul>\n<li>Item 1</li>\n<li>Item 2</li>\n<li>Item 3</li>\n</ul>"
        self.assertEqual(result, expected)
        
        # Test with asterisks
        markdown = "* Item 1\n* Item 2\n* Item 3"
        result = markdown_to_html(markdown)
        self.assertEqual(result, expected)
    
    def test_ordered_lists(self):
        """Test ordered list conversion"""
        markdown = "1. Item 1\n2. Item 2\n3. Item 3"
        result = markdown_to_html(markdown)
        expected = "<ol>\n<li>Item 1</li>\n<li>Item 2</li>\n<li>Item 3</li>\n</ol>"
        self.assertEqual(result, expected)
    
    def test_paragraphs(self):
        """Test paragraph conversion"""
        markdown = "Paragraph 1.\n\nParagraph 2."
        result = markdown_to_html(markdown)
        expected = "<p>Paragraph 1.</p>\n<p>Paragraph 2.</p>"
        self.assertEqual(result, expected)
    
    def test_blockquotes(self):
        """Test blockquote conversion"""
        result = markdown_to_html("> This is a blockquote")
        self.assertEqual(result, "<blockquote>This is a blockquote</blockquote>")
    
    def test_horizontal_rules(self):
        """Test horizontal rule conversion"""
        result = markdown_to_html("---")
        self.assertEqual(result, "<hr>")
        
        result = markdown_to_html("***")
        self.assertEqual(result, "<hr>")
        
        result = markdown_to_html("___")
        self.assertEqual(result, "<hr>")
    
    def test_mixed_content(self):
        """Test mixed markdown content"""
        markdown = """# Title

This is a **bold** paragraph with *italic* text and `code`.

- List item 1
- List item 2

> Blockquote

[Link](https://example.com)"""
        
        result = markdown_to_html(markdown)
        expected = """<h1>Title</h1>
<p>This is a <strong>bold</strong> paragraph with <em>italic</em> text and <code>code</code>.</p>
<ul>
<li>List item 1</li>
<li>List item 2</li>
</ul>
<blockquote>Blockquote</blockquote>
<p><a href="https://example.com">Link</a></p>"""
        self.assertEqual(result, expected)
    
    def test_escape_html(self):
        """Test that HTML is properly escaped"""
        result = markdown_to_html("<script>alert('xss')</script>")
        self.assertEqual(result, "&lt;script&gt;alert('xss')&lt;/script&gt;")


if __name__ == '__main__':
    unittest.main()

