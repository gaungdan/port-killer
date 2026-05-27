#!/usr/bin/env python3
"""生成简单的 icon.ico 文件"""
import base64

# 最小的 ICO 文件（1x1 蓝色像素）
ico_base64 = "AAABAAEAEBAAAAEAIABoBAAAFgAAACAgAAABACAAiQ0AABoBAAAoAAAAEAAAACAAAAABACAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAAD//wAA//8AAP//AAD//wAA//8AAP//AAD//wAA//8AAP//AAD//wAA//8AAP//AAD//wAA//8AAP//AAD//wAA"

ico_data = base64.b64decode(ico_base64)
with open('icon.ico', 'wb') as f:
    f.write(ico_data)

print("✓ 已生成 icon.ico")
