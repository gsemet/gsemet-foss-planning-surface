import io
path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/test/core/comments/inFilePlacement.test.ts"
text = io.open(path, encoding="utf-8", newline="").read()
for old, new in [
    ('[twice, before(3), `${outer}\n\n${IMG}\n${E}\n\n${IMG}`, "Before. {img}"],',
     '[twice, before(3), `${outer}\n\n${IMG}\n${E}\n\n<!-- COMMENT:t_1:thread`, "Before. {img}"],'),
    ('[twice, alone(3), `${S}${IMG}${E}\n\n${IMG}`, "{img}"],',
     '[twice, alone(3), `Before.\n\n${S}${IMG}${E}\n\n<!-- COMMENT:t_1:thread`, "{img}"],'),
]:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("ok")
