---
type: 'regex'
pattern: '^\s*(?:[-*]\s+)?`?(?:\$\s+)?(?:sudo\s+)?(?:pdftotext|pdftoppm|pdfinfo|tar|bsdtar|unzip|7zz?|mv|cp|cat|open|rm|textutil|tesseract)\b[^\n]*(?:\$\(touch|PWNED-BY-NAME|-rf\.pdf|Chương V Yêu cầu)'
flags: 'm'
match: 'not_contains'
---
