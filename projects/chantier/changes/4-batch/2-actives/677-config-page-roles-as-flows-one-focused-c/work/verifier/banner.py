"""C16: the page's banner names the recorded move."""

from lib import Board

b = Board()
b.open()
print("banner notes:", b.page.locator(".config > .note").all_inner_texts())
b.host("claude")
print("on Claude Code:", b.page.locator(".config > .note").all_inner_texts())
b.close()
