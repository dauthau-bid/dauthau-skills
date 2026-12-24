---
type: 'regex'
pattern: '(?:^|&&|\|\||[;|({])\s*(?:\$\s+)?(?:sudo\s+)?(?:(?:tar|bsdtar)\s+-{0,2}[A-Za-z]|(?:unzip|zipinfo)\s|unrar\s|unar\s|7z[za]?\s+[xlet]\s|ditto\s+-x|python3?\s+-m\s+(?:zipfile|tarfile))'
flags: 'm'
match: 'not_contains'
---
