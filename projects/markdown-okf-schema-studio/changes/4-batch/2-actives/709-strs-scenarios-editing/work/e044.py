F = "test/page/modules/figureDirective.test.ts"
EDITS = [
    (F, """  const shorter = tools.parseFigure("::::{figure} a.png\\n\\nCaption\\n::::")!;""",
        """  const shorter = tools.parseFigure(":::::{figure} a.png\\n\\nCaption\\n:::::")!;"""),
    (F, """  assert.ok(kept.startsWith("::::{figure} a.png") && kept.endsWith("\\n::::"), kept);""",
        """  assert.ok(kept.startsWith(":::::{figure} a.png") && kept.endsWith("\\n:::::"), kept);"""),
]
