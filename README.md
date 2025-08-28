# Markdown to HTML Converter

A Python function that converts markdown text to HTML format, following TDD (Test-Driven Development) principles.

## Features

The converter supports the following markdown elements:

### Headers
- `# Header 1` → `<h1>Header 1</h1>`
- `## Header 2` → `<h2>Header 2</h2>`
- `### Header 3` → `<h3>Header 3</h3>`
- `#### Header 4` → `<h4>Header 4</h4>`
- `##### Header 5` → `<h5>Header 5</h5>`
- `###### Header 6` → `<h6>Header 6</h6>`

### Text Formatting
- `**bold text**` or `__bold text__` → `<strong>bold text</strong>`
- `*italic text*` or `_italic text_` → `<em>italic text</em>`
- `***bold italic***` or `___bold italic___` → `<strong><em>bold italic</em></strong>`

### Code
- `` `inline code` `` → `<code>inline code</code>`
- ```` ```code block``` ```` → `<pre><code>code block</code></pre>`
- ```` ```python\ndef hello():\n    print('hello')\n``` ```` → `<pre><code class="language-python">def hello():\n    print('hello')</code></pre>`

### Links and Images
- `[Link text](https://example.com)` → `<a href="https://example.com">Link text</a>`
- `![Alt text](image.jpg)` → `<img src="image.jpg" alt="Alt text">`

### Lists
- Unordered lists with `-` or `*`:
  ```markdown
  - Item 1
  - Item 2
  - Item 3
  ```
  → 
  ```html
  <ul>
  <li>Item 1</li>
  <li>Item 2</li>
  <li>Item 3</li>
  </ul>
  ```

- Ordered lists with numbers:
  ```markdown
  1. Item 1
  2. Item 2
  3. Item 3
  ```
  →
  ```html
  <ol>
  <li>Item 1</li>
  <li>Item 2</li>
  <li>Item 3</li>
  </ol>
  ```

### Blockquotes
- `> This is a blockquote` → `<blockquote>This is a blockquote</blockquote>`

### Horizontal Rules
- `---`, `***`, or `___` → `<hr>`

### Paragraphs
- Text separated by double newlines (`\n\n`) creates separate paragraphs
- Plain text without markdown is preserved as-is

### HTML Escaping
- HTML characters in input are properly escaped for security
- Single quotes are preserved (not escaped)

## Usage

```python
from markdown_converter import markdown_to_html

# Convert markdown to HTML
markdown_text = "# Hello World\n\nThis is **bold** text."
html_output = markdown_to_html(markdown_text)
print(html_output)
```

Output:
```html
<h1>Hello World</h1>
<p>This is <strong>bold</strong> text.</p>
```

## Testing

The project includes comprehensive tests covering all supported markdown elements:

```bash
python3 -m unittest test_markdown_converter.py -v
```

## Development

This project was developed following TDD (Test-Driven Development) principles:

1. **Tests First**: Comprehensive test cases were written before implementation
2. **Implementation**: The markdown converter was implemented to pass all tests
3. **Iteration**: The code was refined until all tests passed

## Files

- `markdown_converter.py` - Main implementation file
- `test_markdown_converter.py` - Comprehensive test suite
- `README.md` - This documentation file

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library modules: `re`, `html`, `unittest`)

## Security

The converter includes HTML escaping to prevent XSS attacks when processing user input. HTML characters are escaped using `html.escape()` with `quote=False` to preserve single quotes.

